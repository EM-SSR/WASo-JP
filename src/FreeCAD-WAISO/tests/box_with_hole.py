"""FreeCADCmd で動かす試験のモデル。穴のある直方体に PMI とビューを付けて書き出す。

PMI は製品と製造の情報（Product and Manufacturing Information）である。

出力のディレクトリーは、環境変数 WAISO_TEST_OUTPUT で受け取る。FreeCADCmd は、
スクリプトの後の引数を、開くファイルとして扱うからである。
結果は、出力のディレクトリーの freecad_result.json に書く。
"""

import json
import os
from pathlib import Path

import FreeCAD
import Part

import freecad_waiso
import freecad_waiso.api as waiso
from freecad_waiso.pmi.feature import is_pmi, is_saved_view

# 直方体と穴の寸法（mm）。穴は直方体の上面の中心を Z の向きに貫く。
BOX_SIZE = (60.0, 40.0, 20.0)
HOLE_CENTER = (30.0, 20.0)
HOLE_DIAMETER = 10.0

TOP_VIEW = {"position": (30, 20, 100), "direction": (0, 0, -1), "up": (0, 1, 0), "window": (80, 60)}


def build_part(document):
    box = document.addObject("Part::Box", "Box")
    box.Length, box.Width, box.Height = BOX_SIZE
    hole = document.addObject("Part::Cylinder", "Hole")
    hole.Radius = HOLE_DIAMETER / 2
    hole.Height = BOX_SIZE[2]
    hole.Placement.Base = FreeCAD.Vector(HOLE_CENTER[0], HOLE_CENTER[1], 0)
    cut = document.addObject("Part::Cut", "BoxWithHole")
    cut.Base, cut.Tool = box, hole
    cut.Label = "BoxWithHole"
    document.recompute()
    return cut


def face_name(shape, predicate):
    """predicate を満たす面の名前（"FaceN"）を返す。面の番号は形状の作り方で変わるので、形で探す。"""
    for index, face in enumerate(shape.Faces, start=1):
        if predicate(face):
            return f"Face{index}"
    raise LookupError("条件に合う面がない。")


def is_plane_at(axis, value):
    def predicate(face):
        box = face.BoundBox
        low, high = getattr(box, axis + "Min"), getattr(box, axis + "Max")
        return isinstance(face.Surface, Part.Plane) and abs(low - value) < 1e-6 and abs(high - value) < 1e-6
    return predicate


def is_cylinder(face):
    return isinstance(face.Surface, Part.Cylinder)


def add_pmi(document, part):
    """寸法 2 個、幾何公差 2 個、データム 1 個を足す。平面度は、データムを参照しない幾何公差である。"""
    shape = part.Shape
    bottom = face_name(shape, is_plane_at("Z", 0.0))
    top = face_name(shape, is_plane_at("Z", BOX_SIZE[2]))
    left = face_name(shape, is_plane_at("X", 0.0))
    hole = face_name(shape, is_cylinder)
    datum = waiso.add_datum(document, [(part, bottom)], "A")
    diameter = waiso.add_dimension(
        document, [(part, hole)], "diameter", HOLE_DIAMETER, tolerance_class="H7", label="HoleDiameter")
    location = waiso.add_dimension(
        document, [(part, left)], "length", HOLE_CENTER[0], second_references=[(part, hole)],
        upper_deviation=0.1, lower_deviation=-0.1, label="HoleLocation")
    tolerance = waiso.add_geometric_tolerance(
        document, [(part, hole)], "perpendicularity", 0.05, ["A"], diameter_zone=True, label="HolePerpendicularity")
    flatness = waiso.add_geometric_tolerance(document, [(part, top)], "flatness", 0.02, [], label="TopFlatness")
    return [datum, diameter, location, tolerance, flatness]


def freecad_counts(document, part):
    """addon.md の n_SFA の式の右辺：PMI の型ごとの数、|G(M)| = 3|S(M)|、|V(M)|。

    views は、読み戻した XCAF の数と比べる、ビューごとの立体と PMI の数である。
    """
    pmi_types = [document_object.PmiType for document_object in document.Objects if is_pmi(document_object)]
    counts = {pmi_type: pmi_types.count(pmi_type) for pmi_type in ("dimension", "geometric_tolerance", "datum")}
    counts["gvp"] = 3 * len(waiso.result_solids(document))
    views = [document_object for document_object in document.Objects if is_saved_view(document_object)]
    counts["saved_view"] = len(views)
    return {
        "counts": counts,
        "pmi_validation": pmi_validation_values(document, views),
        "views": [{"name": view.Label, "solids": len(view.Solids), "pmi": len(view.PmiObjects)} for view in views],
        "gvp": {
            "volume": part.GvpVolume,
            "area": part.GvpArea,
            "centroid": [part.GvpCentroid.x, part.GvpCentroid.y, part.GvpCentroid.z],
        },
    }


def pmi_validation_values(document, views):
    """PMI の検証用のプロパティーの値を、FreeCAD のドキュメントから数える。試験のモデルの立体は 1 個である。

    counts は、部品の水準の名前から数への辞書である。datum_references は、幾何公差の Name から、
    データムの文字をコンマでつないだ文字列への辞書である。
    """
    pmi_objects = [document_object for document_object in document.Objects if is_pmi(document_object)]
    dimensions = [pmi for pmi in pmi_objects if pmi.PmiType == "dimension"]
    tolerances = [pmi for pmi in pmi_objects if pmi.PmiType == "geometric_tolerance"]
    locations = [pmi for pmi in dimensions if pmi.SecondReferences]
    letters = {pmi.DatumLetter for pmi in pmi_objects if pmi.PmiType == "datum"}
    counts = {
        "number of semantic pmi elements": len(pmi_objects),
        "number of dimensional locations": len(locations),
        "number of dimensional sizes": len(dimensions) - len(locations),
        "number of geometric tolerances": len(tolerances),
        "number of composite tolerances": 0,
        "number of datums": len(letters),
        "number of datum targets": 0,
        "number of annotations": len(pmi_objects),
        "number of views": len(views),
    }
    references = {pmi.Name: ",".join(pmi.DatumReferences) or "none" for pmi in tolerances}
    return {"counts": counts, "datum_references": references}


def main():
    output = Path(os.environ["WAISO_TEST_OUTPUT"])
    output.mkdir(parents=True, exist_ok=True)
    document = FreeCAD.newDocument("BoxWithHole")
    part = build_part(document)
    pmi = add_pmi(document, part)
    waiso.add_saved_view(document, pmi_objects=pmi, label="TopView", **TOP_VIEW)
    document.recompute()
    writer_result = waiso.export_ap242(document, output / "box_with_hole.step", work_directory=output / "work")
    document.saveAs(str(output / "box_with_hole.FCStd"))
    # addon は、FreeCAD が読んだアドオンの場所である。入れた先の Mod から読んだことを、結果の JSON（JavaScript Object Notation）で確かめられるように書く。
    result = dict(freecad_counts(document, part), writer=writer_result, addon=freecad_waiso.__file__)
    (output / "freecad_result.json").write_text(json.dumps(result, ensure_ascii=False, indent=1), encoding="utf-8")


main()
