"""partcheck.mlp と partcheck.train の試験（PCHK-TSTP の UT-8〜UT-14）。"""
import dataclasses
import json
import math
import runpy
import sys

import pytest

from partcheck import data, mlp, train


def small_model() -> mlp.Mlp:
    return mlp.init(3, 11)


def test_sigmoid_both_signs():
    assert mlp.sigmoid(0.0) == 0.5
    assert abs(mlp.sigmoid(2.0) + mlp.sigmoid(-2.0) - 1.0) < 1e-12
    assert mlp.sigmoid(-800.0) == 0.0


def test_gradient_matches_finite_difference():
    model = small_model()
    model.b1 = [0.1, 0.2, 0.3]
    x, y = [0.3, -0.2, 0.5, 0.1], 1
    theta, grad = mlp.flatten(model), mlp.gradient(model, x, y)
    for k in range(len(theta)):
        step = [0.0] * len(theta)
        step[k] = 1e-6
        up = mlp.unflatten([t + s for t, s in zip(theta, step)], 3)
        down = mlp.unflatten([t - s for t, s in zip(theta, step)], 3)
        numeric = (mlp.loss(up, [x], [y]) - mlp.loss(down, [x], [y])) / 2e-6
        assert math.isclose(grad[k], numeric, abs_tol=1e-5)


def test_flatten_round_trip():
    model = small_model()
    assert mlp.unflatten(mlp.flatten(model), 3) == model


def test_training_reduces_loss():
    xs = [[1.0, 0, 0, 0], [-1.0, 0, 0, 0], [2.0, 0, 0, 0], [-2.0, 0, 0, 0]]
    ys = [1, 0, 1, 0]
    model = small_model()
    trained = mlp.train(model, xs, ys, epochs=50, batch=2, lr=0.05, seed=0)
    assert mlp.loss(trained, xs, ys) < mlp.loss(model, xs, ys)


def test_dict_round_trip():
    model = small_model()
    assert mlp.from_dict(json.loads(json.dumps(mlp.to_dict(model)))) == model


def test_train_main_writes_weights(tmp_path, monkeypatch):
    monkeypatch.setattr(train, "SETTINGS", dataclasses.replace(train.SETTINGS, epochs=2))
    source = tmp_path / "train.csv"
    data.write_csv(source, data.generate(64, 5))
    target = tmp_path / "weights.json"
    assert train.main([str(source), str(target)]) == 0
    doc = json.loads(target.read_text(encoding="utf-8"))
    assert doc["features"] == ["diameter", "thickness", "warp", "mass"]
    assert doc["mean"] == [20.0, 3.0, 0.0, 1.2]
    assert len(mlp.from_dict(doc["model"]).b1) == train.SETTINGS.hidden


def test_train_command_line(tmp_path, monkeypatch):
    source = tmp_path / "train.csv"
    data.write_csv(source, data.generate(32, 6))
    monkeypatch.setattr(sys, "argv", ["partcheck.train", str(source), str(tmp_path / "weights.json")])
    with pytest.raises(SystemExit) as stop:
        runpy.run_module("partcheck.train", run_name="__main__")
    assert stop.value.code == 0
    assert (tmp_path / "weights.json").is_file()
