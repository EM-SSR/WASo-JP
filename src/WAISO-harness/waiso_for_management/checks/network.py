"""作業の網の検査 mg-acyclic、mg-logic、mg-critical-path、mg-float（checks.md「検査」、design.md「検査ごとの設計」）。"""
from collections import deque

from waiso_auth.checks import MissingData, finding
from waiso_for_management import cpm, plan


def row(check, file, message, where, kind, value=""):
    return dict(finding(check, file, message, where, kind), value=str(value))


def check_acyclic(file, params):
    try:
        cpm.order(plan.load(file))
    except cpm.Cycle as err:
        return [row("mg-acyclic", file, f"作業の辺に閉路がある：{err}", str(file), "cycle", err)]
    return []


def logic_kinds(p, a, into, out):
    """作業 a の論理の欠けの (kind, 説明) の列（checks.md の mg-logic の 3 個の条件）。"""
    rules = [
        (a != p.start and not into, "no-predecessor", "先行がない"),
        (a != p.finish and not out, "no-successor", "後続がない"),
        (bool(into) and all(e.kind in ("FF", "SF") for e in into), "dangling-start", "開始日を決める先行がない"),
        (bool(out) and all(e.kind in ("SS", "SF") for e in out), "dangling-finish", "終了日が後続の日付を決めない"),
    ]
    return [(kind, text) for broken, kind, text in rules if broken]


def check_logic(file, params):
    p = plan.load(file)
    found = []
    for a in p.activities:
        into = [e for e in p.edges if e.succ == a]
        out = [e for e in p.edges if e.pred == a]
        found += [row("mg-logic", file, f"作業 {a} の{text}", a, kind, a) for kind, text in logic_kinds(p, a, into, out)]
    return found


def check_critical_path(file, params):
    p = plan.load(file)
    es, ef = cpm.forward(p)
    _, _, tf = cpm.backward(p, es, ef)
    critical = {a for a, v in tf.items() if abs(v) < cpm.EPS}
    seen, queue = {p.start} & critical, deque([p.start] if p.start in critical else [])
    while queue:
        a = queue.popleft()
        for e in p.edges:
            if e.pred == a and e.succ in critical and e.succ not in seen:
                seen.add(e.succ)
                queue.append(e.succ)
    if p.finish in seen:
        return []
    return [row("mg-critical-path", file, "開始から終了まで、総余裕 0 の作業がつながらない", str(file), "broken-path")]


def float_value(p, metric):
    if metric == "tf":
        es, ef = cpm.forward(p)
        return max(cpm.backward(p, es, ef)[2].values())
    if metric == "constraints":
        return sum(a.constraints for a in p.activities.values())
    if metric == "lags":
        return sum(1 for e in p.edges if e.lag != 0)
    raise MissingData(f"規則のパラメーターの metric の値 {metric} は、tf、constraints、lags のどれでもない。")


def check_float(file, params):
    """Q^∅ の規則 WR-5〜WR-7 の v̂。比べ方は waiso_auth.thresholds.judge が判定する。"""
    metric = params.get("metric", "tf")
    value = float_value(plan.load(file), metric)
    return [row("mg-float", file, f"{metric} の値は {value:g}", str(file), metric, value)]
