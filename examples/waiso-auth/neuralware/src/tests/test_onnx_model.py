"""partcheck.onnx_model、export、evaluate の試験（PCHK-TSTP の IT-1〜IT-4）。

onnx と NumPy がない環境では、この試験を実行しない（PCHK-TSTP「試験の環境」）。
"""
import dataclasses
import json
import runpy
import sys

import pytest

pytest.importorskip("onnx")
numpy = pytest.importorskip("numpy")

from partcheck import data, evaluate, export, mlp, onnx_model, train


@pytest.fixture
def trained(tmp_path, monkeypatch):
    monkeypatch.setattr(train, "SETTINGS", dataclasses.replace(train.SETTINGS, epochs=3))
    data.write_csv(tmp_path / "train.csv", data.generate(200, 1))
    data.write_csv(tmp_path / "test.csv", data.generate(100, 2))
    train.main([str(tmp_path / "train.csv"), str(tmp_path / "weights.json")])
    return tmp_path


def test_fp32_model_matches_python(trained):
    model = mlp.from_dict(json.loads((trained / "weights.json").read_text(encoding="utf-8"))["model"])
    export.main([str(trained / "weights.json"), str(trained)])
    parts = data.read_csv(trained / "test.csv")
    x = numpy.array([list(p.values) for p in parts], dtype=numpy.float32)
    out = onnx_model.run(trained / export.NAMES[False], x)
    p, hidden = out["p"], out["hidden"]
    assert p.shape == (len(parts), 1)
    assert bool(((p >= 0) & (p <= 1)).all())
    expected = numpy.array([mlp.predict(model, data.standardize(tuple(v))) for v in x.astype(numpy.float64)])
    assert numpy.allclose(p.ravel(), expected, atol=1e-5)
    assert hidden.shape == (len(parts), train.SETTINGS.hidden)
    assert out["layer1"].shape == (len(parts), 4)


def test_fp16_model_is_close(trained):
    export.main([str(trained / "weights.json"), str(trained)])
    x = numpy.array([list(p.values) for p in data.read_csv(trained / "test.csv")], dtype=numpy.float32)
    p32 = onnx_model.run(trained / export.NAMES[False], x)["p"]
    fp16 = onnx_model.run(trained / export.NAMES[True], x)
    assert numpy.allclose(p32, fp16["p"], atol=2e-3)
    assert fp16["layer1"].dtype == numpy.float16


def test_evaluate_writes_records(trained, capsys):
    export.main([str(trained / "weights.json"), str(trained)])
    out = trained / "eval"
    out.mkdir()
    assert evaluate.main([str(trained / "test.csv"), str(trained), str(out)]) == 0
    names = {p.name for p in out.glob("*.json")}
    assert "classification-fp16.json" in names and "neurobench-fp16.json" in names
    summary = json.loads(capsys.readouterr().out)
    assert 0 <= summary["classification-fp16"]["accuracy"] <= 1


def test_command_lines(trained, monkeypatch, capsys):
    out = trained / "eval"
    out.mkdir()
    commands = {"partcheck.export": [str(trained / "weights.json"), str(trained)],
                "partcheck.evaluate": [str(trained / "test.csv"), str(trained), str(out)]}
    for module, args in commands.items():
        monkeypatch.setattr(sys, "argv", [module, *args])
        with pytest.raises(SystemExit) as stop:
            runpy.run_module(module, run_name="__main__")
        assert stop.value.code == 0
    assert (out / "ratio-fp16.json").is_file()
