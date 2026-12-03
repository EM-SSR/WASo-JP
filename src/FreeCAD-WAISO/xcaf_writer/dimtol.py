"""PMI p を、XCAF の寸法、幾何公差、データムのオブジェクトにする。

addon.md「AP242 の書き出し」の表の上の 3 行に当たる。
"""

import math
import re

from OCP import XCAFDimTolObjects as xcaf_enums
from OCP.TCollection import TCollection_HAsciiString
from OCP.XCAFDimTolObjects import (
    XCAFDimTolObjects_DatumObject,
    XCAFDimTolObjects_DimensionObject,
    XCAFDimTolObjects_GeomToleranceObject,
)
from OCP.XCAFDoc import XCAFDoc_Datum, XCAFDoc_Dimension, XCAFDoc_DocumentTool, XCAFDoc_GeomTolerance

from .presentation import attach_presentation, presented_type

DimensionType = xcaf_enums.XCAFDimTolObjects_DimensionType
ToleranceType = xcaf_enums.XCAFDimTolObjects_GeomToleranceType
ToleranceValueType = xcaf_enums.XCAFDimTolObjects_GeomToleranceTypeValue

# 第 2 の参照がない寸法は、形体の大きさの寸法（DIMENSIONAL_SIZE）である。
# 面を指す長さは、向かい合う 2 面の間の大きさなので、STEP の名前 thickness にする。
SIZE_TYPES = {
    ("length", "Face"): DimensionType.XCAFDimTolObjects_DimensionType_Size_Thickness,
    ("length", "Edge"): DimensionType.XCAFDimTolObjects_DimensionType_Size_CurveLength,
    ("diameter", "Face"): DimensionType.XCAFDimTolObjects_DimensionType_Size_Diameter,
    ("diameter", "Edge"): DimensionType.XCAFDimTolObjects_DimensionType_Size_Diameter,
    ("radius", "Face"): DimensionType.XCAFDimTolObjects_DimensionType_Size_Radius,
    ("radius", "Edge"): DimensionType.XCAFDimTolObjects_DimensionType_Size_Radius,
    ("angle", "Face"): DimensionType.XCAFDimTolObjects_DimensionType_Size_Angular,
    ("angle", "Edge"): DimensionType.XCAFDimTolObjects_DimensionType_Size_Angular,
}

# 第 2 の参照がある寸法は、2 個の形体の間の位置の寸法（DIMENSIONAL_LOCATION）である。
LOCATION_TYPES = {
    "length": DimensionType.XCAFDimTolObjects_DimensionType_Location_LinearDistance,
    "angle": DimensionType.XCAFDimTolObjects_DimensionType_Location_Angular,
}

TOLERANCE_TYPES = {
    "straightness": ToleranceType.XCAFDimTolObjects_GeomToleranceType_Straightness,
    "flatness": ToleranceType.XCAFDimTolObjects_GeomToleranceType_Flatness,
    "roundness": ToleranceType.XCAFDimTolObjects_GeomToleranceType_CircularityOrRoundness,
    "cylindricity": ToleranceType.XCAFDimTolObjects_GeomToleranceType_Cylindricity,
    "line_profile": ToleranceType.XCAFDimTolObjects_GeomToleranceType_ProfileOfLine,
    "surface_profile": ToleranceType.XCAFDimTolObjects_GeomToleranceType_ProfileOfSurface,
    "parallelism": ToleranceType.XCAFDimTolObjects_GeomToleranceType_Parallelism,
    "perpendicularity": ToleranceType.XCAFDimTolObjects_GeomToleranceType_Perpendicularity,
    "angularity": ToleranceType.XCAFDimTolObjects_GeomToleranceType_Angularity,
    "position": ToleranceType.XCAFDimTolObjects_GeomToleranceType_Position,
    "concentricity": ToleranceType.XCAFDimTolObjects_GeomToleranceType_Concentricity,
    "coaxiality": ToleranceType.XCAFDimTolObjects_GeomToleranceType_Coaxiality,
    "symmetry": ToleranceType.XCAFDimTolObjects_GeomToleranceType_Symmetry,
    "circular_runout": ToleranceType.XCAFDimTolObjects_GeomToleranceType_CircularRunout,
    "total_runout": ToleranceType.XCAFDimTolObjects_GeomToleranceType_TotalRunout,
}

