"""FreeCADCmd の中で走らせ、STEP の形状の検査と測度を JSON に書く。FreeCAD に付く Python（3.11）で動く。

入力のパスは環境変数 WAISO_JOB_INPUT に、出力の JSON のパスは WAISO_JOB_OUTPUT にある。
waiso のパッケージを読み込まない。FreeCAD の Python には、それらの依存が入っていないからである。
"""
import json
import os

import Part

# 面ごとの曲率を求める UV の格子の、一辺の点の数
SAMPLES = 5


def check_lines(shape, run_bop):
    try:
        shape.check(run_bop)
        return []
    except ValueError as e:
        return [line.strip() for line in str(e).splitlines()[1:] if line.strip()]


def segments(edge):
    curve = edge.Curve
    return len(curve.getKnots()) - 1 if isinstance(curve, Part.BSplineCurve) else 1


def curvature(face, u, v):
    """点 (u, v) の主曲率の絶対値の大きい方。曲率が定まらない点（特異点）では None を返す。"""
    try:
        return max(abs(c) for c in face.curvatureAt(u, v))
    except RuntimeError:  # Part.OCCError は RuntimeError の派生のクラスである
        return None


def min_radius(face):
    u0, u1, v0, v1 = face.ParameterRange
    radii = []
    for i in range(SAMPLES):
        for j in range(SAMPLES):
            u = u0 + (u1 - u0) * i / (SAMPLES - 1)
            v = v0 + (v1 - v0) * j / (SAMPLES - 1)
            if k := curvature(face, u, v):
                radii.append(1.0 / k)
    return min(radii) if radii else None


def extent(face):
    """面の、パラメーターの方向ごとの広がりの小さい方（mm）。

    Creo の G-SU-TI は、一つのパラメーターの方向の広がりが θ より小さい面を報告する。
    広がりは、中央のパラメーターの線（iso 曲線）の長さで測る。
    """
    u0, u1, v0, v1 = face.ParameterRange
    try:
        surface = face.Surface
        return min(surface.vIso((v0 + v1) / 2).length(u0, u1), surface.uIso((u0 + u1) / 2).length(v0, v1))
    except RuntimeError:
        return None


def centroid(shape):
    """複合形状は CenterOfMass を持たないので、ソリッドの重心を体積で重み付けして平均する。"""
    solids = shape.Solids
    total = sum(s.Volume for s in solids)
    if not solids or total == 0:
        return None
    return [sum(s.CenterOfMass[i] * s.Volume for s in solids) / total for i in range(3)]


def report(path):
    shape = Part.read(path)
    brep = check_lines(shape, False)
    return {
        "brep": brep,
        "bop": None if brep else check_lines(shape, True),
        # 退化した辺（コーンの頂点などの、長さ 0 の辺）は曲線を持たないので、辺の測度から外す
        "edges": [{"index": i + 1, "length": e.Length, "tolerance": e.Tolerance, "segments": segments(e)}
                  for i, e in enumerate(shape.Edges) if not e.Degenerated],
        "faces": [{"index": i + 1, "area": f.Area, "extent": extent(f), "min_radius": min_radius(f)}
                  for i, f in enumerate(shape.Faces)],
        "gvp": {"volume": shape.Volume, "area": shape.Area, "centroid": centroid(shape),
                "diagonal": shape.BoundBox.DiagonalLength},
    }


# 測り終えてから書く。途中で例外が出たとき、空の結果のファイルを残さないためである。
result = json.dumps(report(os.environ["WAISO_JOB_INPUT"]))
with open(os.environ["WAISO_JOB_OUTPUT"], "w", encoding="utf-8") as out:
    out.write(result)
