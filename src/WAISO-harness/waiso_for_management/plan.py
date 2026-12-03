"""計画 𝒫 = (A, E_𝒫, h, d, ρ, b) のデータと、TPL と日程のファイルからの読み込み（design.md「計画のデータ」）。

時刻と所要時間の単位は、TPL では秒、日程では日である。
"""
import json
from dataclasses import dataclass, field
from pathlib import Path

from waiso_auth.checks import MissingData


@dataclass
class Activity:
    id: str
    title: str = ""
    d: tuple = (0.0, 0.0, 0.0)
    resources: dict = field(default_factory=dict)
    budget: float = 0.0
    account: str = ""
    parent: str = ""
    constraints: int = 0
    actual: dict = field(default_factory=dict)
    state: str = ""
    # 日程のファイルが書いた開始と終了の時刻（日）。要約の作業の水準の不等式に使う
    dates: tuple | None = None


@dataclass
class Edge:
    pred: str
    succ: str
    kind: str = "FS"
    lag: float = 0.0


@dataclass
class Plan:
    activities: dict
    edges: list
    start: str
    finish: str
    limits: dict = field(default_factory=lambda: {"agents": 20})
    t_star: float | None = None
    unit: str = "s"
    source: dict = field(default_factory=dict)
    # 日程の要約の作業。辺を持たないので、作業の網（activities）に入れない
    summaries: dict = field(default_factory=dict)


def triple(value):
    if isinstance(value, (int, float)):
        return (float(value),) * 3
    if not isinstance(value, (list, tuple)) or len(value) != 3:
        raise MissingData(f"三点の見積りは、楽観、最頻、悲観の 3 個の値である：{value}")
    return tuple(float(v) for v in value)


def activity(row):
    return Activity(id=str(row["task"]), title=row.get("title", ""), d=triple(row.get("d", 0)),
                    resources={r: triple(v) for r, v in (row.get("resources") or {}).items()},
                    budget=float(row.get("budget") or 0), account=str(row.get("account") or ""),
                    parent=str(row.get("parent") or ""), constraints=int(row.get("constraints") or 0),
                    actual=row.get("actual") or {}, state=row.get("state", ""),
                    dates=(float(row["es"]), float(row["ef"])) if "es" in row and "ef" in row else None)


def edge(row):
    return Edge(str(row["pred"]), str(row["succ"]), row.get("kind", "FS"), float(row.get("lag") or 0))


def checked(acts, edges, start, finish):
    """辺の端と、開始と終了の作業が、作業の網にあることを確かめる。なければ MissingData。"""
    if missing := {x for e in edges for x in (e.pred, e.succ)} - set(acts):
        raise MissingData(f"辺が、tasks にない作業を指す：{'、'.join(sorted(missing))}")
    if start not in acts or finish not in acts:
        raise MissingData("start と finish は、tasks の作業の ID である。")


def activities(rows):
    """(作業の網の作業, 要約の作業)。要約の作業は辺を持たないので、作業の網に入れない。"""
    summary = {str(r["task"]) for r in rows if r.get("summary")}
    built = [activity(r) for r in rows]
    return {a.id: a for a in built if a.id not in summary}, {a.id: a for a in built if a.id in summary}


def from_tpl(data):
    """TPL の JSON（.plan.json）か、jobs/schedule.py の JSON から計画を作る。"""
    acts, summaries = activities(data.get("tasks") or [])
    edges = [edge(e) for e in data.get("edges") or []]
    start, finish = str(data.get("start", "")), str(data.get("finish", ""))
    checked(acts, edges, start, finish)
    limits = {"agents": 20, **(data.get("limits") or {})}
    return Plan(acts, edges, start, finish, limits, data.get("t_star"), "s", data, summaries)


def load(file):
    """TPL か日程のファイルから計画を作る。日程のファイルは jobs/schedule.py（MPXJ）で読む。"""
    file = Path(file)
    if file.name.endswith(".plan.json"):
        return from_tpl(json.loads(file.read_text(encoding="utf-8")))
    from waiso_for_management import runner

    data = runner.run("schedule", file)
    plan = from_tpl(data)
    plan.unit = "d"
    return plan
