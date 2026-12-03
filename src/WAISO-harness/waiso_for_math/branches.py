"""定理と証明の対応の記録（THM）の行を、ブランチごとの行として読む（docs/waiso-auth/math/design-branches.md、変更 H6）。

1 個の行は 1 本のブランチである。既存の記録の行は、欄 lean を持ち、欄 branch を持たない。その行は branch が lean の行として読む。
"""
from dataclasses import dataclass
from pathlib import Path

from waiso_auth.checks import MissingData

# ブランチの種類 → 文の出力の系統。同じ系統のブランチは、同じ方法で文を出力する
BRANCHES = {"lean": "lean", "lean4lean": "lean", "nanoda": "lean", "geocoq": "rocq", "rocq-qe": "rocq", "rocq": "rocq",
            "isabelle": "isabelle", "z3": "smt", "cvc5": "smt", "sos": "sos"}


@dataclass(frozen=True)
class Row:
    label: str
    document: str
    branch: str
    name: str
    project: Path
    proof: Path
    # 記録の YAML の行の辞書そのもの。承認はこの辞書を書き換えるので、既存の行の形が保たれる
    raw: dict


def _branch_and_name(raw, where):
    if "branch" in raw and "lean" in raw:
        raise MissingData(f"{where} の行が branch と lean の両方を持つ。")
    if "branch" not in raw:
        return "lean", raw.get("lean")
    if raw["branch"] not in BRANCHES:
        raise MissingData(f"{where} の branch {raw['branch']} は、ブランチの種類（{'、'.join(BRANCHES)}）の外である。")
    if not raw.get("name"):
        raise MissingData(f"{where} の行に name がない。")
    return raw["branch"], raw["name"]


def _path(record, raw, head, key, where):
    value = raw.get(key) or head.get(key)
    if not value:
        raise MissingData(f"{where} の行の {key} が、行にもヘッダーにもない。")
    return record.parent / value


def rows(record, head):
    """記録の theorems の全ての行。同じラベルとブランチの行が 2 個以上あれば MissingData。"""
    record = Path(record)
    out, seen = [], set()
    for raw in head.get("theorems") or []:
        label = raw.get("label")
        where = f"ラベル {label}（ブランチ {raw.get('branch', 'lean')}）"
        branch, name = _branch_and_name(raw, where)
        if (label, branch) in seen:
            raise MissingData(f"{where} の行が 2 個以上ある。")
        seen.add((label, branch))
        out.append(Row(label, raw.get("document", ""), branch, name, _path(record, raw, head, "project", where),
                       _path(record, raw, head, "proof", where), raw))
    order = list(BRANCHES)
    return sorted(out, key=lambda r: order.index(r.branch))
