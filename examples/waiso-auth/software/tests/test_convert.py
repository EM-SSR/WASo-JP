"""コンポーネント CONVERSION の単体試験と、パッケージの妥当性確認の試験。

試験ケースは、docs/tstp.qmd の UT-7〜UT-9 と、docs/svs.qmd の VT-1〜VT-4 である。
"""
import pytest

import unitconv
from unitconv.convert import convert


def test_ut7_converts_between_metric_units():
    assert convert(1500, "mm", "m") == pytest.approx(1.5, rel=1e-12)
    assert convert(2, "km", "cm") == pytest.approx(200000.0, rel=1e-12)


def test_ut8_converts_imperial_units_exactly():
    assert convert(1, "in", "mm") == pytest.approx(25.4, rel=1e-12)
    assert convert(1, "ft", "in") == pytest.approx(12.0, rel=1e-12)


def test_ut9_rejects_invalid_input_before_converting():
    with pytest.raises(ValueError):
        convert(-1, "m", "mm")
    with pytest.raises(ValueError):
        convert(1, "m", "yd")


def test_vt1_package_exports_convert():
    assert unitconv.__all__ == ["convert"]
    assert unitconv.convert is convert


def test_vt2_round_trip_keeps_value():
    for unit in ("mm", "cm", "m", "km", "in", "ft"):
        assert convert(convert(123.456, "m", unit), unit, "m") == pytest.approx(123.456, rel=1e-12)


def test_vt3_zero_stays_zero():
    assert convert(0, "km", "in") == 0.0


def test_vt4_package_rejects_invalid_input():
    with pytest.raises(TypeError):
        unitconv.convert("1", "m", "mm")
    for value, source in ((-1, "m"), (float("inf"), "m"), (1, "yd")):
        with pytest.raises(ValueError):
            unitconv.convert(value, source, "mm")
