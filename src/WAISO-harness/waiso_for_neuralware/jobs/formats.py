"""モデルの形式の検査（neuralware/artifact-checks.md「nw-format」）。ONNX、NIR、NNEF のツールを呼ぶ。

waiso_for_neuralware/runner.py が、3 個のライブラリーを入れた uv の環境で走らせる。waiso のパッケージを読み込まない。
引数はモデルのパス、出力は標準出力の JSON {"error": 誤りの文か null, "kind": 例外のクラスの名前}。
"""
import json
import sys
from pathlib import Path


def check(path):
    suffix = path.suffix.lower()
    if suffix == ".onnx":
        import onnx

        # パスの文字列で与えると、2 GiB を超えるモデルも検査できる
        onnx.checker.check_model(str(path), full_check=True)
    elif suffix == ".nir":
        import nir

        nir.read(str(path), type_check=True)
    elif suffix == ".nnef":
        import nnef

        nnef.load_graph(str(path.parent))
    else:
        raise ValueError(f"形式 {suffix} の検査のツールがない。")


def main(path):
    try:
        check(Path(path))
        out = {"error": None, "kind": None}
    except Exception as e:  # noqa: BLE001  ツールの例外のクラスはツールごとに違い、全てを形式の誤りとして返す
        out = {"error": str(e)[:500], "kind": type(e).__name__}
    json.dump(out, sys.stdout)


if __name__ == "__main__":
    main(sys.argv[1])
