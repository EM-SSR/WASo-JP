"""数値計算の記録の行ごとに、mpmath で真の値 f_c と u_F(f_c) を返す（checks.md「math-recompute」）。

使い方：標準入力に行の列（expr、inputs、datatype）の JSON を与える。精度は 4 p_F ビットである。
e_F(x) = ⌊log_2 |x|⌋ + 1（|x| ≥ 2^(emin−1)）か emin、u_F(x) = 2^(e_F(x) − p_F)（10967-1 の 5.2.2、5.2.4）。
expr は、数、入力の名前、四則演算と累乗、符号、mpmath の関数の呼出しだけで書いた式である。ほかの構文は拒む。
"""
import ast
import json
import operator
import sys

import mpmath

FORMATS = {"binary32": (24, -125), "binary64": (53, -1021)}
BINARY = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv,
          ast.Pow: operator.pow}
UNARY = {ast.UAdd: operator.pos, ast.USub: operator.neg}


def evaluate(expression, names):
    def walk(node):
        if isinstance(node, ast.Expression):
            return walk(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return mpmath.mpf(str(node.value))
        if isinstance(node, ast.Name) and node.id in names:
            return names[node.id]
        if isinstance(node, ast.BinOp) and type(node.op) in BINARY:
            return BINARY[type(node.op)](walk(node.left), walk(node.right))
        if isinstance(node, ast.UnaryOp) and type(node.op) in UNARY:
            return UNARY[type(node.op)](walk(node.operand))
        if (isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and not node.keywords
                and callable(getattr(mpmath, node.func.id, None)) and not node.func.id.startswith("_")):
            return getattr(mpmath, node.func.id)(*map(walk, node.args))
        raise ValueError(f"式に、評価しない構文がある：{ast.dump(node)[:60]}")

    return walk(ast.parse(expression, mode="eval"))


def ulp(value, p, emin):
    magnitude = abs(value)
    e = int(mpmath.floor(mpmath.log(magnitude, 2))) + 1 if magnitude >= mpmath.mpf(2) ** (emin - 1) else emin
    return mpmath.mpf(2) ** (e - p)


def recompute(row):
    p, emin = FORMATS[row["datatype"]]
    mpmath.mp.prec = 4 * p
    names = {k: mpmath.mpf(str(v)) for k, v in (row.get("inputs") or {}).items()}
    value = mpmath.mpmathify(evaluate(row["expr"], names))
    return {"f": mpmath.nstr(value, 40), "u": mpmath.nstr(ulp(value, p, emin), 40) if value else "0"}


if __name__ == "__main__":
    print(json.dumps([recompute(row) for row in json.load(sys.stdin)]))
