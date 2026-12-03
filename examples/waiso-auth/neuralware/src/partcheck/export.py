"""重みの JSON から、FP32 と FP16 の ONNX のモデルを書き出す（PCHK-SDD の「ONNX のモデル」）。

python -m partcheck.export 重みの JSON 出力のディレクトリー
"""
import json
import sys
from pathlib import Path

import onnx

from partcheck import mlp, onnx_model

NAMES = {False: "part-check-fp32.onnx", True: "part-check-fp16.onnx"}


def main(argv: list[str]) -> int:
    doc = json.loads(Path(argv[0]).read_text(encoding="utf-8"))
    model = mlp.from_dict(doc["model"])
    for half, name in NAMES.items():
        onnx.save(onnx_model.build(model, doc["mean"], doc["scale"], half), str(Path(argv[1]) / name))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
