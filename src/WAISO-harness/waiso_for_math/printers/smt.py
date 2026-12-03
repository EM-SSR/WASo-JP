"""SMT の系統：.smt2 のファイルを構文解析し、宣言の列 D と、最後の (assert (not φ)) の φ を |- でつないだ文。

ソルバーは呼ばない。注釈、空白、set-option、:named などの属性は文に入らない。push と pop があるファイルは、どの assert が
有効かがコマンドの順で変わるので、文を出力しない。
"""
from pathlib import Path

from waiso_auth.checks import MissingData

KEPT = {"set-logic", "declare-sort", "define-sort", "declare-const", "declare-fun", "define-fun", "define-fun-rec",
        "assert"}


def tokens(text):
    """S 式の字句。; から行の終わりまでは注釈。文字列 "…" と記号 |…| の中は 1 個の字句。"""
    out, i, n = [], 0, len(text)
    while i < n:
        c = text[i]
        if c.isspace():
            i += 1
        elif c == ";":
            i = text.find("\n", i) if "\n" in text[i:] else n
        elif c in "()":
            out.append(c)
            i += 1
        elif c in "\"|":
            end = text.find(c, i + 1)
            if end < 0:
                raise MissingData(f"閉じていない {c} がある。")
            out.append(text[i:end + 1])
            i = end + 1
        else:
            j = i
            while j < n and not text[j].isspace() and text[j] not in "();\"|":
                j += 1
            out.append(text[i:j])
            i = j
    return out


def parse(text):
    """最上位の S 式の列。"""
    stack, top = [], []
    for tok in tokens(text):
        if tok == "(":
            stack.append([])
        elif tok == ")":
            if not stack:
                raise MissingData("閉じ括弧が多い。")
            done = stack.pop()
            (stack[-1] if stack else top).append(done)
        else:
            (stack[-1] if stack else top).append(tok)
    if stack:
        raise MissingData("閉じていない括弧がある。")
    return top


def strip_annotations(term):
    """(! t :属性 値 …) を t にする。入れ子の項にも適用する。"""
    if isinstance(term, list):
        if term and term[0] == "!":
            return strip_annotations(term[1])
        return [strip_annotations(t) for t in term]
    return term


def show(term):
    return f"({' '.join(show(t) for t in term)})" if isinstance(term, list) else term


def statement(text):
    commands = [strip_annotations(c) for c in parse(text) if isinstance(c, list) and c]
    if any(c[0] in ("push", "pop") for c in commands):
        raise MissingData("push か pop がある。")
    kept = [c for c in commands if c[0] in KEPT]
    if not kept or kept[-1][0] != "assert" or not (isinstance(kept[-1][1], list) and kept[-1][1][0] == "not"):
        raise MissingData("最後の assert が (assert (not φ)) の形でない。")
    claim = kept[-1][1][1]
    return " ".join(show(c) for c in kept[:-1]) + " |- " + show(claim)


def stmt(project, name):
    """name は定理の名前 t。アダプター z3 と cvc5 と同じく、ファイル t.smt2 を開く。SARIF の file も t である。"""
    path = Path(project) / (name if name.endswith(".smt2") else f"{name}.smt2")
    if not path.is_file():
        raise MissingData(f"{path} がない。")
    return statement(path.read_text(encoding="utf-8"))
