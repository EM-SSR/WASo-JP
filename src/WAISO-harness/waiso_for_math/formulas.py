"""qmd の数式の LaTeX と行の番号の列。Docs の blocks の数式のブロックと、地の文の行の中の数式を使う。"""
import re

from waiso_for_docs import blocks

INLINE = re.compile(r"(?<![\\$])\$([^$\n]+)\$")


def formulas(file):
    out = []
    for b in blocks.blocks(file):
        if b["kind"] == "math":
            out.append((b["line"], b["raw"].strip()))
        elif b["kind"] in ("paragraph", "list_item", "table_cell"):
            out += [(b["line"], m.group(1).strip()) for m in INLINE.finditer(b["raw"])]
    return out
