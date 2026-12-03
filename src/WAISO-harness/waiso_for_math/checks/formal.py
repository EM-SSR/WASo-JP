"""形式言語の検査 math-z、math-ebnf、math-mathml（checks.md「math-z」「math-ebnf」「math-mathml」）。

math-z：fuzz は LaTeX のマークアップの Z を読む。13568 の 5.2.2 の、文字で直接書いた Z を fuzz は読まないので、
そのファイルでは 4 個の段の行を、判定の値を情報不足にして返す（5.2.5 の弱く適合するツール）。NFC の判定は、常に行う。
"""
import re
import unicodedata
from pathlib import Path

from waiso_auth.checks import finding
from waiso_for_math import grammar, runner

STAGES = ("mark-up-error", "lexical-error", "syntax-error", "type-error")
FUZZ_LINE = re.compile(r'"[^"]*", line (\d+): (.*)')
# ISO/IEC 14977 の 7.8 の表 4 の文字の列 T_4。ほかの要素は、formalization.md「確認する点」で決めた後に追加する
TABLE4_SEQUENCES = ("(*)",)
MATHML_NS = "http://www.w3.org/1998/Math/MathML"


def row(check, file, message, where, kind, value="", z=None):
    out = dict(finding(check, file, message, where, kind), value=str(value))
    return dict(out, z=z) if z else out


def not_nfc(file, text):
    normal = unicodedata.normalize("NFC", text)
    if normal == text:
        return []
    at = next(i for i, (a, b) in enumerate(zip(text, normal)) if a != b)
    line = text.count("\n", 0, at) + 1
    return [row("math-z", file, "NFC で変わる文字がある", f"{file}:{line}", "not-nfc", text[at])]


def stage_of(message):
    lowered = message.lower()
    if "syntax error" in lowered:
        return "syntax-error"
    if "character" in lowered or "token" in lowered:
        return "lexical-error"
    if "\\begin" in message or "\\end" in message:
        return "mark-up-error"
    return "type-error"


def check_z(file, params):
    text = Path(file).read_text(encoding="utf-8")
    out = not_nfc(file, text)
    output = runner.fuzz(file) if "\\begin{" in text else None
    if output is None:
        reason = "Z の型検査器 fuzz がない" if "\\begin{" in text else "fuzz は、文字で直接書いた Z を読まない"
        return out + [row("math-z", file, reason, str(file), kind, z="情報不足") for kind in STAGES]
    return out + [row("math-z", file, message.strip(), f"{file}:{line}", stage_of(message), message.strip())
                  for line, message in FUZZ_LINE.findall(output)]


def masked(text):
    """終端の文字列と特殊な列を空白に替えた文字列。注釈は残す（「(*)」は注釈の始まりに見える列である）。"""
    return re.sub(r"'[^'\n]*'|\"[^\"\n]*\"|\?[^?\n]*\?", lambda m: " " * len(m.group(0)), text)


def check_ebnf(file, params):
    text = Path(file).read_text(encoding="utf-8")
    plain = masked(text)
    out = [row("math-ebnf", file, f"文字の列 {seq} が、終端の文字列と特殊な列の外にある",
               f"{file}:{plain.count(chr(10), 0, m.start()) + 1}", "invalid-sequence", seq)
           for seq in TABLE4_SEQUENCES for m in re.finditer(re.escape(seq), plain)]
    try:
        g = grammar.parse(text.replace("(*)", "   "))
    except grammar.EbnfError as err:
        return out + [row("math-ebnf", file, str(err), f"{file}:{err.line}", "syntax-error")]
    out += [row("math-ebnf", file, f"除外の因子を、メタ識別子のない因子に置き換えられない：{problem}", f"{file}:{line}",
                "exception", problem) for line, refs in g.exceptions if (problem := grammar.exception_problem(g, refs))]
    return out


def check_mathml(file, params):
    schema = runner.schema()
    result = runner.run("mathml", file, *([schema] if schema else []))
    if not result["well_formed"]:
        return [row("math-mathml", file, f"整形式の XML でない：{result.get('error', '')[:80]}", str(file), "not-well-formed")]
    out = []
    if result["namespace"] != MATHML_NS:
        out.append(row("math-mathml", file, f"根の要素の名前空間が {result['namespace']} である", str(file), "namespace",
                       result["namespace"]))
    if result["schema"] is None:
        out.append(row("math-mathml", file, "MathML 3 の RelaxNG のスキーマがない", str(file), "schema", z="情報不足"))
    elif not result["schema"]["valid"]:
        out.append(row("math-mathml", file, f"スキーマに合わない：{result['schema']['error'][:80]}", str(file), "schema"))
    if result["merror"]:
        out.append(row("math-mathml", file, f"merror の要素が {result['merror']} 個ある", str(file), "merror",
                       result["merror"]))
    return out
