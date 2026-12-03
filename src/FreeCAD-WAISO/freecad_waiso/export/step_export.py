"""W_242：FreeCAD のドキュメントから STEP AP242 を書き出す。

STEP は ISO 10303（Standard for the Exchange of Product model data）で、AP242 はその応用規格 242（ISO 10303-242）である。
PMI は製品と製造の情報（Product and Manufacturing Information）である。
OCCT は Open CASCADE Technology、XCAF は OCCT の Extended Common Application Framework である。
BREP は、OCCT の形状のファイル（境界表現。Boundary Representation）である。
FreeCAD の「ファイル」→「エクスポート」も、このモジュールで書き出す。
Init.py が FreeCAD.addExportType でこのモジュールを登録する。FreeCAD は export を呼ぶ。
"""

import tempfile
from pathlib import Path

from .payload import write_payload
from .runner import run_writer


def export_ap242(document, step_path, solid_objects=None, work_directory=None):
    """立体と、ドキュメントの全ての PMI とビューを XCAF に書き、STEP AP242 で書き出す。

    OCCT 7.8.1 は、ビューを STEP に書かない。xcaf_writer が、書いた後のファイルにビューを足す（src/FreeCAD-WAISO/README.md の「書き出せる範囲」の節）。

    solid_objects を渡さないと、最終の結果である立体を全て書き出す。
    work_directory を渡すと、交換のファイルと BREP をそこに残す。結果は、xcaf_writer が書く JSON（JavaScript Object Notation）を辞書にしたものである。
    """
    solids = list(solid_objects) if solid_objects else result_solids(document)
    if not solids:
        raise ValueError("書き出す立体がない。")
    step_path = Path(step_path).resolve()
    if work_directory is not None:
        Path(work_directory).mkdir(parents=True, exist_ok=True)
        return write_with(document, solids, step_path, work_directory)
    with tempfile.TemporaryDirectory(prefix="waiso_ap242_") as directory:
        return write_with(document, solids, step_path, directory)


def write_with(document, solids, step_path, directory):
    payload_path = write_payload(document, solids, directory)
    return run_writer(payload_path, step_path)


def result_solids(document):
    """立体を持ち、ほかの形状の入力に使われていない Part のオブジェクトを返す。"""
    return [document_object for document_object in document.Objects if has_solid(document_object) and not used_by_shape(document_object)]


def has_solid(document_object):
    return document_object.isDerivedFrom("Part::Feature") and bool(document_object.Shape.Solids)


def used_by_shape(document_object):
    return any(parent.isDerivedFrom("Part::Feature") for parent in document_object.InList)


def export(objects, filename):
    """FreeCAD の「エクスポート」が呼ぶ関数。選んだオブジェクトのうち、立体を持つものを書き出す。

    立体を持つものを選んでいないときは、最終の結果である立体を全て書き出す。
    """
    solids = [document_object for document_object in objects if has_solid(document_object)]
    document = objects[0].Document if objects else None
    if document is None:
        raise ValueError("書き出すオブジェクトを選んでいない。")
    return export_ap242(document, filename, solids or None)
