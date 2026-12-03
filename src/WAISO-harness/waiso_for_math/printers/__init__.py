"""枝の系統ごとの定理の形式の文 stmt_b(P, λ)（docs/waiso-auth/math/design-branches-printers.md、変更 H6）。

文は、ツールの出力の空白の連なりを空白 1 個にし、両端の空白を除いた文字列である。正規化は全ての系統で同じである。
ツールがないか、文を出力できないときは MissingData を送る。
"""
import re

from waiso_for_math.printers import isabelle, lean, rocq, smt, sos


def normalize(text):
    return re.sub(r"\s+", " ", text).strip()


FAMILIES = {"lean": lean.stmt, "rocq": rocq.stmt, "isabelle": isabelle.stmt, "smt": smt.stmt, "sos": sos.stmt}


def stmt(family, project, name):
    return normalize(FAMILIES[family](project, name))
