# FreeCAD は、起動するとき、GUI の有無によらずこのファイルを実行する。
# 書き出しのモジュールを登録し、「ファイル」→「エクスポート」と FreeCADCmd の両方から使えるようにする。

import FreeCAD

FreeCAD.addExportType("STEP AP242 with PMI and GVP (*.step *.stp)", "freecad_waiso.export.step_export")
