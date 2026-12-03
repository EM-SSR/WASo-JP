"""partcheck.data の試験（PCHK-TSTP の UT-1〜UT-7）。"""
import random
import runpy
import sys

import pytest

from partcheck import NOMINAL, data


def test_generate_is_reproducible():
    assert data.generate(50, 7) == data.generate(50, 7)


def test_defect_follows_tolerance():
    good = {"diameter": 20.05, "thickness": 3.0, "warp": 0.1, "mass": 1.2}
    assert data.is_defective(good) == 0
    assert data.is_defective({**good, "diameter": 19.89}) == 1
    assert data.is_defective({**good, "thickness": 3.07}) == 1
    assert data.is_defective({**good, "warp": 0.13}) == 1


def test_mass_follows_volume():
    rng = random.Random(0)
    sizes = [data.true_size(rng, "A") for _ in range(200)]
    mean_mass = sum(s["mass"] for s in sizes) / len(sizes)
    assert abs(mean_mass - NOMINAL["mass"]) < 0.01
    assert all(s["warp"] >= 0 for s in sizes)


def test_csv_round_trip(tmp_path):
    parts = data.generate(20, 3)
    path = tmp_path / "parts.csv"
    data.write_csv(path, parts)
    back = data.read_csv(path)
    assert [p.label for p in back] == [p.label for p in parts]
    assert all(abs(a - b) < 1e-6 for p, q in zip(back, parts) for a, b in zip(p.values, q.values))


def test_standardize_nominal_is_zero():
    assert data.standardize(tuple(NOMINAL[n] for n in ("diameter", "thickness", "warp", "mass"))) == [0.0] * 4


def test_main_writes_both_splits(tmp_path):
    assert data.main([str(tmp_path)]) == 0
    assert len(data.read_csv(tmp_path / "train.csv")) == data.SIZES["train"]
    assert len(data.read_csv(tmp_path / "test.csv")) == data.SIZES["test"]


def test_command_line(tmp_path, monkeypatch):
    monkeypatch.setattr(sys, "argv", ["partcheck.data", str(tmp_path)])
    with pytest.raises(SystemExit) as stop:
        runpy.run_module("partcheck.data", run_name="__main__")
    assert stop.value.code == 0
    assert (tmp_path / "test.csv").is_file()
