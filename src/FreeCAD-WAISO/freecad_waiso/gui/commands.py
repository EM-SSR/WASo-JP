"""ワークベンチ WAISO のコマンド。

PMI のコマンドは、3D ビューで選んだ面と辺を参照にする。値はダイアログで聞く。
PMI は製品と製造の情報（Product and Manufacturing Information）である。GVP は検証用のプロパティー（Geometric Validation Properties）である。
"""

import FreeCAD
import FreeCADGui

from ..export.step_export import export_ap242, result_solids
from ..pmi.create import (
    LOCATION_KINDS,
    add_datum,
    add_dimension,
    add_geometric_tolerance,
    add_saved_view,
)
from ..pmi.feature import is_pmi
from ..pmi.gvp import update_gvp
from ..pmi.vocabulary import DIMENSION_KINDS, TOLERANCE_CHARACTERISTICS
from . import dialogs

# 透視投影のカメラは、窓の大きさを持たない。その場合に使う窓の大きさ（mm）。
DEFAULT_WINDOW = (100.0, 100.0)


class WaisoCommand:
    """コマンドの共通の部分。run が投げた誤りを、ダイアログでユーザーに示す。"""

    menu_text = ""
    tool_tip = ""

    def GetResources(self):
        return {"MenuText": self.menu_text, "ToolTip": self.tool_tip}

    def IsActive(self):
        return FreeCAD.ActiveDocument is not None

    def Activated(self):
        document = FreeCAD.ActiveDocument
        document.openTransaction(self.menu_text)
        try:
            self.run(document)
            document.commitTransaction()
        except dialogs.Cancelled:
            document.abortTransaction()
        except (ValueError, KeyError, RuntimeError, OSError) as error:
            document.abortTransaction()
            dialogs.show_error(self.menu_text, str(error))
        document.recompute()

    def run(self, document):
        raise NotImplementedError


class AddDimension(WaisoCommand):
    menu_text = "寸法を足す"
    tool_tip = "選んだ面か辺に寸法を足す。2 個を選ぶと、位置の寸法にできる。"

    def run(self, document):
        references = selected_references()
        kind = dialogs.ask_choice(self.menu_text, "寸法の種類", DIMENSION_KINDS)
        first, second = split_location(references, kind)
        nominal = dialogs.ask_number(self.menu_text, "呼び値（mm か °）")
        tolerance_class = dialogs.ask_text(self.menu_text, "ISO 286 の公差クラス（例：H7。なければ空）")
        upper, lower = (0.0, 0.0) if tolerance_class else ask_deviations(self.menu_text)
        add_dimension(document, first, kind, nominal, second, upper, lower, tolerance_class)


class AddGeometricTolerance(WaisoCommand):
    menu_text = "幾何公差を足す"
    tool_tip = "選んだ面か辺に幾何公差を足す。"

    def run(self, document):
        references = selected_references()
        characteristic = dialogs.ask_choice(self.menu_text, "幾何特性", TOLERANCE_CHARACTERISTICS)
        value = dialogs.ask_number(self.menu_text, "公差の値（mm）")
        letters = dialogs.ask_text(self.menu_text, "データムの文字の並び（例：A,B。なければ空）")
        datum_references = [letter.strip() for letter in letters.split(",") if letter.strip()]
        diameter_zone = dialogs.ask_yes(self.menu_text, "公差域は円筒（記号 ⌀）か")
        add_geometric_tolerance(document, references, characteristic, value, datum_references, diameter_zone)


class AddDatum(WaisoCommand):
    menu_text = "データムを足す"
    tool_tip = "選んだ面か辺をデータムにする。"

    def run(self, document):
        references = selected_references()
        letter = dialogs.ask_text(self.menu_text, "データムの文字")
        if not letter:
            raise ValueError("データムの文字が空である。")
        add_datum(document, references, letter)


