"""記号と対数の検査 math-symbols、math-log（checks.md「math-symbols」「math-log」）。

記号 s は、LaTeXML が出した MathML の mi の文字列か、msub の底と添え字の対「底_添え字」である。
D(δ) は、δ と symbol_tables の記号表の欄 symbols（記号 → 意味）の記号の集合である。
"""
import re
import xml.etree.ElementTree as ET
from pathlib import Path

from waiso_auth import thresholds
from waiso_auth.checks import finding
from waiso_for_math import formulas, runner

MATHML = "{http://www.w3.org/1998/Math/MathML}"
# Directives Part 2 の附属書の表が挙げる関数の名前の既定の値
FUNCTIONS = {"lg", "ln", "lb", "log", "sin", "cos", "tan", "exp", "sinh", "cosh", "tanh", "arcsin", "arccos", "arctan",
             "min", "max", "sup", "inf", "lim", "det", "dim", "deg", "arg", "sgn", "mod", "gcd"}
LOG = re.compile(r"\\log(?![a-zA-Z])\s*(_\s*(\{[^}]*\}|\S))?")
NAMES = {"10": "lg", "e": "ln", "2": "lb"}


def text(node):
    return "".join(node.itertext()).strip()


def found_symbols(mathml):
    root = ET.fromstring(mathml)
    out = {f"{text(sub[0])}_{text(sub[1])}" for sub in root.iter(f"{MATHML}msub") if len(sub) == 2}
    inside = {id(n) for sub in root.iter(f"{MATHML}msub") for n in sub.iter()}
    return out | {text(mi) for mi in root.iter(f"{MATHML}mi") if id(mi) not in inside and text(mi)}


def meanings(file):
    """記号 → 意味の文字列の集合。δ と、symbol_tables が挙げる記号表の欄 symbols を合わせる。"""
    head = thresholds.header(Path(file))
    out = {}
    for path in [Path(file)] + [Path(file).parent / p for p in head.get("symbol_tables") or []]:
        for symbol, meaning in (thresholds.header(path).get("symbols") or {}).items():
            out.setdefault(str(symbol), set()).add(re.sub(r"\s+", " ", str(meaning)).strip())
    return out


def check_symbols(file, params):
    # 規則のパラメーターの functions は、既定の関数の名前 FUNCTIONS に追加する（min、max などを未定義の記号にしない）
    functions = set(FUNCTIONS) | set(params.get("functions") or [])
    defined = meanings(file)
    out = []
    for line, latex in formulas.formulas(file):
        for s in sorted(found_symbols(runner.mathml(latex)) - functions):
            if s not in defined and s.split("_")[0] not in defined:
                out.append(dict(finding("math-symbols", file, f"記号 {s} の定義がない", f"{file}:{line}",
                                        "undefined-symbol"), value=s))
    out += [dict(finding("math-symbols", file, f"記号 {s} に意味が {len(m)} 個ある：{'、'.join(sorted(m))}", s,
                         "duplicate-symbol"), value=f"{s}：{'、'.join(sorted(m))}")
            for s, m in sorted(defined.items()) if len(m) > 1]
    return out


def check_log(file, params):
    out = []
    for line, latex in formulas.formulas(file):
        for m in LOG.finditer(latex):
            base = (m.group(2) or "").strip("{} ")
            if not m.group(1):
                out.append(dict(finding("math-log", file, "\\log に底の添え字がない", f"{file}:{line}", "log-base"),
                                value="\\log"))
            elif base in NAMES:
                out.append(dict(finding("math-log", file, f"\\log_{{{base}}} は {NAMES[base]} と書く", f"{file}:{line}",
                                        "log-name"), value=f"{m.group(0).strip()}、{NAMES[base]}"))
    return out
