"""PMI と保存したビューのオブジェクトを、FreeCAD のドキュメントに足す。

参照は (オブジェクト, "Face3") か (オブジェクト, ["Face3", "Edge5"]) の並びで渡す。
長さの単位は mm、角度の単位は ° である。
"""

import FreeCAD

from .feature import PmiProxy, SavedViewProxy
from .vocabulary import (
    DIMENSION_KINDS,
    PROJECTION_TYPES,
    TOLERANCE_CHARACTERISTICS,
    split_element_name,
)

# 注記の文字を、参照する形体の中心から離す量（mm）。ユーザーが位置を渡さないときに使う。
DEFAULT_TEXT_OFFSET = FreeCAD.Vector(10, 10, 0)

# 寸法の種類のうち、2 個の形体の間の位置の寸法にできるもの。
LOCATION_KINDS = ("length", "angle")


def add_dimension(document, references, kind, nominal, second_references=(), upper_deviation=0.0,
                  lower_deviation=0.0, tolerance_class="", annotation=None, label="Dimension"):
    """寸法を足す。second_references を渡すと位置の寸法に、渡さないと大きさの寸法になる。"""
    require_choice(kind, DIMENSION_KINDS, "寸法の種類")
    if second_references and kind not in LOCATION_KINDS:
        raise ValueError(f"寸法の種類 {kind} は、位置の寸法にできない。")
    document_object = new_pmi(document, "dimension", references, annotation, label)
    document_object.DimensionKind = kind
    document_object.SecondReferences = normalize_references(second_references)
    document_object.NominalValue = float(nominal)
    document_object.UpperDeviation = float(upper_deviation)
    document_object.LowerDeviation = float(lower_deviation)
    document_object.ToleranceClass = tolerance_class
    return document_object


def add_geometric_tolerance(document, references, characteristic, value, datum_references=(),
                            diameter_zone=False, annotation=None, label="GeometricTolerance"):
    """幾何公差を足す。datum_references は、データムの文字の並び（例：["A", "B"]）である。"""
    require_choice(characteristic, TOLERANCE_CHARACTERISTICS, "幾何特性")
    document_object = new_pmi(document, "geometric_tolerance", references, annotation, label)
    document_object.Characteristic = characteristic
    document_object.ToleranceValue = float(value)
    document_object.DiameterZone = bool(diameter_zone)
    document_object.DatumReferences = list(datum_references)
    return document_object


def add_datum(document, references, letter, annotation=None, label=None):
    """データムを足す。"""
    document_object = new_pmi(document, "datum", references, annotation, label or f"Datum{letter}")
    document_object.DatumLetter = letter
    return document_object


def add_saved_view(document, position, direction, up, pmi_objects, solids=None,
                   projection="parallel", window=(100.0, 100.0), label="SavedView"):
    """保存したビューを足す。solids を渡さないと、PMI が指す立体をビューに出す。"""
    require_choice(projection, PROJECTION_TYPES, "投影の種類")
    document_object = document.addObject("App::FeaturePython", "SavedView")
    SavedViewProxy(document_object)
    document_object.Label = label
    document_object.Projection = projection
    document_object.CameraPosition = FreeCAD.Vector(*position)
    document_object.ViewDirection = FreeCAD.Vector(*direction)
    document_object.UpDirection = FreeCAD.Vector(*up)
    document_object.WindowWidth, document_object.WindowHeight = (float(size) for size in window)
    document_object.PmiObjects = list(pmi_objects)
    document_object.Solids = list(solids) if solids is not None else referenced_solids(pmi_objects)
    return document_object


def new_pmi(document, pmi_type, references, annotation, label):
    document_object = document.addObject("App::FeaturePython", "Pmi")
    PmiProxy(document_object, pmi_type)
    document_object.Label = label
    document_object.References = normalize_references(references)
    set_annotation(document_object, annotation or default_annotation(document_object.References))
    return document_object


def normalize_references(references):
    """参照を、PropertyLinkSubList の (オブジェクト, [部分形状の名前]) の並びにする。"""
    normalized = []
    for document_object, subs in references:
        names = [subs] if isinstance(subs, str) else list(subs)
        for name in names:
            split_element_name(name)
        normalized.append((document_object, names))
    return normalized


def require_choice(value, choices, what):
    if value not in choices:
        raise ValueError(f"{what} {value} は使えない。使える値は {', '.join(choices)} である。")


def set_annotation(document_object, annotation):
    """a(p) を設定する。キーは origin、normal、x_direction、text_position である。"""
    document_object.AnnotationOrigin = FreeCAD.Vector(*annotation["origin"])
    document_object.AnnotationNormal = FreeCAD.Vector(*annotation["normal"])
    document_object.AnnotationXDirection = FreeCAD.Vector(*annotation["x_direction"])
    document_object.TextPosition = FreeCAD.Vector(*annotation["text_position"])


def default_annotation(references):
    """注記を置く平面を、XY 平面に平行で、最初の参照の形体の中心を通る平面にする。"""
    document_object, names = references[0]
    center = document_object.Shape.getElement(names[0]).BoundBox.Center
    return {
        "origin": center,
        "normal": (0, 0, 1),
        "x_direction": (1, 0, 0),
        "text_position": center + DEFAULT_TEXT_OFFSET,
    }


def referenced_solids(pmi_objects):
    solids = []
    for pmi in pmi_objects:
        for document_object, _names in pmi.References:
            if document_object not in solids:
                solids.append(document_object)
    return solids
