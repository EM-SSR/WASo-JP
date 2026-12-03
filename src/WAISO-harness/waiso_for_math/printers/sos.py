"""SOS の系統：証明書（languages-sos.md の vars、f、g）の主張を、展開した多項式で書いた文。

forall x1 … xn. g_1 >= 0 /\\ … /\\ g_m >= 0 -> f >= 0。多項式は同類項をまとめ、係数を既約分数にし、
単項式を次数逆辞書式順序（grevlex）で配置する。同じ多項式は、項の順や重複を変えても同じ文になる。
"""
import json
from fractions import Fraction
from pathlib import Path

from waiso_auth.checks import MissingData


def _collect(terms):
    out = {}
    for exps, coef in terms:
        key = tuple(int(e) for e in exps)
        out[key] = out.get(key, Fraction(0)) + Fraction(coef)
    return {k: v for k, v in out.items() if v != 0}


def _grevlex(exps):
    """次数の大きい順、同じ次数では最後の変数の指数が小さい順。"""
    return (-sum(exps), tuple(reversed(exps)))


def _monomial(exps, names):
    return "*".join(n if e == 1 else f"{n}^{e}" for n, e in zip(names, exps) if e)


def polynomial(terms, names):
    collected = _collect(terms)
    if not collected:
        return "0"
    parts = []
    for exps in sorted(collected, key=_grevlex):
        coef, mono = collected[exps], _monomial(exps, names)
        parts.append(str(coef) if not mono else mono if coef == 1 else f"{coef}*{mono}")
    return " + ".join(parts)


def statement(certificate):
    names = certificate["vars"]
    hypotheses = [f"{polynomial(g, names)} >= 0" for g in certificate.get("g", [])]
    claim = f"{polynomial(certificate['f'], names)} >= 0"
    body = " /\\ ".join(hypotheses) + " -> " + claim if hypotheses else claim
    return f"forall {' '.join(names)}. {body}"


def stmt(project, name):
    """name は定理の名前 t。アダプター sos と同じく、ファイル t.sos を開く。SARIF の file も t である。"""
    path = Path(project) / (name if name.endswith(".sos") else f"{name}.sos")
    if not path.is_file():
        raise MissingData(f"{path} がない。")
    try:
        return statement(json.loads(path.read_text(encoding="utf-8")))
    except (ValueError, KeyError, TypeError) as e:
        raise MissingData(f"証明書を読み込めない：{e}")
