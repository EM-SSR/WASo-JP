"""docs-terms：用語の書き方の一貫性（checks.md「用語の一貫性」）。

J_δ(t) は、地の文に出る用語 t の書き方の集合である。英語の見出し語は、大文字と小文字を区別せず、英字の語の境界で探す。
訳語は、文字列の一致で探す。|J_δ(t)| ≥ 2 の用語が違反である。
"""
import re

from waiso import terms
from waiso_auth.checks import finding
from waiso_for_docs import prose


def english(word):
    return re.compile(r"(?<![A-Za-z])" + re.escape(word) + r"(?![A-Za-z])", re.IGNORECASE)


def check(file, params):
    text = "\n".join(b["text"] for b in prose.prose(file))
    out = []
    for en, ja in terms.entries():
        if en == ja or ja not in text or not english(en).search(text):
            continue
        out.append(dict(finding("docs-terms", file, f"用語「{en}」を、英語と訳語「{ja}」の両方で書いている", str(file),
                                "inconsistent"), value=f"{en}、{ja}"))
    return out
