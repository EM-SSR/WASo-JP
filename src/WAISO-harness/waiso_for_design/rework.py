"""評価の結果で、ISO 9241-210 の活動 p に戻ったときのやり直し（決定 39、design/formalization.md「工程と成果物」）。

redo(p) = {r ∈ Φ_Design : idx(r) ≥ idx(κ_Design(p))}。最初に出すレビューが redo(p) にある承認済みの成果物を「要更新」に戻す。
戻る先の p は、人間が管理 GUI で選ぶ。
"""
import time

from waiso_auth import process

ACTIVITIES = {"7.2": "SRR", "7.3": "SRR", "7.4 構想": "PDR", "7.4 具体化": "CDR", "7.5": "QR"}


def redo(store, root, activity):
    """戻した成果物の記号の列。organize の状態機械は「承認」から出る遷移を持たないので、ここで直接「要更新」にする。"""
    from organize import plan
    from organize.plugin import root_of

    if activity not in ACTIVITIES:
        raise ValueError(f"活動は {'、'.join(ACTIVITIES)} のどれかにする。")
    proj = plan.project(store, str(root_of(root)))
    if proj is None:
        raise ValueError(f"{root} は工程の表に登録していない。")
    order = [code for code, _ in process.REVIEWS]
    start = order.index(ACTIVITIES[activity])
    codes = [d["code"] for d in plan.deliverables(store, proj) if d["state"] == "承認" and order.index(d["phase"]) >= start]
    for code in codes:
        store.run("UPDATE org_deliverables SET state = '要更新', updated = ? WHERE project = ? AND code = ?",
                  time.time(), proj["id"], code)
    return codes
