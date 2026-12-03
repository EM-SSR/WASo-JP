"""10 進の文字列 a の有効数字の桁数 sig(a) と、最後の数字の位 pos(a)（checks.md「math-uncertainty」）。

例：「0.0123」は sig = 3、pos = −4。値は decimal.Decimal で計算し、2 進の丸めを入れない。
"""
from decimal import Decimal, InvalidOperation

from waiso_auth.checks import MissingData


def decimal(a):
    try:
        return Decimal(str(a).strip())
    except InvalidOperation:
        raise MissingData(f"10 進の文字列として読めない：{a}") from None


def sig(a):
    digits = decimal(a).as_tuple().digits
    return len(digits) - next((i for i, d in enumerate(digits) if d), len(digits))


def pos(a):
    return decimal(a).as_tuple().exponent


def half_unit(a):
    """½ · 10^pos(a)：a を書いた桁で丸めたときの差の最大値。"""
    return Decimal(5) * Decimal(10) ** (pos(a) - 1)
