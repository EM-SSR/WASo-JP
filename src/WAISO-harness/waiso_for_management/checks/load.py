"""資源と水準の検査 mg-resource-load、mg-vertical-trace（checks.md「資源」「計画」）。

水準の不等式：ES_w ≤ min ES_c、max EF_c ≤ EF_w、κ^[w] Σ b_c ≤ b_w。上の水準の作業 w は、同じ計画では作業の parent、
TPL では parent_plan の日程の、account の作業である。κ^[w] は、parent_plan の作業では TPL の parameters の kappa、
同じ計画の作業では 1 である。
"""
from pathlib import Path

from waiso_auth import thresholds
from waiso_auth.checks import MissingData
from waiso_for_management import cpm, parameters, plan
from waiso_for_management.checks.network import row


def check_resource_load(file, params):
    p = plan.load(file)
    es, ef = cpm.forward(p)
    # 規則のパラメーターの limits は、計画が書いた最大値より小さいときに効く（例：サブエージェントの同時の数 20）
    limits = dict(p.limits)
    for r, v in (params.get("limits") or {}).items():
        limits[r] = min(v, limits.get(r, v))
    out = []
    for r, (value, tau) in cpm.usage(p, es, ef).items():
        if r in limits and value > limits[r]:
            out.append(row("mg-resource-load", file, f"資源 {r} の使用量 {value:g} が、時刻 {tau:g} で最大値 "
                           f"{limits[r]} を超える", f"{r}@{tau:g}", "overload", value))
    return out


# 計画の時刻の単位 → 秒の数。日程のファイルの 1 日は、作業の暦の 24 時間である
UNIT_SECONDS = {"s": 1, "d": 86400}


def same_plan(p, es, ef):
    """同じ計画の上の作業（parent）の組。日程の要約の作業は CPM に入らないので、日程のファイルが書いた時刻で比べる。"""
    out = []
    for w in [*p.activities.values(), *p.summaries.values()]:
        kids = [(es[a.id], ef[a.id], a.budget) for a in p.activities.values() if a.parent == w.id]
        w_es, w_ef = w.dates if w.id in p.summaries and w.dates else (es[w.id], ef[w.id])
        if kids:
            out.append((w.id, w_es, w_ef, w.budget, kids, 1.0))
    return out


def upper_plan(file, p, es, ef):
    """TPL の parent_plan の日程の作業（account）の組。κ^[w] は TPL の parameters の kappa である。"""
    upper = plan.load(Path(file).parent / p.source["parent_plan"])
    head = thresholds.header(Path(file))
    kappa = parameters.use(head, ["kappa"], parameters.evaluated(head, "WR-9"))[0]["kappa"]
    ues, uef = cpm.forward(upper)
    # TPL の時刻は秒、日程のファイルの時刻は日である。上の作業の時刻を、TPL の単位に換算して比べる
    scale = UNIT_SECONDS[upper.unit] / UNIT_SECONDS[p.unit]
    ues, uef = {k: v * scale for k, v in ues.items()}, {k: v * scale for k, v in uef.items()}
    out = []
    for w in upper.activities.values():
        kids = [(es[a.id], ef[a.id], a.budget) for a in p.activities.values() if a.account == w.id]
        if kids:
            out.append((w.id, ues[w.id], uef[w.id], w.budget, kids, kappa))
    return out


def groups(file, p):
    """(上の作業の ID, ES, EF, 予算, 子の作業の (ES, EF, 予算) の列, κ^[w]) の列。"""
    es, ef = cpm.forward(p)
    return same_plan(p, es, ef) + (upper_plan(file, p, es, ef) if p.source.get("parent_plan") else [])


def check_vertical_trace(file, params):
    p = plan.load(file)
    found = groups(file, p)
    if not found:
        raise MissingData("上の水準の作業がない。作業の parent か、TPL の parent_plan を書く。")
    out = []
    for wid, w_es, w_ef, w_budget, kids, kappa in found:
        if w_es > min(k[0] for k in kids):
            out.append(row("mg-vertical-trace", file, f"作業 {wid} の開始が、子の作業の開始より後である", wid, "start"))
        if max(k[1] for k in kids) > w_ef:
            out.append(row("mg-vertical-trace", file, f"子の作業の終了が、作業 {wid} の終了より後である", wid, "finish"))
        if kappa * sum(k[2] for k in kids) > w_budget:
            out.append(row("mg-vertical-trace", file, f"子の作業の予算の合計が、作業 {wid} の予算を超える", wid, "budget"))
    return out
