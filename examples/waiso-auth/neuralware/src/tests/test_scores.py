"""partcheck.scores と partcheck.records の試験（PCHK-TSTP の UT-15〜UT-21）。"""
import json
import math

import pytest

from partcheck import records, scores


def test_classification_from_counts():
    c = scores.confusion([1, 1, 0, 0, 1], [1, 0, 0, 1, 1])
    assert c == scores.Confusion(tp=2, tn=1, fp=1, fn=1)
    s = scores.classification(c)
    assert s["accuracy"] == 3 / 5
    assert s["f1"] == 4 / 6
    assert s["recall"] == 2 / 3
    assert s["specificity"] == 1 / 2
    assert s["fpr"] == 1 / 2


def test_calibration_two_bins():
    # 0.95 の 2 件は 1 件が正しく、0.55 の 2 件は 2 件が正しい
    out = scores.calibration([0.95, 0.95, 0.55, 0.55], [1, 0, 1, 1], bins=10)
    assert math.isclose(out["ece"], 0.5 * 0.45 + 0.5 * 0.45)
    assert math.isclose(out["mce"], 0.45)
    assert scores.bin_index(0.0, 15) == 0
    assert scores.bin_index(1.0, 15) == 14


def test_fairness_two_groups():
    labels = [1, 0, 1, 0]
    preds = [1, 0, 1, 1]
    out = scores.fairness(labels, preds, ["A", "A", "B", "B"])
    assert out["dpd"] == 0.5
    assert out["dpr"] == 0.5
    assert out["eod"] == 1.0


def test_quantization_errors():
    assert scores.quantization([1.0, 2.0], [1.0, 2.0])["sqnr"] == math.inf
    out = scores.quantization([3.0, 4.0], [3.0, 4.05])
    assert math.isclose(out["l2"], 0.01)
    assert math.isclose(out["sqnr"], 40.0)


def test_record_has_common_keys(tmp_path):
    head = records.common("2026-11-25", "PCHK-MODL-FP16 A", "partcheck 1.0.0")
    path = tmp_path / "r.json"
    records.write(path, head, records.classification([1, 0], [1, 1]))
    doc = json.loads(path.read_text(encoding="utf-8"))
    assert {"recorded", "target", "tool", "tool_version", "task", "positive", "items"} <= set(doc)


def test_record_is_not_overwritten(tmp_path):
    path = tmp_path / "r.json"
    head = records.common("2026-11-25", "T", "v")
    records.write(path, head, records.ratio(0.9))
    with pytest.raises(FileExistsError):
        records.write(path, head, records.ratio(0.8))


def test_record_bodies():
    assert records.calibration([0.9], [1], 15) == {"bins": 15, "items": [{"confidence": 0.9, "correct": 1}]}
    assert records.fairness([1], [0], ["A"]) == {"items": [{"group": "A", "label": 1, "pred": 0}]}
    assert records.quantization([("a.npy", "b.npy")]) == {"pairs": [{"reference": "a.npy", "quantized": "b.npy"}]}
    assert records.neurobench("m.onnx", [("W1", "x.npy")]) == {
        "model": "m.onnx", "layers": [{"weight": "W1", "inputs": "x.npy"}]}
