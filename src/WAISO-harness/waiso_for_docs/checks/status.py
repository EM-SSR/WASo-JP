"""docs-status：YAML の document_status と、organize の成果物の行の状態の照合（checks.md「判定の値」）。

ψ ⟺ status(δ) ∉ M_μ ∨ (σ(δ) = 承認 ∧ status(δ) ≠ μ̂(δ))。M_μ は organize.plan.MATURITY である。
"""
from waiso_auth import process, thresholds
from waiso_auth.checks import MissingData, finding


def check(file, params):
    from organize import plan

    status = thresholds.header(file).get("document_status")
    if status in (None, ""):
        raise MissingData("YAML の欄 document_status がない。")
    if status not in plan.MATURITY:
        return [dict(finding("docs-status", file, f"document_status の値「{status}」が、成熟度 "
                             f"{'、'.join(plan.MATURITY)} のどれでもない", str(file), "status-unknown"), value=status)]
    _, row = process.row(None, file)
    approved = row and row["state"] == "承認" and row.get("maturity")
    if approved and status != row["maturity"]:
        return [dict(finding("docs-status", file, f"document_status「{status}」が、承認した成熟度"
                             f"「{row['maturity']}」と違う", str(file), "status-mismatch"), value=status)]
    return []
