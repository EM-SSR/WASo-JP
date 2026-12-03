"""mesh_reader の試験。要素 1 個の inp と、ccx で解いた解析の inp と frd を読み、5 点を確かめる。

確かめる 5 点は、次のとおりである。
- ideal：正三角形、正方形、正四面体、立方体、正三角柱の要素（線形と 2 次の 10 種）で、
  Verdict と MAPDL の測度が理想の値になる。
- distorted：ゆがめた要素で、測度が mesh_cases.py で手で計算した値と一致する。
- inverted：裏返した要素で、j_min が負になる。
- vtk：VTK の旧形式のファイルで、節点、要素、結果の欄の数と、立方体の正規化ヤコビアンが正しい。
- ccx：ccx で解いた立体の解析を読む。inp と frd を比べると、節点の数、要素の数、測度が一致する。
  シェルの解析では、frd の数が inp と違うことを記録する。どちらの frd でも、結果の欄は全ての節点に値を持つ。

リポジトリーのルートで、次のコマンドを実行する。全ての点が成り立てば、終了コードは 0 である。

    python src/FreeCAD-WAISO/tests/run_mesh_test.py --freecad-cmd D:/Programs/FreeCAD/bin/FreeCADCmd.exe --ccx D:/Programs/FreeCAD/bin/ccx.exe
"""

import argparse
import json
import subprocess
import sys
import tempfile
from pathlib import Path

from mesh_analysis import shell_inp, solid_inp
from mesh_cases import CUBE, distorted_cases, ideal_cases, inp_text, inverted_cases

ADDON_ROOT = Path(__file__).resolve().parents[1]

# 測度を比べるときの相対の許容差。frd は座標を有効数字 6 桁で書くので、frd と比べるときは緩める。
TOLERANCE = 1e-6
FRD_TOLERANCE = 1e-4

# ccx を待つ時間の上限（秒）。
CCX_TIMEOUT_SECONDS = 600


def main():
    arguments = parse_arguments()
    work = Path(tempfile.mkdtemp(prefix="waiso_mesh_test_"))
    reader = MeshReader(arguments.freecad_cmd, work)
    report = {
        "ideal": check_cases(reader, ideal_cases(), require_all=False),
        "distorted": check_cases(reader, distorted_cases(), require_all=True),
        "inverted": check_inverted(reader, inverted_cases()),
        "vtk": check_vtk(reader),
        "ccx": check_ccx(reader, arguments.ccx),
    }
    report["passed"] = all(section["passed"] for section in report.values())
    print(json.dumps(report, ensure_ascii=False, indent=1))
    sys.exit(0 if report["passed"] else 1)


def parse_arguments():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--freecad-cmd", required=True)
    parser.add_argument("--ccx", required=True)
    return parser.parse_args()


class MeshReader:
    """python -m mesh_reader を、アドオンのルートで動かす。"""

    def __init__(self, freecad_cmd, work):
        self.freecad_cmd = freecad_cmd
        self.work = work

    def read(self, path):
        command = [sys.executable, "-m", "mesh_reader", str(path), "--freecad-cmd", self.freecad_cmd]
        completed = subprocess.run(command, cwd=ADDON_ROOT, capture_output=True, text=True, encoding="utf-8",
                                   check=True)
        return json.loads(completed.stdout.strip().splitlines()[-1])

    def read_element(self, name, kind, nodes):
        path = self.work / f"{name}.inp"
        path.write_text(inp_text(kind, nodes), encoding="utf-8")
        return self.read(path)


def quality_map(result):
    return {(kind, measure): (low, high) for kind, measure, low, high in result["quality"]}


def close(value, expected, tolerance=TOLERANCE):
    return value is not None and abs(value - expected) <= tolerance * max(1.0, abs(expected))


