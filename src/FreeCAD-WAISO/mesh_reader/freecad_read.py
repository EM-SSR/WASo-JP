"""FreeCADCmd で動かす。FreeCAD の feminout で CalculiX の inp か frd を読み、交換のファイルに書く。

入力のパスは環境変数 WAISO_MESH_INPUT で、交換のファイルのパスは WAISO_MESH_EXCHANGE で受け取る。
FreeCADCmd は、スクリプトの後の引数を、開くファイルとして扱うからである。
交換のファイルの要素の節点は、feminout が返す FreeCAD の順に並ぶ。
"""

import json
import os
import traceback
from pathlib import Path

from feminout import importCcxFrdResults, importInpMesh

# importInpMesh.read_inp（FreeCAD 1.1.4）が読む ccx の要素の型である。read_inp は、ほかの型の
# 要素を読まずに飛ばす。型の後に別のキーワードが続くと、飛ばしたことは出力に出ない。
# そのため、このスクリプトが型を確かめ、ほかの型があれば誤りにする。
READ_INP_TYPES = frozenset((
    "S3", "CPS3", "CPE3", "CAX3", "S6", "CPS6", "CPE6", "CAX6",
    "S4", "S4R", "CPS4", "CPS4R", "CPE4", "CPE4R", "CAX4", "CAX4R",
    "S8", "S8R", "CPS8", "CPS8R", "CPE8", "CPE8R", "CAX8", "CAX8R",
    "C3D4", "C3D10", "C3D8", "C3D8R", "C3D8I", "C3D20", "C3D20R", "C3D20RI", "C3D6", "C3D15",
    "B31", "B31R", "T3D2", "B32", "B32R", "T3D3",
))

ELEMENT_KEYS = {
    "Seg2Elem": "seg2", "Seg3Elem": "seg3", "Tria3Elem": "tria3", "Tria6Elem": "tria6",
    "Quad4Elem": "quad4", "Quad8Elem": "quad8", "Tetra4Elem": "tetra4", "Tetra10Elem": "tetra10",
    "Hexa8Elem": "hexa8", "Hexa20Elem": "hexa20", "Penta6Elem": "penta6", "Penta15Elem": "penta15",
}

# read_frd_result は、結果の組の時刻と番号を、このキーで入れる。field_counts は、このキーを数えない。
RESULT_SET_LABELS = ("number", "time")


def main():
    source = Path(os.environ["WAISO_MESH_INPUT"])
    exchange = Path(os.environ["WAISO_MESH_EXCHANGE"])
    try:
        data = read_mesh(source)
    except Exception:
        data = {"error": traceback.format_exc()}
    exchange.write_text(json.dumps(data), encoding="utf-8")


def read_mesh(source):
    suffix = source.suffix.lower()
    if suffix == ".inp":
        check_inp_types(source)
        return exchange_data(importInpMesh.read_inp(str(source)), [])
    if suffix == ".frd":
        frd = importCcxFrdResults.read_frd_result(str(source))
        return exchange_data(frd, frd["Results"])
    raise ValueError(f"形式 {suffix} は、feminout で読まない。")


def exchange_data(mesh, result_sets):
    return {
        "nodes": {str(node): [float(value) for value in coordinates] for node, coordinates in mesh["Nodes"].items()},
        "elements": {
            kind: {str(element): list(nodes) for element, nodes in mesh[key].items()}
            for key, kind in ELEMENT_KEYS.items() if mesh.get(key)
        },
        "fields": field_counts(result_sets),
    }


def field_counts(result_sets):
    """結果の欄の名前を「欄[組の番号]」にし、値を持つ節点の数を返す。組の番号は 1 から数える。"""
    counts = {}
    for index, result_set in enumerate(result_sets, start=1):
        for name, values in result_set.items():
            if name not in RESULT_SET_LABELS:
                counts[f"{name}[{index}]"] = len(values)
    return counts


def check_inp_types(source):
    unread = sorted(set(inp_element_types(source)) - READ_INP_TYPES)
    if unread:
        raise ValueError(f"feminout の read_inp は、要素の型 {', '.join(unread)} を読まない。")


def inp_element_types(path):
    """*ELEMENT の行の TYPE の値を返す。*INCLUDE のファイルも、read_inp と同じ順でパスを探して読む。"""
    for line in Path(path).read_text(encoding="utf-8", errors="replace").splitlines():
        keyword = line.strip().upper()
        if keyword.startswith("*INCLUDE"):
            yield from inp_element_types(include_path(path, line))
        elif keyword.startswith("*ELEMENT"):
            yield from (part.split("=")[1].strip() for part in keyword[8:].split(",") if part.strip().startswith("TYPE"))


def include_path(path, line):
    name = Path(os.path.normpath(line[line.index("=") + 1:].strip().strip('"')))
    return name if name.is_file() else Path(path).parent / name


main()