# ISO 286-1 の公差クラス。基礎となる許容差の記号と、公差等級の数字からなる。
TOLERANCE_CLASS_PATTERN = re.compile(r"^([A-Za-z]{1,2})(\d{1,2})$")

# OCCT 7.8.1 で正しい数字を STEP に書ける公差等級の範囲。
# OCCT 7.8.1 の STEPCAFControl_GDTProperty::GetLimitsAndFits は、列挙の整数の値に 1 を足して書く。
# 列挙は IT01 = 0、IT0 = 1、IT1 = 2 の順なので、IT7 を渡すと '9' になる。そのため、
# grade_for_writer は、整数の値が grade - 1 の列挙を渡す。IT1 に当たる整数 0 は IT01 で、OCCT は '01' と書く。
# IT0 に当たる整数 -1 の列挙はない。そのため、IT0 と IT1 は書けない。
MIN_WRITABLE_GRADE = 2
MAX_GRADE = 18


class DimensionToleranceWriter:
    """PMI の辞書の並びを、XCAF の DimTolTool に足す。"""

    def __init__(self, model):
        self.model = model
        self.tool = XCAFDoc_DocumentTool.DimTolTool_s(model.document.Main())
        self.datum_references = {}
        self.labels = {}
        # 表示の名前から、表示する PMI の型の名前を引く辞書。model_fixes.py が使う。
        self.presented_types = {}
        self.counts = {"dimension": 0, "geometric_tolerance": 0, "datum": 0}

    def add_all(self, pmi_list):
        """データムを先に足す。幾何公差は、データムの文字でデータムを引くからである。"""
        ordered = sorted(pmi_list, key=lambda pmi: pmi["type"] != "datum")
        adders = {
            "dimension": self.add_dimension,
            "geometric_tolerance": self.add_geometric_tolerance,
            "datum": self.add_datum,
        }
        for pmi in ordered:
            self.labels[pmi["name"]] = adders[pmi["type"]](pmi)
            self.presented_types[pmi["name"]] = presented_type(pmi)
            self.counts[pmi["type"]] += 1

    def add_dimension(self, pmi):
        values = pmi["dimension"]
        xcaf_object = XCAFDimTolObjects_DimensionObject()
        xcaf_object.SetType(dimension_type(pmi))
        xcaf_object.SetValue(nominal_in_step_unit(values))
        set_dimension_tolerance(xcaf_object, values)
        attach_presentation(xcaf_object, self.model, pmi)
        label = self.tool.AddDimension()
        XCAFDoc_Dimension.Set_s(label).SetObject(xcaf_object)
        second = self.model.label_sequence(pmi.get("second_references", []))
        self.tool.SetDimension(self.model.label_sequence(pmi["references"]), second, label)
        return label

    def add_geometric_tolerance(self, pmi):
        values = pmi["geometric_tolerance"]
        xcaf_object = XCAFDimTolObjects_GeomToleranceObject()
        xcaf_object.SetType(TOLERANCE_TYPES[values["characteristic"]])
        xcaf_object.SetValue(values["value"])
        if values["diameter_zone"]:
            xcaf_object.SetTypeOfValue(ToleranceValueType.XCAFDimTolObjects_GeomToleranceTypeValue_Diameter)
        attach_presentation(xcaf_object, self.model, pmi)
        label = self.tool.AddGeomTolerance()
        XCAFDoc_GeomTolerance.Set_s(label).SetObject(xcaf_object)
        self.tool.SetGeomTolerance(self.model.label_sequence(pmi["references"]), label)
        for position, letter in enumerate(values["datum_references"], start=1):
            self.link_datum(letter, position, label)
        return label

    def add_datum(self, pmi):
        letter = pmi["datum"]["letter"]
        references = self.model.label_sequence(pmi["references"])
        self.datum_references[letter] = (references, pmi)
        return self.new_datum_label(letter, 1, references, pmi)

    def link_datum(self, letter, position, tolerance_label):
        """文字 letter のデータムを、幾何公差のデータム系で position 番目に置く。

        XCAF では、データムの順位はデータムのオブジェクトが持つ。そのため、幾何公差ごとに
        同じ文字のデータムのラベルを作る。STEPCAFControl_Writer は、名前が同じデータムを
        1 個の DATUM の実体に書く。
        """
        if letter not in self.datum_references:
            raise KeyError(f"データム {letter} がない。幾何公差は、モデルにあるデータムの文字を参照する。")
        references, pmi = self.datum_references[letter]
        label = self.new_datum_label(letter, position, references, pmi)
        self.tool.SetDatumToGeomTol(label, tolerance_label)

    def new_datum_label(self, letter, position, references, pmi):
        xcaf_object = XCAFDimTolObjects_DatumObject()
        xcaf_object.SetName(TCollection_HAsciiString(letter))
        xcaf_object.SetPosition(position)
        attach_presentation(xcaf_object, self.model, pmi)
        label = self.tool.AddDatum()
        XCAFDoc_Datum.Set_s(label).SetObject(xcaf_object)
        self.tool.SetDatum(references, label)
        return label


