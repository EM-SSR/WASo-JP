"""XCAF のドキュメントを STEP AP242 に書き、書いたファイルの実体を数える。

OCCT は Open CASCADE Technology、XCAF は OCCT の Extended Common Application Framework である。
STEP は ISO 10303（Standard for the Exchange of Product model data）で、AP242 はその応用規格 242（ISO 10303-242）である。
PMI は製品と製造の情報（Product and Manufacturing Information）である。
GVP は検証用のプロパティー（Geometric Validation Properties）である。
"""

import re
from pathlib import Path

from OCP.IFSelect import IFSelect_ReturnStatus
from OCP.Interface import Interface_Static
from OCP.STEPCAFControl import STEPCAFControl_Controller, STEPCAFControl_Writer
from OCP.STEPConstruct import STEPConstruct
from OCP.STEPControl import STEPControl_StepModelType
from OCP.StepRepr import StepRepr_ProductDefinitionShape
from OCP.StepShape import StepShape_ShapeDefinitionRepresentation

from .model_fixes import fix_model

# OCCT 7.8.1 の write.step.schema で、AP242 を選ぶ値である。
SCHEMA = "AP242DIS"

# FreeCAD の長さの単位は mm である。STEP の長さの単位も mm にする。
LENGTH_UNIT = "MM"

# ISO 1101 の 15 個の幾何特性に当たる、ISO 10303-242 の幾何公差の型。複合の実体の中の型も数える。
TOLERANCE_PATTERN = (
    r"\b(?:ANGULARITY|CIRCULAR_RUNOUT|COAXIALITY|CONCENTRICITY|CYLINDRICITY|FLATNESS|LINE_PROFILE|PARALLELISM"
    r"|PERPENDICULARITY|POSITION|ROUNDNESS|STRAIGHTNESS|SURFACE_PROFILE|SYMMETRY|TOTAL_RUNOUT)_TOLERANCE\s*\("
)

# 書いたファイルで数える実体。キーは、結果の JSON（JavaScript Object Notation）の名前である。
ENTITY_PATTERNS = {
    "dimensional_size": r"\bDIMENSIONAL_SIZE\s*\(",
    "dimensional_location": r"\bDIMENSIONAL_LOCATION\s*\(",
    "geometric_tolerance": TOLERANCE_PATTERN,
    "datum": r"\bDATUM\s*\(",
    "camera_model": r"\bCAMERA_MODEL_D3\w*\s*\(",
    "draughting_model": r"\bDRAUGHTING_MODEL\s*\(",
    "tessellated_annotation_occurrence": r"\bTESSELLATED_ANNOTATION_OCCURRENCE\s*\(",
}


def write_step(document, path, presented_types, solid_shapes):
    """スキーマを AP242 にして、PMI と GVP を含めて書く。直した実体の数と、立体ごとの形状の表現の番号を返す。

    presented_types は、表示の名前から、表示する PMI の型の名前を引く辞書である（model_fixes.py）。
    part21_patch.py は、保存したビューに立体を入れるとき、この形状の表現の番号を使う。
    """
    STEPCAFControl_Controller.Init_s()
    Interface_Static.SetCVal_s("write.step.schema", SCHEMA)
    Interface_Static.SetCVal_s("write.step.unit", LENGTH_UNIT)
    writer = STEPCAFControl_Writer()
    writer.SetDimTolMode(True)
    writer.SetPropsMode(True)
    writer.SetNameMode(True)
    if not writer.Transfer(document, STEPControl_StepModelType.STEPControl_AsIs):
        raise RuntimeError("STEPCAFControl_Writer が XCAF のドキュメントを変換できない。")
    model = writer.ChangeWriter().Model()
    fixes = fix_model(model, presented_types)
    finder = writer.ChangeWriter().WS().TransferWriter().FinderProcess()
    representations = [solid_representation(model, finder, shape) for shape in solid_shapes]
    status = writer.Write(str(path))
    if status != IFSelect_ReturnStatus.IFSelect_RetDone:
        raise OSError(f"STEP のファイルを書けない：{path}（{status}）")
    return fixes, representations


def solid_representation(model, finder, shape):
    """立体を持つ形状の表現のうち、製品の形状（PRODUCT_DEFINITION_SHAPE）を定める表現の番号を返す。

    StepData_StepWriter は、モデルの中の位置を、ファイルの実体の番号に書く。位置は 1 から数える。
    Interface_InterfaceModel::Number は、書く前には 0 を返す。そのため、位置はモデルの並びから数える。
    GVP の SHAPE_REPRESENTATION も同じ立体を持つので、SHAPE_DEFINITION_REPRESENTATION で区別する。
    """
    solid = STEPConstruct.FindEntity_s(finder, shape)
    entities = [model.Value(number) for number in range(1, model.NbEntities() + 1)]
    for entity in entities:
        if not isinstance(entity, StepShape_ShapeDefinitionRepresentation):
            continue
        representation = entity.UsedRepresentation()
        if isinstance(entity.Definition().PropertyDefinition(), StepRepr_ProductDefinitionShape) and has_item(representation, solid):
            return entities.index(representation) + 1
    raise RuntimeError("STEP のモデルに、立体の形状の表現がない。")


def has_item(representation, item):
    return any(representation.ItemsValue(index) == item for index in range(1, representation.NbItems() + 1))


def count_entities(path):
    """書いた STEP のファイルの FILE_SCHEMA と、実体の数を返す。"""
    text = Path(path).read_text(encoding="utf-8", errors="replace")
    schema = re.search(r"FILE_SCHEMA\s*\(\s*\(\s*'([^']*)'", text)
    counts = {name: len(re.findall(pattern, text)) for name, pattern in ENTITY_PATTERNS.items()}
    schema_name = " ".join(schema.group(1).split()) if schema else ""
    return {"file_schema": schema_name, "entities": counts}
