# analysis

穴付きの板の解析（成果物 MESH と ANA）を置く。格子は 3 個で、格子 1 が最も細かい。格子の大きさは、ana.qmd の「格子とソルバー」の節にある。

| ファイル | 中身 |
|---|---|
| ana.qmd | 解析の報告書（PLATE-ANA） |
| plate-fem.FCStd | FreeCAD 1.1.4 の FEM のドキュメント。../model/plate.step を読んだ立体と、3 個の解析を持つ |
| Mesh_grid1.inp、Mesh_grid2.inp、Mesh_grid3.inp | CalculiX の入力のファイル |
| Mesh_grid1.frd、Mesh_grid2.frd、Mesh_grid3.frd | CalculiX の結果のファイル |
| grid1.vtu、grid2.vtu、grid3.vtu | FEM の結果を書き出した VTK のファイル |
| Mesh_grid1.cvg、Mesh_grid2.cvg、Mesh_grid3.cvg | 反復ごとの残差 |
| Mesh_grid1.sta、Mesh_grid2.sta、Mesh_grid3.sta | 増分と反復の数 |
| Mesh_grid1.dat、Mesh_grid2.dat、Mesh_grid3.dat | 固定の面の反力 |

inp、frd、vtu、cvg、sta、dat は、FreeCAD の FEM と CalculiX 2.22 が書いた。直接編集しない。

報告書 ana.qmd は、メッシュのファイルと同じディレクトリーに置く。検査 mesh-count が、報告書の YAML の欄 mesh から節点と要素の数を読むときに、同じディレクトリーか親のディレクトリーの qmd を探すからである。