def dimension_type(pmi):
    kind = pmi["dimension"]["kind"]
    if pmi.get("second_references"):
        return LOCATION_TYPES[kind]
    return SIZE_TYPES[(kind, pmi["references"][0]["element"])]


def nominal_in_step_unit(values):
    """FreeCAD の角度の単位は ° で、STEP の文脈の平面角の単位はラジアンである。長さは mm のままにする。"""
    if values["kind"] == "angle":
        return math.radians(values["nominal"])
    return values["nominal"]


def set_dimension_tolerance(xcaf_object, values):
    """公差クラスがあれば公差クラスを、なければ上と下の許容差を書く。

    STEPCAFControl_Writer は、下の許容差を -GetLowerTolValue() で書く。
    そのため、符号付きの下の許容差（例：-0.1）の符号を反転して渡す。
    """
    tolerance_class = values.get("tolerance_class", "")
    if tolerance_class:
        is_hole, variance, grade = parse_tolerance_class(tolerance_class)
        xcaf_object.SetClassOfTolerance(is_hole, variance, grade)
    elif values.get("upper_deviation") or values.get("lower_deviation"):
        xcaf_object.SetUpperTolValue(values["upper_deviation"])
        xcaf_object.SetLowerTolValue(-values["lower_deviation"])


def parse_tolerance_class(text):
    """"H7" を (穴か, 基礎となる許容差, 公差等級) にする。大文字は穴、小文字は軸である。"""
    match = TOLERANCE_CLASS_PATTERN.match(text.strip())
    if not match:
        raise ValueError(f"公差クラス {text} は、ISO 286-1 の記号と数字の形でない。")
    letters, grade = match.groups()
    variance_name = "XCAFDimTolObjects_DimensionFormVariance_" + letters.upper()
    variance = getattr(xcaf_enums.XCAFDimTolObjects_DimensionFormVariance, variance_name)
    return letters[0].isupper(), variance, grade_for_writer(int(grade))


def grade_for_writer(grade):
    """公差等級 IT<grade> を、STEP に grade の数字で書かれる列挙の値にする。"""
    if grade < MIN_WRITABLE_GRADE or grade > MAX_GRADE:
        raise ValueError(
            f"公差等級 IT{grade} は、このアドオンで STEP に書けない（OCCT 7.8.1 の制限）。"
            f"書ける公差等級は、IT{MIN_WRITABLE_GRADE}〜IT{MAX_GRADE} である。"
        )
    return xcaf_enums.XCAFDimTolObjects_DimensionGrade(grade - 1)
