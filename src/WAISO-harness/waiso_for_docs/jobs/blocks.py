"""qmd と markdown のファイルを、ブロックの列の JSON にする。uv の環境で走らせる（waiso_for_docs/runner.py）。

使い方：python blocks.py ファイル
各ブロックは、kind、raw、line、level、ordered、text、id を持つ（docs/waiso-auth/documentation/design.md「ドキュメントの解析」）。
"""
import json
import re
import sys
import unicodedata
from pathlib import Path

from markdown_it import MarkdownIt
from mdit_py_plugins.dollarmath import dollarmath_plugin
from mdit_py_plugins.front_matter import front_matter_plugin

DIV = re.compile(r"^:::+\s*(\{[^}]*\})?\s*$")
ANCHOR = re.compile(r"\s*\{#([^}\s]+)[^}]*\}\s*$")
# 行の中のコード、数式、URL は、地の文から除く（checks.md「地の文」）
INLINE = [re.compile(r"`[^`\n]+`"), re.compile(r"\$[^$\n]+\$"), re.compile(r"https?://\S+")]
# 画像は地の文から除き、リンクは表示の文字列だけを残す（参照先のパスは地の文でない）
IMAGE = re.compile(r"!\[[^\]\n]*\]\([^)\n]*\)")
LINK = re.compile(r"\[([^\]\n]*)\]\([^)\n]*\)")
LEAF = {"fence": "code", "code_block": "code", "math_block": "math", "html_block": "html", "front_matter": "front_matter"}


def auto_id(title):
    """pandoc の auto_identifiers の規則：小文字にし、英数字と _ - . と空白以外を除き、空白を - にする。"""
    s = unicodedata.normalize("NFC", title).lower()
    s = "".join(c for c in s if c.isalnum() or c in "_-. ")
    return re.sub(r"\s+", "-", s.strip()) or "section"


def plain(raw):
    raw = LINK.sub(r"\1", IMAGE.sub(" ", raw))
    for pattern in INLINE:
        raw = pattern.sub(" ", raw)
    return raw


def block(kind, raw, line, level=0, ordered=False, text="", anchor=None):
    return {"kind": kind, "raw": raw, "line": line, "level": level, "ordered": ordered, "text": text, "id": anchor}


def divs(source):
    """div の行を空行に替えた本文と、属性を持つ div のブロックの列。"""
    lines, found = source.split("\n"), []
    for i, line in enumerate(lines):
        m = DIV.match(line)
        if not m:
            continue
        if m.group(1):
            anchor = re.search(r"#([^\s}]+)", m.group(1))
            found.append(block("div", m.group(1), i + 1, anchor=anchor.group(1) if anchor else None))
        lines[i] = ""
    return "\n".join(lines), found


class Walker:
    """トークンの列をたどり、列の入れ子、表のセル、引用の中かを数えながらブロックを作る。"""

    def __init__(self):
        self.lists, self.quote, self.cell, self.out = [], 0, False, []

    def heading(self, t, inline):
        m = ANCHOR.search(inline.content)
        title = ANCHOR.sub("", inline.content).strip()
        self.out.append(block("heading", inline.content, t.map[0] + 1, int(t.tag[1]), text=plain(title),
                              anchor=m.group(1) if m else auto_id(title)))

    def text(self, t, line):
        kind = "quote" if self.quote else "table_cell" if self.cell else "list_item" if self.lists else "paragraph"
        self.out.append(block(kind, t.content, line, len(self.lists), bool(self.lists and self.lists[-1]),
                              plain(t.content)))

    def track(self, t):
        """列の入れ子、引用の深さ、表のセルの中かを、開きと閉じのトークンで数える。"""
        if t.type.endswith("list_open"):
            self.lists.append(t.type == "ordered_list_open")
        elif t.type.endswith("list_close"):
            self.lists.pop()
        self.quote += {"blockquote_open": 1, "blockquote_close": -1}.get(t.type, 0)
        self.cell = t.type in ("th_open", "td_open") or (self.cell and t.type not in ("th_close", "td_close"))

    def leaf(self, t):
        # このリポジトリーのドキュメントは、数式を ```math の囲みで書く
        kind = "math" if t.type == "fence" and t.info.strip() == "math" else LEAF[t.type]
        self.out.append(block(kind, t.content, (t.map or [0])[0] + 1))

    def walk(self, tokens):
        for i, t in enumerate(tokens):
            self.track(t)
            if t.type == "heading_open":
                self.heading(t, tokens[i + 1])
            elif t.type == "inline" and tokens[i - 1].type in ("paragraph_open", "th_open", "td_open"):
                self.text(t, (t.map or tokens[i - 1].map or [0])[0] + 1)
            elif t.type in LEAF:
                self.leaf(t)
        return self.out


def blocks(source):
    body, found = divs(source)
    md = MarkdownIt("commonmark").enable("table").use(front_matter_plugin).use(dollarmath_plugin)
    return sorted(found + Walker().walk(md.parse(body)), key=lambda b: b["line"])


if __name__ == "__main__":
    print(json.dumps(blocks(Path(sys.argv[1]).read_text(encoding="utf-8")), ensure_ascii=False))
