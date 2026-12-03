"""出来高の値 BAC、BCWS、BCWP、ACWP、CPI、SPI、TCPI と、EAC の式の評価（checks.md「EVM」）。

TPL では、完了したタスクの budget を BCWP に、actual.cost を ACWP に数える。EAC の式は、5 個の変数の名前、数の定数、
四則演算、符号の演算だけを持つ。ほかの節点を持つ式は、値の条件を満たさないので MissingData にする。
"""
import ast
import operator

from waiso_auth.checks import MissingData

BINARY = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv}
UNARY = {ast.UAdd: operator.pos, ast.USub: operator.neg}


def evaluate(expression, names):
    def walk(node):
        if isinstance(node, ast.Expression):
            return walk(node.body)
        if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
            return float(node.value)
        if isinstance(node, ast.Name) and node.id in names:
            return float(names[node.id])
        if isinstance(node, ast.BinOp) and type(node.op) in BINARY:
            return BINARY[type(node.op)](walk(node.left), walk(node.right))
        if isinstance(node, ast.UnaryOp) and type(node.op) in UNARY:
            return UNARY[type(node.op)](walk(node.operand))
        raise MissingData(f"EAC の式に、評価できない部分がある：{ast.dump(node)[:60]}")

    try:
        return walk(ast.parse(expression, mode="eval"))
    except (SyntaxError, ZeroDivisionError) as err:
        raise MissingData(f"EAC の式を評価できない：{err}") from None


def values(bac, bcws, bcwp, acwp, eac_expression):
    if not (bcws and acwp):
        raise MissingData("BCWS と ACWP は 0 より大きい。")
    cpi, spi = bcwp / acwp, bcwp / bcws
    eac = evaluate(eac_expression, {"ACWP": acwp, "BAC": bac, "BCWP": bcwp, "CPI": cpi, "SPI": spi})
    if eac == acwp:
        raise MissingData("EAC と ACWP が等しいので、TCPI を計算できない。")
    return {"BAC": bac, "BCWS": bcws, "BCWP": bcwp, "ACWP": acwp, "CPI": cpi, "SPI": spi, "EAC": eac,
            "TCPI": (bac - bcwp) / (eac - acwp)}


def from_plan(plan, ef, tau):
    """TPL の計画から、時刻 τ の (BAC, BCWS, BCWP, ACWP)。"""
    acts = plan.activities.values()
    return (sum(a.budget for a in acts), sum(a.budget for a in acts if ef[a.id] <= tau),
            sum(a.budget for a in acts if a.state == "完了"), sum(float(a.actual.get("cost") or 0) for a in acts))
