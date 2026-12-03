"""試験データで FP32 と FP16 のモデルを動かし、評価の記録と配列を書く（PCHK-SDD の「評価」）。

python -m partcheck.evaluate 試験データの CSV モデルのディレクトリー 記録のディレクトリー

記録のディレクトリーの下に、配列のディレクトリー arrays/ を作る。計算した量は、標準出力に JSON で書く。
"""
import datetime
import json
import sys
from pathlib import Path

import numpy as np
import onnx

from partcheck import VERSION, data, onnx_model, records, scores
from partcheck.export import NAMES

# 不良と判定する確率の下限
DECISION = 0.5
BINS = 15
TARGETS = {False: "PCHK-MODL-FP32 A", True: "PCHK-MODL-FP16 A"}


def decide(p: np.ndarray) -> list[int]:
    return [int(v >= DECISION) for v in p.ravel()]


def confidences(p: np.ndarray) -> list[float]:
    """判定した側の確率。不良と判定したら p、良と判定したら 1 − p である。"""
    return [float(max(v, 1 - v)) for v in p.ravel()]


def save_arrays(out: Path, arrays: dict[str, np.ndarray]) -> None:
    out.mkdir(exist_ok=True)
    for name, a in arrays.items():
        np.save(out / name, a)


def write_records(out: Path, parts: list[data.Part], p: dict[bool, np.ndarray]) -> None:
    labels, groups = [x.label for x in parts], [x.line for x in parts]
    preds = decide(p[True])
    correct = [int(a == b) for a, b in zip(labels, preds)]
    versions = f"partcheck {VERSION}、onnx {onnx.__version__}、numpy {np.__version__}"
    today = datetime.date.today().isoformat()
    heads = {half: records.common(today, TARGETS[half], versions) for half in (False, True)}
    reference = scores.classification(scores.confusion(labels, decide(p[False])))["accuracy"]
    bodies = {
        ("classification-fp32.json", False): records.classification(labels, decide(p[False])),
        ("classification-fp16.json", True): records.classification(labels, preds),
        ("calibration-fp16.json", True): records.calibration(confidences(p[True]), correct, BINS),
        ("fairness-fp16.json", True): records.fairness(labels, preds, groups),
        ("quantization-fp16.json", True): records.quantization([("arrays/probability-fp32.npy", "arrays/probability-fp16.npy")]),
        ("ratio-fp16.json", True): records.ratio(reference),
        ("neurobench-fp16.json", True): records.neurobench(
            f"../model/{NAMES[True]}", [("W1", "arrays/inputs-layer1.npy"), ("W2", "arrays/inputs-layer2.npy")]),
    }
    for (name, half), body in bodies.items():
        records.write(out / name, heads[half], body)


def summary(parts: list[data.Part], p: dict[bool, np.ndarray]) -> dict[str, dict[str, float]]:
    labels, groups = [x.label for x in parts], [x.line for x in parts]
    preds = decide(p[True])
    out = {f"classification-{k}": scores.classification(scores.confusion(labels, decide(p[half])))
           for k, half in (("fp32", False), ("fp16", True))}
    out["calibration-fp16"] = scores.calibration(confidences(p[True]), [int(a == b) for a, b in zip(labels, preds)])
    out["fairness-fp16"] = scores.fairness(labels, preds, groups)
    out["quantization-fp16"] = scores.quantization([float(v) for v in p[False].ravel()],
                                                   [float(v) for v in p[True].ravel()])
    out["ratio-fp16"] = {"ratio": out["classification-fp16"]["accuracy"] / out["classification-fp32"]["accuracy"]}
    return out


def main(argv: list[str]) -> int:
    parts = data.read_csv(Path(argv[0]))
    x = np.array([list(part.values) for part in parts], dtype=np.float32)
    runs = {half: onnx_model.run(Path(argv[1]) / name, x) for half, name in NAMES.items()}
    p = {half: r["p"] for half, r in runs.items()}
    out = Path(argv[2])
    # NeuroBench の量は、配備する FP16 のモデルの、各 Gemm の入力の活性から計算する
    save_arrays(out / "arrays", {"probability-fp32.npy": p[False], "probability-fp16.npy": p[True], "inputs-layer1.npy": runs[True]["layer1"],
                                 "inputs-layer2.npy": runs[True]["hidden"]})
    write_records(out, parts, p)
    result = summary(parts, p)
    print(json.dumps(result, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
