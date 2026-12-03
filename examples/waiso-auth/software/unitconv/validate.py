"""コンポーネント VALIDATION：換算の入力を検証する（docs/sdd.qmd の「VALIDATION」）。"""
import math

from unitconv.units import METRES_PER_UNIT


def check_value(value: object) -> float:
    """長さの値を検証し、float で返す。数でない値、有限でない値、負の値を拒む。"""
    if isinstance(value, bool) or not isinstance(value, (int, float)):
        raise TypeError("value must be an int or a float")
    if not math.isfinite(value):
        raise ValueError("value must be finite")
    if value < 0:
        raise ValueError("length must not be negative")
    return float(value)


def check_unit(unit: object) -> str:
    """単位の記号を検証して返す。単位の表にない記号を拒む。"""
    if not isinstance(unit, str) or unit not in METRES_PER_UNIT:
        raise ValueError(f"unknown unit: {unit!r}")
    return unit
