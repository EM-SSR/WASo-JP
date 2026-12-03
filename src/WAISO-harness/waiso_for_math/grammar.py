"""ISO/IEC 14977 の 8.1 の EBNF の構文を読む再帰下降のパーサーと、除外の依存のグラフ（checks.md「math-ebnf」）。

構文規則 1 個に関数 1 個を当てる。字句は、メタ識別子、終端の文字列、特殊な列、注釈、整数、記号の 6 種類である。
メタ識別子は、文字と数字の間に空白を含めてよい（4.14）。空白は 1 個にまとめる。
"""
import re
from dataclasses import dataclass, field

TOKEN = re.compile(r"""
    (?P<comment>\(\*.*?\*\))
  | (?P<terminal>'[^']*'|"[^"]*")
  | (?P<special>\?[^?]*\?)
  | (?P<meta>[A-Za-z][A-Za-z0-9 \t]*[A-Za-z0-9]|[A-Za-z])
  | (?P<integer>[0-9]+)
  | (?P<symbol>\(/|/\)|\(:|:\)|[=;.|/!,\-*()\[\]{}])
  | (?P<space>\s+)
""", re.DOTALL | re.VERBOSE)
SEPARATORS = ("|", "/", "!")
TERMINATORS = (";", ".")
OPEN = {"[": "]", "(/": "/)", "{": "}", "(:": ":)", "(": ")"}


class EbnfError(Exception):
    def __init__(self, message, line):
        super().__init__(message)
        self.line = line


@dataclass
class Grammar:
    rules: dict = field(default_factory=dict)
    # 除外の因子ごとの (行, 因子が直接参照するメタ識別子の集合)
    exceptions: list = field(default_factory=list)


def tokens(text):
    out, at = [], 0
    while at < len(text):
        m = TOKEN.match(text, at)
        if not m:
            raise EbnfError(f"読めない文字「{text[at]}」がある", text.count("\n", 0, at) + 1)
        kind = m.lastgroup
        if kind not in ("space", "comment"):
            value = re.sub(r"\s+", " ", m.group(0)) if kind == "meta" else m.group(0)
            out.append((kind, value, text.count("\n", 0, at) + 1))
        at = m.end()
    return out


class Parser:
    def __init__(self, text):
        self.toks, self.i, self.grammar = tokens(text), 0, Grammar()

    def peek(self):
        return self.toks[self.i] if self.i < len(self.toks) else ("end", "", self.toks[-1][2] if self.toks else 1)

    def take(self, value=None, kind=None):
        tok = self.peek()
        if (value is not None and tok[1] != value) or (kind is not None and tok[0] != kind):
            raise EbnfError(f"「{value or kind}」がない位置に「{tok[1] or '終わり'}」がある", tok[2])
        self.i += 1
        return tok

    def syntax(self):
        if not self.toks:
            raise EbnfError("構文規則が 1 個もない", 1)
        while self.peek()[0] != "end":
            self.rule()
        return self.grammar

    def rule(self):
        name = self.take(kind="meta")[1]
        self.take("=")
        self.grammar.rules[name] = self.definitions()
        if self.peek()[1] not in TERMINATORS:
            raise EbnfError(f"規則「{name}」が「;」か「.」で終わらない", self.peek()[2])
        self.i += 1

    def definitions(self):
        refs = self.single()
        while self.peek()[1] in SEPARATORS:
            self.i += 1
            refs |= self.single()
        return refs

    def single(self):
        refs = self.term()
        while self.peek()[1] == ",":
            self.i += 1
            refs |= self.term()
        return refs

    def term(self):
        refs = self.factor()
        if self.peek()[1] == "-":
            line = self.take("-")[2]
            self.grammar.exceptions.append((line, self.factor()))
        return refs

    def factor(self):
        if self.peek()[0] == "integer":
            self.i += 1
            self.take("*")
        return self.primary()

    def primary(self):
        kind, value, _ = self.peek()
        if value in OPEN:
            self.i += 1
            refs = self.definitions()
            self.take(OPEN[value])
            return refs
        if kind == "meta":
            self.i += 1
            return {value}
        if kind in ("terminal", "special"):
            self.i += 1
        # 空の列（4.9）は、何も読まない
        return set()


def parse(text):
    """Grammar（rules：メタ識別子 → 参照するメタ識別子の集合）。構文に合わないときは EbnfError。"""
    return Parser(text).syntax()


def exception_problem(grammar, refs):
    """除外 e の R(e) に、定義のないメタ識別子か閉路があれば、その説明。なければ None。"""
    done, path = set(), []

    def visit(name):
        if name not in grammar.rules:
            return f"メタ識別子「{name}」に定義がない"
        if name in path:
            return f"「{name}」を通る閉路がある"
        if name in done:
            return None
        path.append(name)
        problem = next((p for r in sorted(grammar.rules[name]) if (p := visit(r))), None)
        path.pop()
        done.add(name)
        return problem

    return next((p for r in sorted(refs) if (p := visit(r))), None)