class AddSavedView(WaisoCommand):
    menu_text = "ビューを保存する"
    tool_tip = "今の 3D ビューのカメラを、保存したビューにする。選んだ PMI をビューに出す。PMI を選んでいなければ、全ての PMI を出す。"

    def run(self, document):
        camera = current_camera()
        selected = [document_object for document_object in FreeCADGui.Selection.getSelection() if is_pmi(document_object)]
        pmi_objects = selected or [document_object for document_object in document.Objects if is_pmi(document_object)]
        label = dialogs.ask_text(self.menu_text, "ビューの名前", "SavedView")
        add_saved_view(document, pmi_objects=pmi_objects, label=label or "SavedView", **camera)


class UpdateGvp(WaisoCommand):
    menu_text = "GVP を計算する"
    tool_tip = "最終の結果である立体について、体積、表面積、重心を計算してプロパティーに書く。"

    def run(self, document):
        for document_object in result_solids(document):
            update_gvp(document_object)


class ExportAp242(WaisoCommand):
    menu_text = "STEP AP242 で書き出す"
    tool_tip = "立体、PMI、GVP、保存したビューを STEP AP242 で書き出す。"

    def run(self, document):
        path = dialogs.ask_save_path(self.menu_text, "STEP (*.step *.stp)")
        result = export_ap242(document, path)
        dialogs.show_message(self.menu_text, f"書き出した：{result['step']}\nOCCT（Open CASCADE Technology）のドキュメントに書いた数：{result['xcaf']}")


def selected_references():
    """3D ビューで選んだ部分形状を、(オブジェクト, [名前]) の並びで返す。"""
    references = [
        (selection.Object, list(selection.SubElementNames))
        for selection in FreeCADGui.Selection.getSelectionEx()
        if selection.SubElementNames
    ]
    if not references:
        raise ValueError("面か辺を選んでいない。")
    return references


def split_location(references, kind):
    """ユーザーが位置の寸法を選んだときは、2 個の部分形状を、1 個目と 2 個目に分ける。"""
    flat = [(document_object, name) for document_object, names in references for name in names]
    if kind in LOCATION_KINDS and len(flat) == 2:
        if dialogs.ask_yes("寸法を足す", "選んだ 2 個の形体について、位置の寸法を作るか"):
            return [flat[0]], [flat[1]]
    return references, []


def ask_deviations(title):
    upper = dialogs.ask_number(title, "上の許容差（符号付き）")
    lower = dialogs.ask_number(title, "下の許容差（符号付き）")
    return upper, lower


def current_camera():
    """今の 3D ビューのカメラを、add_saved_view の引数の辞書にして返す。"""
    view = FreeCADGui.ActiveDocument.ActiveView
    node = view.getCameraNode()
    rotation = FreeCAD.Rotation(*node.orientation.getValue().getValue())
    parallel = view.getCameraType() == "Orthographic"
    height = node.height.getValue() if parallel else DEFAULT_WINDOW[1]
    width = height * node.aspectRatio.getValue() if parallel else DEFAULT_WINDOW[0]
    return {
        "position": tuple(node.position.getValue().getValue()),
        "direction": rotation.multVec(FreeCAD.Vector(0, 0, -1)),
        "up": rotation.multVec(FreeCAD.Vector(0, 1, 0)),
        "projection": "parallel" if parallel else "central",
        "window": (width, height),
    }


COMMANDS = {
    "WAISO_AddDimension": AddDimension,
    "WAISO_AddGeometricTolerance": AddGeometricTolerance,
    "WAISO_AddDatum": AddDatum,
    "WAISO_AddSavedView": AddSavedView,
    "WAISO_UpdateGvp": UpdateGvp,
    "WAISO_ExportAp242": ExportAp242,
}
COMMAND_NAMES = tuple(COMMANDS)


def register_commands():
    for name, command_class in COMMANDS.items():
        FreeCADGui.addCommand(name, command_class())
