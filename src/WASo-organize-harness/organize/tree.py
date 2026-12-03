"""ディレクトリーとファイルの検査（D-1〜D-5、F-1）。

V(r) は、ルート r の下から data/ignore.txt のパターン X に当たるパスを除いた木である。
"""
import fnmatch
import re
from functools import lru_cache
from pathlib import Path

from organize import DATA, finding

# しきい値は formalization.md の式の値。DEPTH は D-1 の δ、BREADTH は D-2 の β、MD_* は F-1。
DEPTH = 2
BREADTH = 32
MD_CHARS = 14_000
MD_HEADINGS = 40
NUMBERED = re.compile(r"\d{1,3}[_. \-]")
# 箇条の番号だけの名前（3.6.1.qmd、10.1-01.qmd）は、原文の箇所を表す名前で、並び順の番号ではない
CLAUSE = re.compile(r"\d+(?:[.\-]\d+)*")
HEADING = re.compile(r"^#{1,6} ", re.M)


@lru_cache
def ignore_patterns():
    lines = (DATA / "ignore.txt").read_text(encoding="utf-8").splitlines()
    return tuple(l.strip() for l in lines if l.strip() and not l.startswith("#"))


def ignored(root, path):
    rel = path.relative_to(root).as_posix()
    return any(fnmatch.fnmatch(rel, p) or fnmatch.fnmatch(path.name, p) for p in ignore_patterns())


def walk(root):
    """(ディレクトリー, 直下の要素) を深さ優先で返す。"""
    stack = [root]
    while stack:
        d = stack.pop()
        try:
            kids = sorted((c for c in d.iterdir() if not ignored(root, c)), key=lambda c: c.name)
        except OSError:
            continue
        yield d, kids
        stack.extend(reversed([c for c in kids if c.is_dir()]))


def rel(root, path):
    return path.relative_to(root).as_posix() or "."


def check_dir(root, d, kids):
    out = []
    where = rel(root, d)
    depth = len(d.relative_to(root).parts)
    # 深すぎる枝は、最初に基準を超えた段で 1 回だけ数える
    if depth == DEPTH + 1:
        below = sum(1 for _ in walk(d)) - 1
        tail = f"。この下にディレクトリーが {below} 個ある" if below else ""
        out.append(finding("D-1", where, f"深さ {depth}（基準 {DEPTH}）{tail}"))
    if len(kids) > BREADTH:
        out.append(finding("D-2", where, f"直下の要素が {len(kids)} 個（上限 {BREADTH}）"))
    files = [k for k in kids if k.is_file()]
    if files and not any(k.name == "README.md" for k in files):
        out.append(finding("D-3", where, f"ファイルが {len(files)} 個あり、README.md がない"))
    if not any(d.iterdir()):
        out.append(finding("D-4", where, "中身のないディレクトリー"))
    for k in kids:
        if NUMBERED.match(k.name) and not (k.is_file() and CLAUSE.fullmatch(k.stem)):
            out.append(finding("D-5", rel(root, k), f"名前が番号で始まる：{k.name}", quote=k.name))
    return out


def check_markdown(root, path, text):
    heads = len(HEADING.findall(text))
    if len(text) > MD_CHARS or heads > MD_HEADINGS:
        return [finding("F-1", rel(root, path),
                        f"{len(text):,} 字、見出し {heads} 個（上限 {MD_CHARS:,} 字、{MD_HEADINGS} 個）")]
    return []


def resolve(root):
    path = Path(root).expanduser()
    if not path.is_dir():
        raise ValueError(f"ディレクトリーを指定する：{root}")
    return path.resolve()
