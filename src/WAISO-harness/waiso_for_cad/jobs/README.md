# jobs

検査が別のプロセスで走らせるスクリプトである。どのスクリプトも waiso のパッケージを読み込まない。

| ファイル | 走らせる環境 | 入力と出力 | 中身 |
|---|---|---|---|
| shape_report.py | FreeCADCmd。FreeCAD に付く Python（FreeCAD 1.1.4 では 3.11） | 入力のパスを環境変数 WAISO_JOB_INPUT で受け取り、結果の JSON を WAISO_JOB_OUTPUT のパスに書く | STEP の形状の BRepCheck と BOP の検査の結果、辺と面の測度、体積、表面積、重心、バウンディングボックスの対角線の長さ |
| dxf_annotations.py | uv の環境。ezdxf 1.4.2 を入れる（checks/drawing.py の EZDXF） | DXF のパスを引数で受け取り、JSON を標準出力に書く | DXF のモデル空間の、寸法の測った値と、寸法の上書きの文字列、TEXT と MTEXT の文字列 |
