# FreeCAD は、GUI で起動するときだけ、このファイルを実行する。
# ワークベンチ WAISO を登録する。コマンドの本体は freecad_waiso/gui/commands.py にある。

import FreeCADGui


class WaisoWorkbench(FreeCADGui.Workbench):
    MenuText = "WAISO"
    ToolTip = "PMI、保存したビュー、GVP を付ける。立体、PMI、GVP を STEP AP242 で書き出す。"

    def Initialize(self):
        from freecad_waiso.gui.commands import COMMAND_NAMES, register_commands
        register_commands()
        self.appendToolbar("WAISO", list(COMMAND_NAMES))
        self.appendMenu("WAISO", list(COMMAND_NAMES))

    def GetClassName(self):
        return "Gui::PythonWorkbench"


FreeCADGui.addWorkbench(WaisoWorkbench())
