"""SARIF の診断の判定。sw-lint、sw-type、sw-complexity、sw-5055、sw-proof（software/formalization.md「検査」）。

n_ω(x) は、location が files(x) にあり、level が error か warning の result の数である。lint、type、5055 のしきい値は
出典にないので、重要度の分類の記録のコンポーネントの thresholds の欄に、評価の前に書く（決定 42）。
"""
import datetime

from waiso_auth.checks import MissingData, finding
from waiso_for_software import components
from waiso_for_software.formats import sarif

COUNTED = ("error", "warning")


def _evaluated(file):
    """評価の時刻は、診断の記録を書いた時刻である。"""
    return datetime.datetime.fromtimestamp(file.stat().st_mtime)


def _by_component(record, results):
    out = {c: [] for c in record.components}
    for r in results:
        if (owner := record.owner(r.file)) is not None:
            out[owner.id].append(r)
    return out


def _row(check, file, r, message, kind):
    return dict(finding(check, file, message, f"{r.file}:{r.line}", kind), value=r.rule)


def for_quantity(quantity):
    def check(file, params):
        return counted(file, params, quantity)
    return check


def counted(file, params, quantity):
    """sw-lint と sw-type。quantity は lint か type で、θ の欄の名前でもある。"""
    record = components.find(file)
    rows = []
    for cid, results in _by_component(record, sarif(file)).items():
        hits = [r for r in results if r.level in COUNTED]
        theta = components.threshold(record, record.components[cid], quantity, {}, _evaluated(file))
        if len(hits) > theta:
            rows += [_row(f"sw-{quantity}", file, r, f"{cid}：{r.message}", quantity) for r in hits]
    return rows


def complexity(file, params):
    """v(G_g) > θ_cx。θ_cx は 10（NIST SP 500-235 の 2.5）。コンポーネントが thresholds に complexity_reason を
    書いたときは、NIST が条件付で認める 15 にする。"""
    record = components.find(file)
    rows = []
    for cid, results in _by_component(record, sarif(file)).items():
        comp = record.components[cid]
        theta = params.get("relaxed", 15) if comp.thresholds.get("complexity_reason") else params.get("max", 10)
        rows += [dict(_row("sw-complexity", file, r, f"{cid}：{r.message}", "complexity"),
                      value=str(r.properties["complexity"]))
                 for r in results if r.properties.get("complexity", 0) > theta]
    return rows


def weaknesses(file, params):
    """sw-5055。params の cwe は、特性 χ → CWE の番号の列（ISO/IEC 5055 の本文から取る）。θ の欄の名前は cwe-χ である。"""
    if not params.get("cwe"):
        raise MissingData("規則のパラメーターに、ISO/IEC 5055 の特性ごとの CWE の一覧がない。")
    record = components.find(file)
    rows = []
    for cid, results in _by_component(record, sarif(file)).items():
        for trait, ids in params["cwe"].items():
            hits = [r for r in results if r.cwe & {str(i) for i in ids}]
            theta = components.threshold(record, record.components[cid], f"cwe-{trait}", {}, _evaluated(file))
            if len(hits) > theta:
                rows += [_row("sw-5055", file, r, f"{cid}：{trait}の弱点：{r.message}", trait) for r in hits]
    return rows


def proof(file, params):
    """sw-proof。未完の証明、許可にない公理、失敗した証明のハーネスは、conv が level error の result にする。"""
    return [_row("sw-proof", file, r, r.message, r.rule) for r in sarif(file) if r.level == "error"]
