"""評価の記録（JSON）の読み取り（neuralware/checks.md「評価の記録」）。

全ての記録は、recorded、target、tool、tool_version の 4 個のキーを持つ。記録に書くパスは、記録のファイルのディレクトリーから
の相対パスである。読めない記録と、キーのない記録は、MissingData（判定の値は情報不足）にする。
"""
import json
import os
from pathlib import Path

from waiso_auth.checks import MissingData

COMMON = ("recorded", "target", "tool", "tool_version")


def load(path, *keys):
    path = Path(path)
    try:
        doc = json.loads(path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as e:
        raise MissingData(f"記録 {path.name} を読めない：{e}")
    if missing := [k for k in (*COMMON, *keys) if k not in doc]:
        raise MissingData(f"記録 {path.name} にキー {'、'.join(missing)} がない。")
    return doc


def first(params, *keys):
    """Q^∅ の検査が受け取る records の最初の記録。"""
    return load(params["records"][0], *keys)


def where(file, params):
    """所見の location に書く記録のパス。審査した成果物のディレクトリーからの相対パスにし、手元の絶対パスを書かない。"""
    return Path(os.path.relpath(params["records"][0], Path(file).parent)).as_posix()


def is_record(path):
    """評価の記録の JSON か。共通の 4 個のキーを持つ JSON のオブジェクトを、評価の記録とする。"""
    try:
        doc = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError, UnicodeDecodeError):
        return False
    return isinstance(doc, dict) and all(k in doc for k in COMMON)


def ratio(numerator, denominator, name):
    if denominator == 0:
        raise MissingData(f"{name} が 0 なので、量を計算できない。")
    return numerator / denominator
