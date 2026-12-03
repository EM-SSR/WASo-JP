"""出来高と同時信頼水準の検査 mg-evm、mg-jcl（checks.md「EVM」「JCL」、design.md「EVM」「JCL」）。

mg-evm の kind：tcpi（TCPI − CPI > 0.05）、spi（SPI が [0.90, 1.10] の外で処置がない作業）、cpi（Q^∅ の規則 WR-13 の v̂）。
CMR の YAML の欄 evm は、BAC、BCWS、BCWP、ACWP と、作業ごとの値の列 activities（id、spi）を持つ。
"""
from pathlib import Path

from waiso_auth import artifact, thresholds
from waiso_auth.checks import MissingData
from waiso_for_management import cpm, evm, jcl, parameters, plan
from waiso_for_management.checks.network import row

TCPI_GAP = 0.05
SPI_BAND = (0.90, 1.10)
JCL_TARGET, JCL_MIN = 0.70, 0.50
DECISION_TYPE = "レビューの決定の記録"


def tpl_values(file, p):
    """TPL の (BAC, BCWS, BCWP, ACWP) と、作業ごとの SPI。時刻 τ は、完了した作業の実績の終了の最大値である。"""
    _, ef = cpm.forward(p)
    tau = max((float(a.actual.get("end") or 0) for a in p.activities.values() if a.state == "完了"), default=0.0)
    due = [a for a in p.activities.values() if ef[a.id] <= tau and a.budget]
    return evm.from_plan(p, ef, tau), [(a.id, 1.0 if a.state == "完了" else 0.0) for a in due]


def document_values(head):
    data = head.get("evm") or {}
    try:
        totals = tuple(float(data[k]) for k in ("BAC", "BCWS", "BCWP", "ACWP"))
    except KeyError as err:
        raise MissingData(f"YAML の欄 evm に {err} がない。") from None
    return totals, [(str(a["id"]), float(a["spi"])) for a in data.get("activities") or []]


def check_evm(file, params):
    file = Path(file)
    head = thresholds.header(file)
    totals, spis = tpl_values(file, plan.load(file)) if file.name.endswith(".plan.json") else document_values(head)
    eac, late = parameters.use(head, ["eac"], parameters.evaluated(head, "WR-11"))
    if late:
        return [row("mg-evm", file, "EAC の式を、評価の後に書いた", str(file), "parameter-late")]
    v = evm.values(*totals, eac["eac"])
    if params.get("metric") == "cpi":
        return [row("mg-evm", file, f"CPI = {v['CPI']:.3f}", str(file), "cpi", f"{v['CPI']:.6f}")]
    out = []
    if v["TCPI"] - v["CPI"] > TCPI_GAP:
        out.append(row("mg-evm", file, f"TCPI − CPI = {v['TCPI'] - v['CPI']:.3f} が {TCPI_GAP} を超える", str(file),
                       "tcpi", f"{v['TCPI'] - v['CPI']:.6f}"))
    acted = {str(a.get("activity")) for a in head.get("actions") or []}
    out += [row("mg-evm", file, f"作業 {a} の SPI {s:.2f} が [{SPI_BAND[0]}, {SPI_BAND[1]}] の外で、資源を移す処置がない",
                a, "spi", s) for a, s in spis if not SPI_BAND[0] <= s <= SPI_BAND[1] and a not in acted]
    return out


def has_reason(file):
    """成果物のディレクトリーから親へたどり、jcl_reason を持つレビューの決定の記録があるか。"""
    for folder in [Path(file).parent, *Path(file).parent.parents]:
        for doc in folder.glob("*.qmd"):
            if DECISION_TYPE in artifact.types(doc) and thresholds.header(doc).get("jcl_reason"):
                return True
    return False


def check_jcl(file, params):
    file = Path(file)
    head = thresholds.header(file)
    if file.name.endswith(".plan.json"):
        keys = ["jcl_distribution", "jcl_samples", "jcl_seed"]
        values, late = parameters.use(head, keys, parameters.evaluated(head, "WR-14"))
        if late:
            return [row("mg-jcl", file, f"計算の値 {'、'.join(late)} を、評価の後に書いた", str(file), "parameter-late")]
        value = jcl.estimate(plan.load(file), values["jcl_samples"], values["jcl_seed"])
    else:
        value = ((head.get("results") or {}).get("WR-14") or {}).get("value")
        if value is None:
            raise MissingData("YAML の results に、WR-14 の JCL の値がない。")
        value = float(value)
    # WR-14 は下限（既定 0.50）を下回る JCL、WR-42 は目標（既定 0.70）を下回り理由のない JCL を受け持つ
    floor, target = float(params.get("floor", JCL_MIN)), float(params.get("target", JCL_TARGET))
    if value < floor:
        return [row("mg-jcl", file, f"JCL = {value:.3f} が下限 {floor} を下回る", str(file), "jcl-floor", f"{value:.4f}")]
    if value < target and not has_reason(file):
        return [row("mg-jcl", file, f"JCL = {value:.3f} が目標 {target} を下回り、レビューの決定の記録に理由がない",
                    str(file), "jcl-reason", f"{value:.4f}")]
    return []
