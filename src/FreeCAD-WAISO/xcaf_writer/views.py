"""保存したビュー w を、XCAF の XCAFView_Object にする。また、part21_patch.py が STEP に足すビューの値を作る。

OCCT は Open CASCADE Technology、XCAF は OCCT の Extended Common Application Framework である。
STEP は ISO 10303 の製品データの交換の規格である。
OCCT 7.8.1 の STEPCAFControl_Writer は、XCAFView_Object を STEP に書かない。そのため、
STEP のビューは、part21_patch.py が、書いた後のファイルに足す。
"""

from OCP.Bnd import Bnd_Box
from OCP.BRepBndLib import BRepBndLib
from OCP.gp import gp_Dir, gp_Pnt, gp_Vec
from OCP.TCollection import TCollection_HAsciiString
from OCP.TDF import TDF_LabelSequence
from OCP.XCAFDoc import XCAFDoc_DocumentTool, XCAFDoc_View
from OCP.XCAFView import XCAFView_Object, XCAFView_ProjectionType

PROJECTIONS = {
    "parallel": XCAFView_ProjectionType.XCAFView_ProjectionType_Parallel,
    "central": XCAFView_ProjectionType.XCAFView_ProjectionType_Central,
}


def add_views(model, views, pmi_labels):
    """ビューを XCAF の ViewTool に足し、足した数を返す。"""
    tool = XCAFDoc_DocumentTool.ViewTool_s(model.document.Main())
    for view in views:
        label = tool.AddView()
        XCAFDoc_View.Set_s(label).SetObject(view_object(view))
        shapes = sequence_of(model.solid_labels[index] for index in view["solids"])
        annotations = sequence_of(pmi_labels[name] for name in view["pmi"])
        tool.SetView(shapes, annotations, label)
    return len(views)


def view_object(view):
    """カメラの向きと位置を持つ XCAFView_Object を作る。長さの単位は mm である。"""
    xcaf_view = XCAFView_Object()
    xcaf_view.SetName(TCollection_HAsciiString(view["label"]))
    xcaf_view.SetType(PROJECTIONS[view["projection"]])
    xcaf_view.SetProjectionPoint(gp_Pnt(*view["position"]))
    xcaf_view.SetViewDirection(gp_Dir(*view["direction"]))
    xcaf_view.SetUpDirection(gp_Dir(*view["up"]))
    xcaf_view.SetZoomFactor(1.0)
    xcaf_view.SetWindowHorizontalSize(view["window"][0])
    xcaf_view.SetWindowVerticalSize(view["window"][1])
    return xcaf_view


def sequence_of(labels):
    sequence = TDF_LabelSequence()
    for label in labels:
        sequence.Append(label)
    return sequence


def saved_view_specs(model, views, representations):
    """part21_patch.py の patch_step_file に渡す、ビューの辞書の並びを返す。

    representations の i 番目の値は、i 番目の立体を表す STEP の実体（形状の表現）の番号である。
    """
    return [
        dict(
            name=view["label"],
            projection=view["projection"],
            position=view["position"],
            direction=view["direction"],
            up=view["up"],
            window=view["window"],
            pmi=view["pmi"],
            representations=[representations[index] for index in view["solids"]],
            view_plane_distance=view_plane_distance(model, view),
        )
        for view in views
    ]


def view_plane_distance(model, view):
    """見る向きに測った、カメラから立体の中心までの距離（mm）を返す。

    立体の中心は、ビューに出す立体を囲むバウンディングボックスの中心である。

    推奨手順 9.4.2.6 節は、view_plane_distance を、カメラの位置から見る点までの距離にする。
    FreeCAD のビューは見る点を持たないので、立体の中心を見る点にする。
    ビューに立体がないときは、全ての立体を使う。
    """
    box = Bnd_Box()
    for index in view["solids"] or range(len(model.solid_shapes)):
        BRepBndLib.Add_s(model.solid_shapes[index], box)
    x_min, y_min, z_min, x_max, y_max, z_max = box.Get()
    center = gp_Pnt((x_min + x_max) / 2, (y_min + y_max) / 2, (z_min + z_max) / 2)
    distance = gp_Vec(gp_Pnt(*view["position"]), center).Dot(gp_Vec(gp_Dir(*view["direction"])))
    if distance <= 0:
        raise ValueError(f"ビュー {view['label']} では、立体の中心がカメラの後ろにある。カメラの向きを確かめる。")
    return distance
