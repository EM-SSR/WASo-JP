"""成果物の条件 deliv(δ)（docs/waiso-auth/documentation/formalization.md「成果物の条件」）。

deliv(δ) ⟺ row ≠ ⊥ ∧ σ = 承認 ∧ μ̂ ⪰ μ*(δ, k*) ∧ miss = ∅ ∧ unresolved = ∅ ∧ submit ∧ hum。
k* は今の工程を終えるレビュー（organize の current）である。メモ書きは、deliv(δ) が偽のドキュメントである。
"""
from pathlib import Path

from waiso_auth import REPO, process, review, rules, verify
from waiso_for_docs import items
from waiso_for_docs.checks import structure


def maturity_ok(snap, row):
    from organize import plan

    if snap["current"] is None:
        return True
    order = {r["review"]: i for i, r in enumerate(snap["reviews"])}
    need = plan.required(snap["maturity"].get(row["code"], {}), order, order[snap["current"]])
    return need is None or plan.rank(row.get("maturity")) >= plan.MATURITY.index(need)


def human_done(found):
    """hum(δ)：判定者が LH の規則に、人間の判定を待つ所見がない。"""
    aesthetic = {q["ID"] for q in rules.table() if q["判定者"] == "LH"}
    return not any(f.get("rule") in aesthetic and f.get("z") == "人の確認" for f in found)


def deliv(store, path):
    """7 個の項の真偽と、その積。"""
    file = (REPO / path).resolve() if not Path(path).is_absolute() else Path(path)
    snap, row = process.row(store, file)
    found = verify.latest(path)
    terms = {"row": row is not None,
             "approved": bool(row and row["state"] == "承認"),
             "maturity": bool(row and maturity_ok(snap, row)),
             "miss": not items.miss(file),
             "unresolved": not structure.check_placeholder(file, {}),
             "submit": review.submit(found),
             "hum": human_done(found)}
    return {**terms, "deliv": all(terms.values())}
