"""ドキュメントのブロックの列と、見出しの木 H(δ)。jobs/blocks.py の結果を、ファイルの SHA-256 ごとに 1 回だけ計算する。"""
import functools
import hashlib
from pathlib import Path

from waiso_for_docs import runner

# body(h) に数えるブロック（formalization.md「成果物の条件」）
BODY = {"paragraph", "list_item", "table_cell", "math", "code"}


@functools.lru_cache(maxsize=256)
def _parsed(path, digest):
    return tuple(runner.run("blocks", path))


def blocks(file):
    file = Path(file)
    return _parsed(str(file), hashlib.sha256(file.read_bytes()).hexdigest())


def _parents(levels):
    """見出しの段の列から、各見出しの親の添字（なければ None）を決める。"""
    parents, stack = [], []
    for n, level in enumerate(levels):
        while stack and levels[stack[-1]] >= level:
            stack.pop()
        parents.append(stack[-1] if stack else None)
        stack.append(n)
    return parents


def headings(file):
    """見出しの列。各見出しは、parent と children（見出しの列の添字）、body（下のブロックの数）、
    hang（最初の子の見出しより前にある、下のブロックの数）を持つ。"""
    items = list(blocks(file))
    heads = [i for i, b in enumerate(items) if b["kind"] == "heading"]
    levels = [items[i]["level"] for i in heads]
    parents = _parents(levels)

    def count(start, stop):
        return sum(1 for b in items[start:stop] if b["kind"] in BODY)

    out = []
    for n, i in enumerate(heads):
        children = [m for m, p in enumerate(parents) if p == n]
        end = next((heads[m] for m in range(n + 1, len(heads)) if levels[m] <= levels[n]), len(items))
        first = heads[children[0]] if children else end
        out.append({**items[i], "parent": parents[n], "children": children,
                    "body": count(i + 1, end), "hang": count(i + 1, first)})
    return out
