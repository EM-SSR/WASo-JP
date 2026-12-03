"""表示の PMI a(p) を、XCAF の寸法、幾何公差、データムのオブジェクトに付ける。

表示の名前（DRAUGHTING_CALLOUT の名前）は、FreeCAD のオブジェクトの Name にする。Name は
ドキュメントの中で一意なので、model_fixes.py が表示の名前から PMI の型を引ける。

STEPCAFControl_Writer は、表示の形状の辺をテセレーションして、
TESSELLATED_ANNOTATION_OCCURRENCE に書く。注記の平面は ANNOTATION_PLANE に書く。
"""

from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
from OCP.BRepBuilderAPI import BRepBuilderAPI_MakeEdge
from OCP.BRep import BRep_Builder
from OCP.gp import gp_Ax2, gp_Dir, gp_Pnt, gp_Vec
from OCP.TCollection import TCollection_HAsciiString
from OCP.TopoDS import TopoDS_Compound

# 文字の下に引く線の長さ（mm）。文字の形は書かないので、注記の位置を示すために引く。
TEXT_LINE_LENGTH = 10.0

DIMENSION_PRESENTED_TYPES = {
    "length": "linear dimension",
    "diameter": "diameter dimension",
    "radius": "radial dimension",
    "angle": "angular dimension",
}

# 表 18 の名前のうち、vocabulary.py の幾何特性の名前と綴りが違うものだけを並べる。
# ほかの幾何特性は、vocabulary.py の名前をそのまま表 18 の名前に使う。
TOLERANCE_PRESENTED_TYPES = {
    "line_profile": "profile of line",
    "surface_profile": "profile of surface",
    "circular_runout": "circular runout",
    "total_runout": "total runout",
}


def attach_presentation(xcaf_object, model, pmi):
    """PMI の注記の平面と位置と、引出線の形状を、XCAF のオブジェクトに付ける。"""
    annotation = pmi["annotation"]
    text_point = gp_Pnt(*annotation["text_position"])
    x_direction = gp_Dir(*annotation["x_direction"])
    plane = gp_Ax2(gp_Pnt(*annotation["origin"]), gp_Dir(*annotation["normal"]), x_direction)
    target = reference_center(model, pmi["references"][0])
    shape = leader_shape(text_point, target, x_direction)
    xcaf_object.SetPlane(plane)
    xcaf_object.SetPointTextAttach(text_point)
    xcaf_object.SetPresentation(shape, TCollection_HAsciiString(pmi["name"]))


def presented_type(pmi):
    """表示する PMI の型を表す名前を返す。名前は、CAx Implementor Forum が出した PMI の推奨手順（版 4.1）の表 18 から取る。"""
    if pmi["type"] == "datum":
        return "datum"
    if pmi["type"] == "dimension":
        return DIMENSION_PRESENTED_TYPES[pmi["dimension"]["kind"]]
    characteristic = pmi["geometric_tolerance"]["characteristic"]
    return TOLERANCE_PRESENTED_TYPES.get(characteristic, characteristic)


def reference_center(model, reference):
    """参照する面か辺のバウンディングボックスの中心を返す。引出線の先にする。"""
    box = Bnd_Box()
    BRepBndLib.Add_s(model.sub_shape(reference), box)
    x_min, y_min, z_min, x_max, y_max, z_max = box.Get()
    return gp_Pnt((x_min + x_max) / 2, (y_min + y_max) / 2, (z_min + z_max) / 2)


def leader_shape(text_point, target, x_direction):
    """引出線と、文字の下の線からなる辺の複合形状を作る。"""
    end_point = text_point.Translated(gp_Vec(x_direction).Multiplied(TEXT_LINE_LENGTH))
    compound = TopoDS_Compound()
    builder = BRep_Builder()
    builder.MakeCompound(compound)
    builder.Add(compound, BRepBuilderAPI_MakeEdge(text_point, end_point).Edge())
    if text_point.Distance(target) > 0:
        builder.Add(compound, BRepBuilderAPI_MakeEdge(text_point, target).Edge())
    return compound
