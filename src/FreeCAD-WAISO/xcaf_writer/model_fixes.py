"""OCCT 7.8.1 の STEPCAFControl_Writer は、STEP のモデルに誤りを作る。このモジュールは、その誤りを、ファイルを書く前の段で直す。

直すのは、変換した後で、ファイルに書く前のメモリーの中のモデル（StepData_StepModel）である。
SFA（NIST の STEP File Analyzer and Viewer）5.54 は、構文の検査で、次の 2 種類の誤りを示す。
ここでは、実体の属性の値だけを変える。

- 寸法の許容差の MEASURE_WITH_UNIT：値の型の名前が空になる。writer.cxx は、
  "POSITIVE_LENGTH_MEASURE" の 9 字目から後の "_LENGTH_MEASURE" を、型の名前にしようとする。
  "_LENGTH_MEASURE" は選択の型にないので、型の名前は設定されない。
- 表示の PMI：TESSELLATED_ANNOTATION_OCCURRENCE と TESSELLATED_GEOMETRIC_SET の名前が空になる。
  CAx-IF（CAx Implementor Forum）が出した PMI の推奨手順（版 4.1）は、8.1.1 節と 8.4 節で名前を求める。
  TESSELLATED_ANNOTATION_OCCURRENCE には、DRAUGHTING_CALLOUT と同じ名前を付ける。
  TESSELLATED_GEOMETRIC_SET には、表 18 にある「表示する PMI の型の名前」を付ける。
"""

from OCP.StepBasic import StepBasic_MeasureWithUnit
from OCP.StepVisual import StepVisual_DraughtingCallout
from OCP.TCollection import TCollection_HAsciiString

LENGTH_MEASURE = "LENGTH_MEASURE"
ANGLE_MEASURE = "PLANE_ANGLE_MEASURE"


def fix_model(model, presented_types):
    """モデルを直し、直した実体の数を返す。

    presented_types は、DRAUGHTING_CALLOUT の名前から、表 18 の型の名前を引く辞書である。
    """
    entities = [model.Value(number) for number in range(1, model.NbEntities() + 1)]
    return {
        "measure_names": fix_measure_names(entities),
        "annotation_names": fix_annotation_names(entities, presented_types),
    }


def fix_measure_names(entities):
    fixed = 0
    for entity in entities:
        if type(entity) is not StepBasic_MeasureWithUnit:
            continue
        member = entity.ValueComponentMember()
        if not member.HasName():
            member.SetName(measure_name(entity))
            fixed += 1
    return fixed


def measure_name(entity):
    """単位が平面角なら PLANE_ANGLE_MEASURE を、ほかは LENGTH_MEASURE を返す。"""
    unit_type = type(entity.UnitComponent().NamedUnit()).__name__
    return ANGLE_MEASURE if "PlaneAngle" in unit_type else LENGTH_MEASURE


def fix_annotation_names(entities, presented_types):
    fixed = 0
    for entity in entities:
        if not isinstance(entity, StepVisual_DraughtingCallout):
            continue
        name = entity.Name().ToCString()
        for index in range(1, entity.NbContents() + 1):
            occurrence = entity.ContentsValue(index).Value()
            occurrence.SetName(TCollection_HAsciiString(name))
            occurrence.Item().SetName(TCollection_HAsciiString(presented_types[name]))
            fixed += 1
    return fixed
