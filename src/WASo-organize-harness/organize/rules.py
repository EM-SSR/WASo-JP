"""規則の集合 Q を docs/organize/rules.md の表から読む。

表の行は「| ID | 規則 | 範囲 |」で、範囲は S、W'、N、F のどれかである。
"""
import re
from functools import lru_cache

from organize import RULES_MD

RULE_ID = re.compile(r"[PDFCNA]-\d+")


@lru_cache
def table():
    rows = []
    for line in RULES_MD.read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 3 and RULE_ID.fullmatch(cells[0]):
            rows.append({"id": cells[0], "text": cells[1], "scope": cells[2]})
    return rows


def text(rule_id):
    return next(r["text"] for r in table() if r["id"] == rule_id)


def lookup(rule_id):
    return next((r["text"] for r in table() if r["id"] == rule_id), None)


def censor_text(censor, paths=None):
    """WASo-JP のエディター censor（W'、N、F）に渡すルールの本文に足す節。構造の規則は、対象のパスで絞らない。"""
    rows = [r for r in table() if r["scope"] == censor]
    if not rows:
        return ""
    return ("## プロジェクトの構造の規則（docs/organize/rules.md）\n\n"
            + "\n".join(f"- {r['id']}：{r['text']}" for r in rows))
