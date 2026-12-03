"""地の文 prose(δ) と、文、段落、行への分け方（docs/waiso-auth/documentation/checks.md「地の文」）。

地の文は、段落、列の項目、表のセルの text である。YAML のヘッダー、コード、数式、URL、引用は含まない。
"""
import re

from waiso_for_docs.blocks import blocks

PROSE = {"paragraph", "list_item", "table_cell"}


def prose(file, cells=True):
    kinds = PROSE if cells else PROSE - {"table_cell"}
    return [b for b in blocks(file) if b["kind"] in kinds]


def sentences(block):
    """「。」かブロックの終わりで区切った文の列。空の文は除く。"""
    return [s.strip() for s in re.split(r"(?<=。)", block["text"]) if s.strip()]


def paragraphs(file):
    return [b for b in blocks(file) if b["kind"] == "paragraph"]


def lines(file):
    """地の文の行の列（表のセルを除く）。各行は (ブロックの行の番号 + 行の位置, 文字列) である。"""
    out = []
    for b in prose(file, cells=False):
        out += [(b["line"] + n, text.strip()) for n, text in enumerate(b["text"].split("\n")) if text.strip()]
    return out
