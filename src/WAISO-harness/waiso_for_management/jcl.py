"""コストと日程の同時信頼水準の推定 JCL^（checks.md「JCL」）。

標本ごとに、タスクの ID の順に幅のある所要時間を引き、次に同じ順にトークンを引く。所要時間の標本で CPM を計算し直す。
JCL^ = (1/N) Σ 1[Σ c̃_t ≤ BAC ∧ EF_end ≤ T*]。分布は triangular（楽観、最頻、悲観）である。
"""
import random
import re

from waiso_auth.checks import MissingData
from waiso_for_management import cpm


def task_key(task_id):
    """タスクの ID の順。数字の部分は数として比べる（t2 は t10 より前）。"""
    return [int(p) if p.isdigit() else p for p in re.split(r"(\d+)", task_id)]


def draw(rng, low_mode_high):
    low, mode, high = low_mode_high
    return rng.triangular(low, high, mode)


def estimate(plan, samples, seed, tokens="tokens"):
    """開始と終了のマイルストーンは所要時間が 0 なので、標本を引かない。"""
    if plan.t_star is None:
        raise MissingData("TPL に、計画した終了の時刻 t_star がない。")
    bac = sum(a.budget for a in plan.activities.values())
    ids = sorted((a for a in plan.activities if a not in (plan.start, plan.finish)), key=task_key)
    rng = random.Random(seed)
    hits = 0
    for _ in range(samples):
        durations = {plan.start: 0.0, plan.finish: 0.0, **{a: draw(rng, plan.activities[a].d) for a in ids}}
        cost = sum(draw(rng, plan.activities[a].resources[tokens]) for a in ids
                   if tokens in plan.activities[a].resources)
        _, ef = cpm.forward(plan, durations)
        hits += cost <= bac and ef[plan.finish] <= plan.t_star
    return hits / samples
