"""名前の検査（N-1〜N-3）。言語ごとの検査が、定義した名前の列を渡す。

名前の列の要素は (名前, 行, 最上位か, 種類) で、種類は function、class、variable である。
"""
import re

from organize import finding

# N-1
HUNGARIAN = re.compile(r"(sz|psz|lpsz|lp|dw|str|arr|obj)[A-Z]")
SNAKE = re.compile(r"[a-z][a-z0-9]*(_[a-z0-9]+)+")
CAMEL = re.compile(r"[a-z][a-z0-9]*([A-Z][a-z0-9]*)+")
# N-2
MIN_TOP = 3


def style(name):
    bare = name.strip("_")
    if SNAKE.fullmatch(bare):
        return "snake"
    if CAMEL.fullmatch(bare):
        return "camel"
    return None


def names_findings(path, names):
    out, seen = [], set()
    by_style = {"snake": [], "camel": []}
    for name, line, top, kind in names:
        if (name, line) in seen:
            continue
        seen.add((name, line))
        if HUNGARIAN.match(name):
            out.append(finding("N-1", path, f"型を表す接頭辞の名前：{name}", line, name))
        if top and kind != "class" and len(name.strip("_")) < MIN_TOP and not name.startswith("__"):
            out.append(finding("N-2", path, f"最上位の名前が {len(name.strip('_'))} 字：{name}", line, name))
        if kind != "class" and not name.isupper():
            s = style(name)
            if s:
                by_style[s].append((name, line))
    if by_style["snake"] and by_style["camel"]:
        minor = min(by_style.values(), key=len)
        major = "snake" if minor is by_style["camel"] else "camel"
        sample = "、".join(n for n, _ in minor[:5])
        out.append(finding("N-3", path, f"{major} の名前が {len(by_style[major])} 個、そろっていない名前が "
                                        f"{len(minor)} 個：{sample}", minor[0][1], minor[0][0]))
    return out
