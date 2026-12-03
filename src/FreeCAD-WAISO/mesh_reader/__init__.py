"""メッシュと結果のファイルを読み、addon.md の R_fmt と O(δ) を JSON で返す。

ファイルは、CalculiX の inp と frd、VTK（Visualization Toolkit）の vtk と vtu である。
このパッケージの __main__.py と runner.py は、標準のライブラリーだけで動く。
freecad_read.py は FreeCADCmd の中で、measure/ は uv の一時的な環境で動く。
"""
