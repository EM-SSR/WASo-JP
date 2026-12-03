"""不確かさの評価の行ごとに、SymPy で偏微分を計算し、合成標準不確かさ û_c を返す（JCGM 100 の 5.1.2 の式 (10)）。

使い方：標準入力に行の列（model、inputs（name、x、u））の JSON を与える。行ごとの û_c の 10 進の文字列（40 桁）を返す。
"""
import json
import sys

import sympy


def combined(row):
    names = {i["name"]: sympy.Symbol(i["name"]) for i in row["inputs"]}
    model = sympy.sympify(row["model"], locals=names)
    point = {names[i["name"]]: sympy.Rational(i["x"]) for i in row["inputs"]}
    total = sum((sympy.diff(model, names[i["name"]]).subs(point) * sympy.Rational(i["u"])) ** 2 for i in row["inputs"])
    return str(sympy.sqrt(total).evalf(40))


if __name__ == "__main__":
    print(json.dumps([combined(row) for row in json.load(sys.stdin)]))
