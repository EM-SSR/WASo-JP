"""JavaScript のファイルの検査（F-2、C-1、C-2、N-1〜N-3）。

構文木を作らずに字句で読む。文字列とコメントを空白に置き換えた本文（mask）で、
関数と名前と波かっこの対応を探す。正規表現のリテラルは文字列として扱わない。
"""
import re

from organize import finding
from organize.naming import names_findings

# F-2
FN_LINES = 60
DIRECTIVES = ("eslint", "@ts-", "prettier-ignore", "jshint", "global ")
IDENT = r"[A-Za-z_$][\w$]*"
KEYWORDS = {"if", "for", "while", "switch", "catch", "function", "return", "with"}
FUNCTION = re.compile(
    rf"\bfunction\s*\*?\s*(?P<a>{IDENT})\s*\("
    rf"|\b(?:const|let|var)\s+(?P<b>{IDENT})\s*=\s*(?:async\s*)?(?:function\b|\([^()]*\)\s*=>|{IDENT}\s*=>)"
    rf"|^[ \t]*(?:async\s+)?(?P<c>{IDENT})\s*\([^()]*\)\s*\{{", re.M)
DECLARE = re.compile(rf"\b(const|let|var)\s+(?P<name>{IDENT})|\bclass\s+(?P<cls>{IDENT})")


def scan(text):
    """(mask, comments)。comments は (行, 本文, 前にコードがあるか) の列。"""
    mask, comments = list(text), []
    i, n, line, code_before = 0, len(text), 1, False

    def blank(a, b):
        for k in range(a, b):
            if mask[k] != "\n":
                mask[k] = " "

    while i < n:
        c = text[i]
        if c == "\n":
            line, code_before, i = line + 1, False, i + 1
        elif text.startswith("//", i):
            j = text.find("\n", i)
            j = n if j < 0 else j
            comments.append((line, text[i + 2:j].strip(), code_before))
            blank(i, j)
            i = j
        elif text.startswith("/*", i):
            j = text.find("*/", i + 2)
            j = n if j < 0 else j + 2
            comments.append((line, text[i + 2:j - 2].strip(), code_before))
            blank(i, j)
            line += text.count("\n", i, j)
            i = j
        elif c in "'\"`":
            j = i + 1
            while j < n and text[j] != c:
                j += 2 if text[j] == "\\" else 1
            blank(i + 1, min(j, n))
            line += text.count("\n", i, j)
            code_before, i = True, j + 1
        else:
            code_before = code_before or not c.isspace()
            i += 1
    return "".join(mask), comments


def close_brace(mask, start):
    depth = 0
    for k in range(start, len(mask)):
        if mask[k] == "{":
            depth += 1
        elif mask[k] == "}":
            depth -= 1
            if depth == 0:
                return k
    return len(mask) - 1


def line_of(mask, pos):
    return mask.count("\n", 0, pos) + 1


def comment_lines_above(lines, first):
    n, i = 0, first - 2
    while i >= 0 and lines[i].strip().startswith(("//", "/*", "*")):
        n, i = n + 1, i - 1
    return n


def function_findings(path, text, mask):
    out, lines = [], text.splitlines()
    for m in FUNCTION.finditer(mask):
        name = m.group("a") or m.group("b") or m.group("c")
        if name in KEYWORDS:
            continue
        brace = mask.find("{", m.end() - 1)
        if brace < 0 or mask[m.end() - 1:brace].count("\n") > 1:
            continue
        first, last = line_of(mask, m.start()), line_of(mask, close_brace(mask, brace))
        size = sum(1 for l in lines[first - 1:last] if l.strip())
        if size > FN_LINES:
            out.append(finding("F-2", path, f"関数 {name} が {size} 行（上限 {FN_LINES}）", first, name))
        body = sum(1 for l in mask.splitlines()[first:last - 1] if l.strip())
        above = comment_lines_above(lines, first)
        if body and above > body:
            out.append(finding("C-2", path, f"関数 {name} のコメント {above} 行が本体 {body} 行より長い", first, name))
    return out


def defined_names(text, mask):
    lines = mask.splitlines()
    for m in DECLARE.finditer(mask):
        ln = line_of(mask, m.start())
        row = lines[ln - 1]
        top = not row[:1].isspace() and row.strip() != ""
        if m.group("cls"):
            yield m.group("cls"), ln, top, "class"
        else:
            yield m.group("name"), ln, top, "variable"
    for m in FUNCTION.finditer(mask):
        name = m.group("a") or m.group("c")
        if name and name not in KEYWORDS:
            ln = line_of(mask, m.start())
            yield name, ln, not lines[ln - 1][:1].isspace(), "function"


def check(path, text):
    mask, comments = scan(text)
    out = [finding("C-1", path, "文と同じ行の後ろのコメント", line, body[:60])
           for line, body, code_before in comments if code_before and not body.startswith(DIRECTIVES)]
    return function_findings(path, text, mask) + out + names_findings(path, list(defined_names(text, mask)))
