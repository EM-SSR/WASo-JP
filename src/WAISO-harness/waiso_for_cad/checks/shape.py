"""FreeCAD（OCCT）で 3D モデルの形状を調べる検査：brep、freecad-check、freecad-bop、geom-quality、gvp-mass、gvp-centroid。

FreeCADCmd で jobs/shape_report.py を走らせ、JSON の結果を読む。同じファイル（同じ更新の時刻）の結果は、
一度の審査の中で使い回す。FreeCAD の起動には数秒かかり、6 個の検査が同じ結果を読むからである。
"""
import json
import os
import subprocess
import tempfile
from functools import lru_cache
from pathlib import Path

from waiso_auth import tools
from waiso_auth.checks import MissingData, finding
from waiso_for_cad.checks import step

JOB = Path(__file__).resolve().parent.parent / "jobs" / "shape_report.py"
# OCCT の BOPAlgo_ArgumentAnalyzer の状態と、FreeCAD の Check Geometry のモード（docs/waiso-auth/cad/formalization.md の表）
BOP_MODES = {"BOPAlgo_BadType": "ArgumentTypeMode", "BOPAlgo_SelfIntersect": "SelfInterMode",
             "BOPAlgo_TooSmallEdge": "SmallEdgeMode", "BOPAlgo_NonRecoverableFace": "RebuildFaceMode",
             "BOPAlgo_IncompatibilityOfFace": "TangentMode", "BOPAlgo_IncompatibilityOfVertex": "MergeVertexMode",
             "BOPAlgo_IncompatibilityOfEdge": "MergeEdgeMode", "BOPAlgo_GeomAbs_C0": "ContinuityMode",
             "BOPAlgo_InvalidCurveOnSurface": "CurveOnSurfaceMode"}
# geom-quality の測度：(要素の種類, 測度の名前, 違反の向き)。le は θ 以下、ge は θ 以上を違反とする。
MEASURES = {"G-CU-TI": ("edges", "length", "le"), "G-SU-TI": ("faces", "extent", "le"),
            "G-SU-CR": ("faces", "min_radius", "le"), "G-FA-EG": ("edges", "tolerance", "ge"),
            "G-ED-FG": ("edges", "segments", "ge")}


def freecad_cmd():
    return tools.find("FreeCADCmd", "FREECADCMD", ["FreeCAD*/bin/FreeCADCmd.exe", "FreeCAD*/bin/freecadcmd.exe"])


@lru_cache(maxsize=8)
def _report(path, mtime):
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "report.json"
        env = dict(os.environ, WAISO_JOB_INPUT=str(path), WAISO_JOB_OUTPUT=str(out))
        proc = subprocess.run([freecad_cmd(), str(JOB)], env=env, capture_output=True, text=True,
                              encoding="utf-8", errors="replace", check=False)
        if not out.is_file():
            raise RuntimeError(f"FreeCADCmd が結果を書かなかった：{proc.stdout[-500:]}{proc.stderr[-500:]}")
        return json.loads(out.read_text(encoding="utf-8"))


def report(path):
    return _report(str(Path(path).resolve()), Path(path).stat().st_mtime)


def _error_lines(path, lines, check, kind_of):
    return [finding(check, path, line, line.split(":", 1)[0], kind_of(line)) for line in lines]


def brep(path, params):
    return _error_lines(path, report(path)["brep"], "brep", lambda line: line.split(":")[-1].strip())


def freecad_check(path, params):
    return _error_lines(path, report(path)["brep"], "freecad-check", lambda line: line.split(":")[-1].strip())


def freecad_bop(path, params):
    """BRepCheck が誤りを見付けた形状では、BOP の検査が走らないので、情報不足にする。"""
    bop = report(path)["bop"]
    if bop is None:
        raise MissingData("形状の構造に誤りがあるので、BOP の検査が走らなかった。")
    return _error_lines(path, bop, "freecad-bop", lambda line: BOP_MODES.get(line.split(":")[-1].strip(), "Unknown"))


def geom_quality(path, params):
    """θ は params の thresholds（コード → 値）に持つ。単位は mm、分割は区間の数である。

    G-SU-TI の測度は、Creo の定義のとおり、面のパラメーターの方向ごとの広がりの小さい方である。
    """
    data, out = report(path), []
    for code, theta in params.get("thresholds", {}).items():
        kind, name, side = MEASURES[code]
        for item in data[kind]:
            m = item[name]
            if m is not None and (m <= theta if side == "le" else m >= theta):
                out.append(finding("geom-quality", path, f"{name} = {m:.6g}（θ = {theta}）", f"{kind[:-1]} {item['index']}",
                                   code))
    return out


def _sender(path):
    sent = step.gvp(path)
    if sent["volume"] is None and sent["area"] is None and sent["centroid"] is None:
        raise MissingData("STEP のファイルに検証用のプロパティー（GVP）がない。")
    return sent


def gvp_mass(path, params):
    """δ_v = |v_r − v_s| / |v_s| が limit（既定 0.5 %）を超えれば違反。"""
    sent, got, out = _sender(path), report(path)["gvp"], []
    for key in ("volume", "area"):
        if sent[key] is not None and abs(got[key] - sent[key]) / abs(sent[key]) > params.get("limit", 0.005):
            out.append(finding("gvp-mass", path, f"{key}：送り手 {sent[key]:.6g}、計算し直した値 {got[key]:.6g}", key, key))
    return out


def gvp_centroid(path, params):
    """L ≥ 20 mm では相対で 0.1 %、L < 20 mm では 0.02 mm を超える重心の差を違反にする。"""
    sent, got = _sender(path)["centroid"], report(path)["gvp"]
    if sent is None:
        raise MissingData("STEP のファイルに重心の検証用のプロパティーがない。")
    gap = sum((a - b) ** 2 for a, b in zip(sent, got["centroid"])) ** 0.5
    size = got["diagonal"]
    over = gap / size > params.get("relative", 0.001) if size >= params.get("size", 20.0) else gap > params.get("absolute", 0.02)
    return [finding("gvp-centroid", path, f"重心の差 {gap:.6g} mm（対角線 {size:.6g} mm）", "centroid", "centroid")] if over else []
