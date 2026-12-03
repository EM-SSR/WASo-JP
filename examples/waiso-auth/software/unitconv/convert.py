"""コンポーネント CONVERSION：長さの値を、ある単位から別の単位に換算する（docs/sdd.qmd の「CONVERSION」）。"""
from unitconv.units import METRES_PER_UNIT
from unitconv.validate import check_unit, check_value


def convert(value: object, source: object, target: object) -> float:
    """value を単位 source から単位 target に換算した値を返す。入力は VALIDATION で検証する。"""
    metres = check_value(value) * METRES_PER_UNIT[check_unit(source)]
    return metres / METRES_PER_UNIT[check_unit(target)]
