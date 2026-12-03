"""コンポーネント VALIDATION の単体試験。試験ケースは docs/tstp.qmd の UT-1〜UT-6 である。"""
import math

import pytest

from unitconv.validate import check_unit, check_value


def test_ut1_accepts_non_negative_numbers():
    assert check_value(0) == 0.0
    assert check_value(2.5) == 2.5


def test_ut2_rejects_non_numbers():
    for bad in ("1", None, True):
        with pytest.raises(TypeError):
            check_value(bad)


def test_ut3_rejects_non_finite_values():
    for bad in (math.inf, math.nan):
        with pytest.raises(ValueError):
            check_value(bad)


def test_ut4_rejects_negative_values():
    with pytest.raises(ValueError):
        check_value(-0.001)


def test_ut5_accepts_known_units():
    for unit in ("mm", "cm", "m", "km", "in", "ft"):
        assert check_unit(unit) == unit


def test_ut6_rejects_unknown_units():
    for bad in ("yd", "M", "", 1):
        with pytest.raises(ValueError):
            check_unit(bad)
