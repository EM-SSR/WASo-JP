"""STEP のファイルを、OCCT 7.8.1 の STEPCAFControl_Reader で XCAF に読み戻し、保存したビューを数える。

OCCT は Open CASCADE Technology、XCAF は OCCT の Extended Common Application Framework である。
STEP は ISO 10303（Standard for the Exchange of Product model data）で、AP242 はその応用規格 242（ISO 10303-242）である。
PMI は製品と製造の情報（Product and Manufacturing Information）である。
FreeCAD の外の Python で、cadquery-ocp 7.8.1.1.post1 を使って動かす。run_test.py が、uv でこのスクリプトを起動する。
結果は、標準出力の最後の行に JSON（JavaScript Object Notation）で書く。各ビューについて、名前と、ビューに出す立体と PMI の数を書く。
"""

import json
import sys

from OCP.IFSelect import IFSelect_ReturnStatus
from OCP.STEPCAFControl import STEPCAFControl_Reader
from OCP.TCollection import TCollection_ExtendedString
from OCP.TDF import TDF_LabelSequence
from OCP.TDocStd import TDocStd_Document
from OCP.XCAFApp import XCAFApp_Application
from OCP.XCAFDoc import XCAFDoc_DocumentTool, XCAFDoc_View


def read_document(step_path):
    document = TDocStd_Document(TCollection_ExtendedString("MDTV-XCAF"))
    XCAFApp_Application.GetApplication_s().InitDocument(document)
    reader = STEPCAFControl_Reader()
    reader.SetGDTMode(True)
    reader.SetViewMode(True)
    reader.SetNameMode(True)
    if reader.ReadFile(step_path) != IFSelect_ReturnStatus.IFSelect_RetDone:
        raise OSError(f"STEP のファイルを読めない：{step_path}")
    if not reader.Transfer(document):
        raise RuntimeError(f"STEP のファイルを XCAF に変換できない：{step_path}")
    return document


def saved_views(document):
    """XCAFDoc_ViewTool のビューごとに、名前と、立体と PMI の数を返す。"""
    tool = XCAFDoc_DocumentTool.ViewTool_s(document.Main())
    labels = TDF_LabelSequence()
    tool.GetViewLabels(labels)
    return [view_entry(tool, labels.Value(index)) for index in range(1, labels.Length() + 1)]


def view_entry(tool, label):
    """ビューの名前と、ビューに出す立体と PMI の数を辞書で返す。

    XCAFDoc_View::Set は、ラベルが既に持つ属性を返す。FindAttribute は使わない。OCP の FindAttribute は、引数の属性を差し替えないからである。
    """
    name = XCAFDoc_View.Set_s(label).GetObject().Name().ToCString()
    shapes, annotations = TDF_LabelSequence(), TDF_LabelSequence()
    tool.GetRefShapeLabel(label, shapes)
    tool.GetRefGDTLabel(label, annotations)
    return {"name": name, "solids": shapes.Length(), "pmi": annotations.Length()}


def main(arguments):
    (step_path,) = arguments
    print(json.dumps({"views": saved_views(read_document(step_path))}, ensure_ascii=False))


if __name__ == "__main__":
    main(sys.argv[1:])
