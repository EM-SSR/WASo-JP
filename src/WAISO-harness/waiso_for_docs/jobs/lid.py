"""行の列の言語を、fastText の lid.176 で判定する。uv の環境で走らせる（waiso_for_docs/runner.py）。

使い方：python lid.py モデルのファイル。標準入力に行の JSON の列を与えると、行ごとの言語コードの列を返す。
"""
import json
import sys

import fasttext


def main(model_path):
    model = fasttext.load_model(model_path)
    # predict は改行を含む文字列を受け付けないので、改行を空白に替える
    lines = [line.replace("\n", " ") for line in json.load(sys.stdin)]
    labels, _ = model.predict(lines, k=1)
    print(json.dumps([label[0].removeprefix("__label__") for label in labels]))


if __name__ == "__main__":
    main(sys.argv[1])
