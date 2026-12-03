"""立体の GVP G(M) を計算し、立体のプロパティーに持つ。

GVP は、立体の体積、表面積、重心である。値の定義は、CAx-IF（CAx Implementor Forum）の
推奨手順「Geometric and Assembly Validation Properties」による。CAx-IF は、STEP の実装を
相互に試験する団体である。単位は mm^3、mm^2、mm である。
"""

import FreeCAD

from .feature import READ_ONLY

GVP_GROUP = "GVP"
GVP_PROPERTIES = (
    ("App::PropertyFloat", "GvpVolume", "体積（mm^3）"),
    ("App::PropertyFloat", "GvpArea", "表面積（mm^2）"),
    ("App::PropertyVector", "GvpCentroid", "重心（mm）"),
)


def update_gvp(document_object):
    """document_object の Shape から GVP を計算し、プロパティーに書いて、値の辞書を返す。"""
    values = compute_gvp(document_object.Shape)
    ensure_gvp_properties(document_object)
    document_object.GvpVolume = values["volume"]
    document_object.GvpArea = values["area"]
    document_object.GvpCentroid = FreeCAD.Vector(*values["centroid"])
    return values


def compute_gvp(shape):
    """体積、表面積、重心を返す。

    Shape が複数の立体を持つとき、重心は各立体の重心を体積で重み付けした平均である。
    Part の複合形状は CenterOfMass を持たないからである。
    """
    solids = shape.Solids
    if not solids:
        raise ValueError("Shape に立体がない。GVP は立体ごとの値である。")
    volume = sum(solid.Volume for solid in solids)
    weighted = FreeCAD.Vector()
    for solid in solids:
        weighted += solid.CenterOfMass * solid.Volume
    centroid = weighted * (1.0 / volume)
    return {"volume": volume, "area": shape.Area, "centroid": (centroid.x, centroid.y, centroid.z)}


def ensure_gvp_properties(document_object):
    for property_type, name, description in GVP_PROPERTIES:
        if name not in document_object.PropertiesList:
            document_object.addProperty(property_type, name, GVP_GROUP, description)
            document_object.setEditorMode(name, READ_ONLY)
