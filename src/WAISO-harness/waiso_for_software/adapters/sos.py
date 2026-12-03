"""SOS（二乗和）の証明書のアダプター（docs/waiso-auth/software/languages-sos.md、変更 H4）。

証明書 t.sos は、f = Σ_j g_j z_jᵀ Q_j z_j（g_0 = 1）の恒等式と Q_j ⪰ 0 を示す。チェックは全て Fraction の正確な計算で行う。
チェック器はハーネスと同じ Python の中で動くので、外部のツールはない。
"""
import json
from fractions import Fraction

from waiso_for_software.adapters import Adapter, Step, ToolMissing, register
from waiso_for_software.formats import write_sarif


class Rejected(Exception):
    """証明書が条件を満たさない。args は（ruleId、メッセージ）。"""


def _poly(terms, size):
    """項の列 [[指数のベクトル, "有理数"], …] → {指数のタプル: Fraction}。"""
    out = {}
    for exps, coef in terms:
        if len(exps) != size:
            raise ValueError(f"指数のベクトル {exps} の長さが変数の数 {size} と違う")
        key = tuple(int(e) for e in exps)
        out[key] = out.get(key, Fraction(0)) + Fraction(coef)
    return out


def _mul(p, q):
    out = {}
    for a, x in p.items():
        for b, y in q.items():
            key = tuple(i + j for i, j in zip(a, b))
            out[key] = out.get(key, Fraction(0)) + x * y
    return out


def _quadratic(basis, matrix):
    """z ᵀ Q z を多項式にする。"""
    out = {}
    for i, a in enumerate(basis):
        for j, b in enumerate(basis):
            if matrix[i][j]:
                key = tuple(x + y for x, y in zip(a, b))
                out[key] = out.get(key, Fraction(0)) + matrix[i][j]
    return out


def symmetric(matrix):
    """最初に対称でない成分の位置（1 始まり）。対称なら None。"""
    n = len(matrix)
    for i in range(n):
        if len(matrix[i]) != n:
            return (i + 1, len(matrix[i]))
        for j in range(i + 1, n):
            if matrix[i][j] != matrix[j][i]:
                return (i + 1, j + 1)
    return None


def first_bad_pivot(matrix):
    """対角のピボットの LDLᵀ の分解で、半正定値の条件を満たさない最初のピボットの番号 k（1 始まり）。満たせば None。"""
    a = [row[:] for row in matrix]
    n = len(a)
    for k in range(n):
        d = a[k][k]
        if d < 0:
            return k + 1
        if d == 0:
            if any(a[i][k] != 0 for i in range(k + 1, n)):
                return k + 1
            continue
        for i in range(k + 1, n):
            factor = a[i][k] / d
            for j in range(k + 1, n):
                a[i][j] -= factor * a[k][j]
    return None


def check(certificate):
    """証明書のチェックの手順 1〜3。条件を満たさなければ Rejected。"""
    size = len(certificate["vars"])
    f = _poly(certificate["f"], size)
    multipliers = [{(0,) * size: Fraction(1)}] + [_poly(g, size) for g in certificate.get("g", [])]
    total = {}
    for term in certificate["sigma"]:
        j = int(term["mult"])
        matrix = [[Fraction(v) for v in row] for row in term["Q"]]
        if where := symmetric(matrix):
            raise Rejected("対称でない行列", f"j = {j}、成分 {where}")
        if k := first_bad_pivot(matrix):
            raise Rejected("半正定値でない行列", f"j = {j}、ピボット k = {k}")
        basis = [tuple(int(e) for e in exps) for exps in term["basis"]]
        for key, value in _mul(multipliers[j], _quadratic(basis, matrix)).items():
            total[key] = total.get(key, Fraction(0)) + value
    residual = {key: f.get(key, Fraction(0)) - total.get(key, Fraction(0)) for key in set(f) | set(total)}
    if nonzero := sorted(key for key, value in residual.items() if value != 0):
        raise Rejected("恒等式の不一致", f"0 でない係数 {len(nonzero)} 個、最初の単項式の指数 {list(nonzero[0])}")


def _judge(path):
    if not path.is_file():
        return ("入力がない", str(path))
    try:
        certificate = json.loads(path.read_text(encoding="utf-8"))
        check(certificate)
    except Rejected as rejected:
        return rejected.args
    except (ValueError, KeyError, TypeError, IndexError, ZeroDivisionError) as e:
        return ("証明書を読み込めない", str(e))
    return None


def run_proof(root, out):
    spec = root / "comparator.json"
    if not spec.is_file():
        raise ToolMissing("プロジェクトのルートに comparator.json（theorem_names）がない。")
    names = json.loads(spec.read_text(encoding="utf-8")).get("theorem_names", [])
    native = out / "sos.json"
    native.write_text(json.dumps({name: _judge(root / f"{name}.sos") for name in names}, ensure_ascii=False),
                      encoding="utf-8")
    return native


def conv_proof(native, target):
    found = json.loads(native.read_text(encoding="utf-8"))
    rows = [{"rule": verdict[0], "file": name, "line": 1, "level": "error", "message": verdict[1]}
            for name, verdict in found.items() if verdict]
    return write_sarif(target, "sos", rows)


register(Adapter("sos", frozenset({".sos"}), frozenset(), {
    "test": None, "coverage": None, "lint": None, "type": None, "complexity": None,
    "proof": Step(run_proof, conv_proof)}))