def check_cases(reader, cases, require_all):
    """要素ごとに、期待する測度の最小と最大が期待する値と一致するかを返す。

    require_all が偽なら、その要素の種類が持たない測度は比べない。
    """
    results = {}
    for name, (kind, nodes, expected) in cases.items():
        measured = quality_map(reader.read_element(name, kind, nodes))
        compared = {measure: measured.get((kind, measure)) for measure in expected
                    if require_all or (kind, measure) in measured}
        passed = bool(compared) and all(row is not None and close(row[0], expected[measure])
                                        and close(row[1], expected[measure]) for measure, row in compared.items())
        results[name] = {"passed": passed, "measured": compared, "expected": expected}
    return {"passed": all(result["passed"] for result in results.values()), "cases": results}


def check_inverted(reader, cases):
    results = {}
    for name, (kind, nodes) in cases.items():
        measured = quality_map(reader.read_element(name, kind, nodes))
        j_min = measured.get((kind, "j_min"))
        results[name] = {"passed": j_min is not None and j_min[1] < 0, "j_min": j_min,
                         "mapdl_jacobian_ratio": measured.get((kind, "mapdl_jacobian_ratio"))}
    return {"passed": all(result["passed"] for result in results.values()), "cases": results}


def check_vtk(reader):
    """立方体 1 個の VTK の旧形式のファイル。節点の欄 temperature は、1 個の節点で NaN である。"""
    path = reader.work / "cube.vtk"
    path.write_text(cube_vtk_text(), encoding="utf-8")
    result = reader.read(path)
    expected = {"nodes": 8, "elements": 1, "element_types": {"hexa8": 1}, "fields": {"temperature": 7}}
    passed = all(result[key] == value for key, value in expected.items())
    passed = passed and close(quality_map(result)[("hexa8", "scaled_jacobian")][0], 1.0)
    return {"passed": passed, "expected": expected, "read": {key: result[key] for key in expected}}


def cube_vtk_text():
    lines = ["# vtk DataFile Version 3.0", "cube", "ASCII", "DATASET UNSTRUCTURED_GRID", "POINTS 8 double"]
    lines += [f"{x} {y} {z}" for x, y, z in CUBE]
    lines += ["CELLS 1 9", "8 0 1 2 3 4 5 6 7", "CELL_TYPES 1", "12", "POINT_DATA 8",
              "SCALARS temperature double 1", "LOOKUP_TABLE default", "20 20 20 20 20 20 20 nan"]
    return "\n".join(lines) + "\n"


def check_ccx(reader, ccx):
    solid, inp, frd = solve_and_read(reader, ccx, "solid", solid_inp())
    solid["same_quality"] = same_quality(quality_map(inp), quality_map(frd))
    solid["passed"] = solid["counts_match"] and solid["fields_complete"] and solid["same_quality"]
    shell = solve_and_read(reader, ccx, "shell", shell_inp())[0]
    shell["passed"] = shell["fields_complete"]
    return {"passed": solid["passed"] and shell["passed"], "solid": solid, "shell": shell}


def solve_and_read(reader, ccx, name, text):
    """inp を書いて ccx で解き、inp と frd の数を比べる。比べた結果、inp を読んだ結果、frd を読んだ結果を返す。"""
    (reader.work / f"{name}.inp").write_text(text, encoding="utf-8")
    subprocess.run([ccx, "-i", name], cwd=reader.work, capture_output=True, check=True, timeout=CCX_TIMEOUT_SECONDS)
    inp, frd = reader.read(reader.work / f"{name}.inp"), reader.read(reader.work / f"{name}.frd")
    counts = {source: {key: result[key] for key in ("nodes", "elements", "element_types", "fields")}
              for source, result in (("inp", inp), ("frd", frd))}
    summary = {
        "counts": counts,
        "counts_match": (inp["nodes"], inp["elements"]) == (frd["nodes"], frd["elements"]),
        "fields_complete": bool(frd["fields"]) and all(count == frd["nodes"] for count in frd["fields"].values()),
    }
    return summary, inp, frd


def same_quality(inp_quality, frd_quality):
    return inp_quality.keys() == frd_quality.keys() and all(
        close(frd_quality[key][index], inp_quality[key][index], FRD_TOLERANCE)
        for key in inp_quality for index in (0, 1))


if __name__ == "__main__":
    main()
