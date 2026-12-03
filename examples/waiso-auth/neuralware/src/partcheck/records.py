"""評価の記録（JSON）の中身を作り、書く（PCHK-SDD の「評価」）。

記録の形は docs/waiso-auth/neuralware/checks.md「評価の記録」と metrics.md の各検査の節による。全ての記録は、
recorded、target、tool、tool_version の 4 個のキーを持つ。記録に書くパスは、記録のファイルのディレクトリーからの
相対パスである。記録は、作った後に変えない。既にあるファイルには書かない。
"""
import json
from pathlib import Path

TOOL = "partcheck.evaluate（onnx.reference.ReferenceEvaluator でモデルを動かす）"


def common(recorded: str, target: str, versions: str) -> dict[str, str]:
    return {"recorded": recorded, "target": target, "tool": TOOL, "tool_version": versions}


def classification(labels: list[int], preds: list[int]) -> dict[str, object]:
    return {"task": "binary", "positive": 1, "items": [{"label": y, "pred": p} for y, p in zip(labels, preds)]}


def calibration(confidences: list[float], correct: list[int], bins: int) -> dict[str, object]:
    return {"bins": bins, "items": [{"confidence": c, "correct": k} for c, k in zip(confidences, correct)]}


def fairness(labels: list[int], preds: list[int], groups: list[str]) -> dict[str, object]:
    return {"items": [{"group": g, "label": y, "pred": p} for y, p, g in zip(labels, preds, groups)]}


def quantization(pairs: list[tuple[str, str]]) -> dict[str, object]:
    return {"pairs": [{"reference": r, "quantized": q} for r, q in pairs]}


def ratio(reference: float) -> dict[str, object]:
    return {"reference": reference}


def neurobench(model: str, layers: list[tuple[str, str]]) -> dict[str, object]:
    return {"model": model, "layers": [{"weight": w, "inputs": x} for w, x in layers]}


def write(path: Path, head: dict[str, str], body: dict[str, object]) -> None:
    if path.exists():
        raise FileExistsError(f"記録 {path} は既にある。評価をやり直したときは、新しいファイルに書く。")
    path.write_text(json.dumps({**head, **body}, ensure_ascii=False, indent=1), encoding="utf-8")
