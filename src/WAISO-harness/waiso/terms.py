"""用語集の表の、英語と訳語の対の列。Docs の検査 docs-terms が使う（docs/waiso-auth/documentation/checks.md「用語の一貫性」）。

用語集の表は、docs/md-ref/WAISO-JP/glossary.md と、そこからリンクした主題ごとの表のファイルにある。
表は、見出しの行が「| 英語 | 訳語 |」で始まる markdown の表である。
"""
import re
from functools import lru_cache

from waiso import REPO

GLOSSARY = REPO / "docs" / "md-ref" / "WAISO-JP" / "glossary.md"
LINK = re.compile(r"\]\((glossary/[^)#\s]+\.md)\)")


def tables():
    linked = [(GLOSSARY.parent / p).resolve() for p in LINK.findall(GLOSSARY.read_text(encoding="utf-8"))]
    return [f for f in dict.fromkeys([GLOSSARY, *linked]) if f.is_file()]


def _rows(text):
    inside = False
    for line in text.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")] if line.startswith("|") else None
        if cells and cells[:2] == ["英語", "訳語"]:
            inside = True
        elif inside and cells and not set(line) <= set("|-: "):
            yield cells[0], cells[1]
        elif cells is None:
            inside = False


@lru_cache
def entries():
    """(英語, 訳語) の対の列。重なる対は 1 個にする。"""
    return tuple(dict.fromkeys(pair for f in tables() for pair in _rows(f.read_text(encoding="utf-8"))
                               if pair[0] and pair[1]))
