"""ISO 10303-21 の DATA 節を、実体の番号 → {型の名前: 属性の列} に読む。

複合の実体（外部の写像）は、型ごとに属性の列を持つ。型の名前は大文字にする。
文字列は値（'' を ' に戻した str）、参照は Ref、列は list、型付きの値（COUNT_MEASURE(4.) など）は (型, 列) にする。
"""
import re
from functools import lru_cache
from pathlib import Path

TOKEN = re.compile(r"\s*('(?:[^']|'')*'|#\d+|\.[A-Za-z0-9_]+\.|[-+]?\d+\.?\d*(?:[Ee][-+]?\d+)?|[A-Za-z_][A-Za-z0-9_]*|[(),$*])")


class Ref(int):
    pass


def _tokens(text):
    pos, out = 0, []
    while (m := TOKEN.match(text, pos)) and m.end() > pos:
        out.append(m.group(1))
        pos = m.end()
    return out


def _value(tokens, i):
    t = tokens[i]
    if t == "(":
        return _list(tokens, i)
    if t[0] == "'":
        return t[1:-1].replace("''", "'"), i + 1
    if t[0] == "#":
        return Ref(t[1:]), i + 1
    if t[0].isalpha() and i + 1 < len(tokens) and tokens[i + 1] == "(":
        args, i = _list(tokens, i + 1)
        return (t.upper(), args), i
    if t[0].isdigit() or t[0] in "+-":
        return float(t), i + 1
    return t, i + 1


def _list(tokens, i):
    out, i = [], i + 1
    while tokens[i] != ")":
        v, i = _value(tokens, i)
        out.append(v)
        if tokens[i] == ",":
            i += 1
    return out, i + 1


def _records(data):
    """DATA 節を、引用符の外の ; で切る。"""
    out, start, quoted = [], 0, False
    for i, c in enumerate(data):
        if c == "'":
            quoted = not quoted
        elif c == ";" and not quoted:
            out.append(data[start:i])
            start = i + 1
    return out


@lru_cache(maxsize=8)
def _read(path, mtime):
    text = Path(path).read_text(encoding="latin-1")
    data = text[text.upper().index("DATA;") + 5:]
    out = {}
    for record in _records(data):
        head, _, body = record.partition("=")
        if not head.strip().startswith("#"):
            continue
        tokens = _tokens(body)
        out[int(head.strip()[1:])] = _complex(tokens) if tokens[0] == "(" else {tokens[0].upper(): _list(tokens, 1)[0]}
    return out


def _complex(tokens):
    parts, i = {}, 1
    while tokens[i] != ")":
        name = tokens[i].upper()
        args, i = _list(tokens, i + 1)
        parts[name] = args
    return parts


def entities(path):
    return _read(str(path), Path(path).stat().st_mtime)


def properties(model, name):
    """名前が name の PROPERTY_DEFINITION ごとに、(定義の先の番号, {表現の要素の名前: 値}) を返す。"""
    reps = {}
    for parts in model.values():
        if args := parts.get("PROPERTY_DEFINITION_REPRESENTATION"):
            reps.setdefault(args[0], []).append(args[1])
    out = []
    for number, parts in model.items():
        args = parts.get("PROPERTY_DEFINITION")
        if not args or args[0] != name:
            continue
        items = {}
        for rep in reps.get(number, []):
            rep_args = next(iter(model[rep].values()))
            for item in rep_args[1]:
                item_parts = model[item]
                item_args = next(iter(item_parts.values()))
                value = item_args[1]
                items[item_args[0]] = value[1][0] if isinstance(value, tuple) else value
        out.append((args[2], items))
    return out
