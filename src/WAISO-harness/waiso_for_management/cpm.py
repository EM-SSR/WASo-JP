"""位相の順序 π、前進と後退の計算、総余裕 TF、資源の使用量 u_r(τ)（checks.md「非巡回と CPM」「資源」）。

前進の計算は、辺の種類ごとの不等式を満たす最も早い ES を取る。
FS：ES_j ≥ EF_i + l、SS：ES_j ≥ ES_i + l、FF：EF_j ≥ EF_i + l、SF：EF_j ≥ ES_i + l、EF = ES + d̂。
"""
from graphlib import CycleError, TopologicalSorter

EPS = 1e-9


class Cycle(Exception):
    def __init__(self, nodes):
        super().__init__("、".join(nodes))
        self.nodes = nodes


def order(plan):
    """位相の順序の作業の ID の列。閉路があれば Cycle（閉路の作業の列を持つ）。"""
    graph = {a: set() for a in plan.activities}
    for e in plan.edges:
        graph[e.succ].add(e.pred)
    try:
        return list(TopologicalSorter(graph).static_order())
    except CycleError as err:
        raise Cycle([str(n) for n in err.args[1]]) from None


def modes(plan):
    return {a.id: a.d[1] for a in plan.activities.values()}


def forward(plan, durations=None):
    durations = durations or modes(plan)
    into = {a: [] for a in plan.activities}
    for e in plan.edges:
        into[e.succ].append(e)
    es, ef = {}, {}
    for a in order(plan):
        d = durations[a]
        bound = 0.0
        for e in into[a]:
            bound = max(bound, {"FS": ef[e.pred] + e.lag, "SS": es[e.pred] + e.lag,
                                "FF": ef[e.pred] + e.lag - d, "SF": es[e.pred] + e.lag - d}[e.kind])
        es[a], ef[a] = bound, bound + d
    return es, ef


def backward(plan, es, ef, durations=None):
    """(LS, LF, TF)。終了の作業の LF は、その EF である。"""
    durations = durations or modes(plan)
    out = {a: [] for a in plan.activities}
    for e in plan.edges:
        out[e.pred].append(e)
    end = ef[plan.finish]
    ls, lf = {}, {}
    for a in reversed(order(plan)):
        d = durations[a]
        bound = end
        for e in out[a]:
            # 各不等式を、先行の作業の EF の上限に書き直す
            bound = min(bound, {"FS": ls[e.succ] - e.lag, "SS": ls[e.succ] - e.lag + d,
                                "FF": lf[e.succ] - e.lag, "SF": lf[e.succ] - e.lag + d}[e.kind])
        lf[a], ls[a] = bound, bound - d
    return ls, lf, {a: ls[a] - es[a] for a in plan.activities}


def usage(plan, es, ef):
    """資源ごとの (使用量の最大値, その時刻)。u_r(τ) = Σ_{ES_a ≤ τ < EF_a} ρ̂_{a,r} を、ES の時刻 τ で数える。"""
    peaks = {}
    for tau in sorted(set(es.values())):
        running = [a for a in plan.activities.values() if es[a.id] <= tau < ef[a.id]]
        for r in {r for a in running for r in a.resources}:
            value = sum(a.resources[r][1] for a in running if r in a.resources)
            if value > peaks.get(r, (float("-inf"), None))[0]:
                peaks[r] = (value, tau)
    return peaks
