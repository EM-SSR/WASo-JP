"""PMI p と保存したビュー w の FeaturePython のオブジェクト。

FreeCAD は、.FCStd を開くとき、このモジュールとクラスの名前でプロキシーを作り直す。
そのため、モジュールのパスとクラスの名前は変えない。
"""

from .vocabulary import (
    DIMENSION_KINDS,
    PMI_TYPES,
    PROJECTION_TYPES,
    TOLERANCE_CHARACTERISTICS,
)

# setEditorMode に渡す値。1 にすると、ユーザーはプロパティーの値を変えられない。
READ_ONLY = 1

PMI_PROXY_TYPE = "WaisoPmi"
VIEW_PROXY_TYPE = "WaisoSavedView"


class PmiProxy:
    """PMI p = (τ(p), g(p), v(p), a(p)) を持つオブジェクトのプロキシー。"""

    def __init__(self, document_object, pmi_type):
        document_object.Proxy = self
        self.Type = PMI_PROXY_TYPE
        add_common_properties(document_object, pmi_type)
        TYPE_PROPERTIES[pmi_type](document_object)

    def execute(self, document_object):
        """PMI は形状を持たないので、再計算ですることはない。"""

    def dumps(self):
        return None

    def loads(self, state):
        self.Type = PMI_PROXY_TYPE


class SavedViewProxy:
    """保存したビュー w のプロキシー。カメラと、ビューに出す PMI の集合 P(w) を持つ。"""

    def __init__(self, document_object):
        document_object.Proxy = self
        self.Type = VIEW_PROXY_TYPE
        add_view_properties(document_object)

    def execute(self, document_object):
        """ビューは形状を持たないので、再計算ですることはない。"""

    def dumps(self):
        return None

    def loads(self, state):
        self.Type = VIEW_PROXY_TYPE


def is_pmi(document_object):
    return getattr(getattr(document_object, "Proxy", None), "Type", None) == PMI_PROXY_TYPE


def is_saved_view(document_object):
    return getattr(getattr(document_object, "Proxy", None), "Type", None) == VIEW_PROXY_TYPE


def add_common_properties(document_object, pmi_type):
    """τ(p)、g(p)、a(p) のプロパティーを足す。座標の単位は mm である。"""
    document_object.addProperty("App::PropertyEnumeration", "PmiType", "PMI", "PMI の型 τ(p)")
    document_object.PmiType = list(PMI_TYPES)
    document_object.PmiType = pmi_type
    document_object.setEditorMode("PmiType", READ_ONLY)
    document_object.addProperty("App::PropertyLinkSubList", "References", "PMI", "PMI が指す面と辺 g(p)")
    annotation = (
        ("AnnotationOrigin", "注記を置く平面の原点"),
        ("AnnotationNormal", "注記を置く平面の法線"),
        ("AnnotationXDirection", "注記を置く平面の X の向き"),
        ("TextPosition", "注記の文字の位置"),
    )
    for name, description in annotation:
        document_object.addProperty("App::PropertyVector", name, "Annotation", description)


def add_dimension_properties(document_object):
    """寸法の v(p)。NominalValue の単位は、長さなら mm、角度なら ° である。"""
    document_object.addProperty("App::PropertyEnumeration", "DimensionKind", "Dimension", "寸法の種類")
    document_object.DimensionKind = list(DIMENSION_KINDS)
    document_object.addProperty(
        "App::PropertyLinkSubList", "SecondReferences", "Dimension",
        "位置の寸法の第 2 の形体。空なら大きさの寸法である",
    )
    document_object.addProperty("App::PropertyFloat", "NominalValue", "Dimension", "呼び値")
    document_object.addProperty("App::PropertyFloat", "UpperDeviation", "Dimension", "上の許容差（符号付き）")
    document_object.addProperty("App::PropertyFloat", "LowerDeviation", "Dimension", "下の許容差（符号付き）")
    document_object.addProperty(
        "App::PropertyString", "ToleranceClass", "Dimension",
        "ISO 286-1 の公差クラス（例：H7）。空でなければ許容差より先に使う",
    )


def add_tolerance_properties(document_object):
    """幾何公差の v(p)。公差の値の単位は mm である。"""
    document_object.addProperty("App::PropertyEnumeration", "Characteristic", "GeometricTolerance", "ISO 1101 の幾何特性")
    document_object.Characteristic = list(TOLERANCE_CHARACTERISTICS)
    document_object.addProperty("App::PropertyFloat", "ToleranceValue", "GeometricTolerance", "公差の値")
    document_object.addProperty("App::PropertyBool", "DiameterZone", "GeometricTolerance", "公差域が円筒（記号 ⌀）")
    document_object.addProperty(
        "App::PropertyStringList", "DatumReferences", "GeometricTolerance",
        "データムの参照の並び。先頭が第 1 次データムである",
    )


def add_datum_properties(document_object):
    document_object.addProperty("App::PropertyString", "DatumLetter", "Datum", "データムの文字")


def add_view_properties(document_object):
    """カメラのプロパティー。位置とウィンドウの大きさの単位は mm である。"""
    document_object.addProperty("App::PropertyEnumeration", "Projection", "Camera", "投影の種類")
    document_object.Projection = list(PROJECTION_TYPES)
    document_object.addProperty("App::PropertyVector", "CameraPosition", "Camera", "カメラの位置")
    document_object.addProperty("App::PropertyVector", "ViewDirection", "Camera", "カメラの向き")
    document_object.addProperty("App::PropertyVector", "UpDirection", "Camera", "カメラの上の向き")
    document_object.addProperty("App::PropertyFloat", "WindowWidth", "Camera", "ビューの窓の幅")
    document_object.addProperty("App::PropertyFloat", "WindowHeight", "Camera", "ビューの窓の高さ")
    document_object.addProperty("App::PropertyLinkList", "PmiObjects", "View", "ビューに出す PMI の集合 P(w)")
    document_object.addProperty("App::PropertyLinkList", "Solids", "View", "ビューに出す立体")


TYPE_PROPERTIES = {
    "dimension": add_dimension_properties,
    "geometric_tolerance": add_tolerance_properties,
    "datum": add_datum_properties,
}
