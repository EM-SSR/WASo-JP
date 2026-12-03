"""検査に使う外部のツール（kicad-cli、FreeCADCmd、sfa-cl など）の実行ファイルを探す。

探す順は、環境変数、PATH、data/tools.json の roots の下である。roots は端末ごとに書き換える。
"""
import json
import os
import shutil
from pathlib import Path

from waiso import DATA

CONFIG = DATA / "tools.json"


def roots():
    with open(CONFIG, encoding="utf-8") as f:
        return [Path(os.path.expandvars(r)) for r in json.load(f)["roots"]]


def find(exe, env, patterns):
    """exe：PATH で探す名前。env：場所を直接指す環境変数。patterns：roots からの glob の形。"""
    if (given := os.environ.get(env)) and Path(given).is_file():
        return given
    if found := shutil.which(exe):
        return found
    for root in roots():
        for pattern in patterns:
            if hit := sorted(root.glob(pattern)):
                return str(hit[-1])
    places = "、".join(str(r) for r in roots())
    raise FileNotFoundError(f"{exe} が見つからない。環境変数 {env} に場所を書くか、{CONFIG.name} の roots（{places}）の下に入れる。")
