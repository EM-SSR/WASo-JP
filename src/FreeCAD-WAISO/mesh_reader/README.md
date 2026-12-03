# mesh_reader の説明書

## 範囲

mesh_reader は、アドオン FreeCAD-WAISO のうち、メッシュと結果のファイルを読む部分である。mesh_reader は、[addon.md](../../../docs/waiso-auth/cad/addon.md) の $R_{\mathrm{fmt}}$ と $O(\delta)$ を、JSON（JavaScript Object Notation）で返す。読むファイルは、次の 4 形式である。

- CalculiX の入力のファイル（inp）
- CalculiX の結果のファイル（frd）
- VTK（Visualization Toolkit）の旧形式のファイル（vtk）と XML（Extensible Markup Language）のファイル（vtu）

ハーネスの検査 mesh-count と mesh-quality が、この JSON を読む。検査の述語は、[formalization.md](../../../docs/waiso-auth/cad/formalization.md) の「メッシュ」の節にある。

## 略語と記号

- ccx：CalculiX CrunchiX（CalculiX のソルバー）
- MAPDL：Ansys Mechanical APDL（APDL は Ansys Parametric Design Language）
- $J$：ヤコビアン。要素のパラメーターの座標を全体の座標に写す写像について、そのヤコビ行列の行列式である
- $\kappa$：要素の種類。名前は、[mesh-quality.md](../../../docs/waiso-auth/survey/mesh-quality.md)「形式と要素の種類」の表の行に当たる（tria3、tria6、quad4、quad8、tetra4、tetra10、hexa8、hexa20、penta6、penta15）

## 使い方

アドオンのルート（src/FreeCAD-WAISO か、Mod の下の FreeCAD-WAISO）で、次のコマンドを実行する。

```
python -m mesh_reader <ファイルのパス> --freecad-cmd D:/Programs/FreeCAD/bin/FreeCADCmd.exe
```

`--freecad-cmd` は、inp と frd を読むときに使う。付けないときは、環境変数 WAISO_FREECAD_CMD か、PATH の FreeCADCmd を使う。読めないときは、標準エラーに理由を書き、終了コード 1 で終える。

## 結果の JSON

標準出力の最後の行に、次のキーの JSON を書く。

| キー | 値 | addon.md の記号 |
|---|---|---|
| file | 読んだファイルの絶対のパス | $\delta$ |
| nodes | 節点の数 | $N^{\mathrm{node}}$ |
| elements | 要素の数。はりの要素も数える | $N^{\mathrm{elem}}$ |
| element_types | $\kappa$ の名前から要素の数への辞書。はりは seg2、seg3 である。mesh-quality.md の表にない VTK の型の要素は、vtk_cell_{型の番号} である | $\kappa(\mathcal{E})$ |
| fields | 結果の欄の名前から、値を持つ節点の数への辞書。inp では空の辞書である | $\lvert\mathrm{dom}\,F(f)\rvert$ |
| quality | `[kappa, measure, min, max]` の配列の列 | $O(\delta)$ |

例を示す。

```json
{"file": "D:/work/solid.frd", "nodes": 32, "elements": 2, "element_types": {"hexa20": 2},
 "fields": {"disp[1]": 32, "stress[1]": 32},
 "quality": [["hexa20", "scaled_jacobian", 1.0, 1.0], ["hexa20", "j_min", 125.0, 125.0]]}
```

結果の欄の名前は、形式ごとに次のとおりである。

- frd：「欄[組の番号]」である。欄は、FreeCAD の read_frd_result のキー（disp、stress、strain、peeq、temp、heatflux、mflow、npressure）である。組の番号は、増分かモードの順で、1 から数える。
- vtk と vtu：節点のデータの配列の名前である。値の成分のどれかが NaN（Not a Number。値のないことを表す浮動小数点数）の節点は、値を持たないとする。要素のデータの配列は、数えない。

quality の min と max は、その $\kappa$ の要素の測度の最小と最大である。次の 2 点の扱いがある。

- 値のない要素（長さ 0 の辺を持つ要素など）は、最小と最大から除く。全ての要素で値がない測度は、列に入れない。
- 値は、±1.0e30 の範囲に切り詰める。理由は 2 個ある。Verdict が値をこの範囲に切り詰めることと、JSON が無限大を表せないことである。そのため、MAPDL の測度も、同じ範囲に切り詰める。

## 動く順

1. `__main__.py` が、形式を拡張子で決める。
2. inp と frd では、runner.py が FreeCADCmd で freecad_read.py を動かす。freecad_read.py は、FreeCAD 1.1.4 の feminout の関数で読む。inp は importInpMesh.read_inp、frd は importCcxFrdResults.read_frd_result である。そして、節点、要素、結果の欄の数を、交換のファイル（JSON）に書く。
3. runner.py が、uv の一時的な環境で measure を動かす。measure は、交換のファイルか、VTK のファイルを読み、結果の JSON を書く。

vtu は vtkXMLUnstructuredGridReader で、vtk は vtkDataSetReader で読む。どちらも VTK 9.7.2 のクラスである。feminout の VTK の読み込みは、メッシュと、FreeCAD の結果の名前を持つ欄だけを読む。measure は、節点のデータの配列を全て数える。そのため、VTK の読み込みを使う。

FreeCAD の FemMesh の write で vtu を書く方法は、使わない。2026-11-24 に FreeCAD 1.1.4 で確かめたところ、write は座標を 32 ビットの浮動小数点数で書いた。また、立体の要素とシェルの要素を持つメッシュでは、立体の要素だけを書いた。

## 使った実装と版

| 実装 | 版 | 使うもの |
|---|---|---|
| FreeCAD の feminout | 1.1.4 | importInpMesh.read_inp、importCcxFrdResults.read_frd_result。節点の順の並べ替えの表 |
| VTK | 9.7.2（PyPI（Python Package Index）に出た日は 2026-11-04） | vtkMeshQuality（Verdict の測度）、セルの形状関数の微分（InterpolateDerivs）、VTK の読み込み |
| NumPy | 2.5.4（PyPI に出た日は 2026-10-10） | 要素ごとの配列の計算 |
| uv | 0.5 以降 | 一時的な環境。`--exclude-newer 2026-11-10` で、VTK が依存するパッケージにも、2 週間より古い版を使う |
| Python | 3.12 | vtk 9.7.2 の wheel がある版 |

FreeCAD 1.1.4 も VTK を持つが、版は 9.3 である。そのため、測度は、uv の環境の VTK 9.7.2 で計算する。

## 節点の順

feminout は、要素の節点を FreeCAD の順に並べ替えて返す。kinds.py の `to_freecad` は、read_inp の並べ替えの表と同じである。measure は、この表の逆で、ccx の inp の順に戻す。ccx の inp の順は、VTK の順と同じである。frd の要素の節点も、read_frd_result が FreeCAD の順に並べ替えて返す。そのため、measure は、inp と同じ表の逆で、frd の要素の節点を VTK の順に戻す。ccx の inp の順と VTK の順が同じことは、試験の ideal で確かめた。frd の要素が同じ表で戻ることは、試験の ccx で確かめた。

## 族ごとの測度

[formalization.md](../../../docs/waiso-auth/cad/formalization.md)「メッシュ」の節の 7 個の族について、measure が出す測度は次のとおりである。Verdict の測度の名前は、vtkMeshQuality の QualityMeasureTypes を小文字にした名前である。括弧の中は、測度を出す $\kappa$ である。

| 族 | Verdict の測度 | MAPDL の測度 |
|---|---|---|
| アスペクト比 | aspect_ratio（三角形、四角形、四面体） | mapdl_aspect_ratio（四角形、六面体） |
| 辺の比 | edge_ratio（全ての $\kappa$） | なし |
| ヤコビアン | scaled_jacobian（全ての $\kappa$） | mapdl_jacobian_ratio（tria3 と tetra4 を除く全て）、j_min（全ての $\kappa$） |
| 角 | min_angle（三角形、四角形、四面体）、max_angle（三角形、四角形）。四面体の min_angle は、最小二面角である | mapdl_maximum_corner_angle（全ての $\kappa$） |
| スキュー | skew（四角形、六面体）、equiangle_skew（全ての $\kappa$） | なし |
| 平行の偏り | なし | mapdl_parallel_deviation（四角形、六面体、三角柱） |
| 反り | warpage（四角形） | mapdl_warping_factor（四角形、六面体、三角柱） |

### 2 次の要素の Verdict の測度

2026-11-24 に、vtkMeshQuality 9.7.2 で、2 次の要素ごとに全ての測度を試した。2 次の要素の式を持つ測度だけが、要素の全ての節点で値を返した。ほかの測度は、NaN を返した。LinearApproximation を有効にすると、vtkMeshQuality は、2 次の要素を角の節点で計算した値を、別の配列「Quality (Linear Approx)」に書く。measure は、2 次の要素の測度を次のように計算する。

| $\kappa$ | 全ての節点で計算する測度 | 角の節点で計算する測度 |
|---|---|---|
| tria6 | scaled_jacobian | 残りの全て |
| quad8 | なし | 全て |
| tetra10 | scaled_jacobian | 残りの全て |
| hexa20 | なし | 全て |
| penta15 | なし | 全て |

### MAPDL の測度

MAPDL の測度は、MAPDL Theory Reference 2026 R1 の 12.1 節の記述から、mapdl.py と jacobian.py に書いた。要素の値は、12.1.2 節のとおり、面と断面の値の最悪である。面と断面の多角形は、faces.py にある。

| 測度 | 計算 | 面と断面 |
|---|---|---|
| mapdl_aspect_ratio | 四角形を平均の平面に射影する。辺の中点を結ぶ 2 本の線を中心に長方形を作り、辺の比の最大を取る（12.1.5 節） | 四角形の面。六面体では 3 個の断面も使う |
| mapdl_parallel_deviation | 向かい合う 2 辺の単位ベクトルの間の角の、大きい方（12.1.7 節） | 四角形の面。六面体では 3 個の断面も使う |
| mapdl_maximum_corner_angle | 隣り合う 2 辺の間の角の最大（12.1.9 節） | 全ての面。四面体では 6 個の、六面体では 3 個の断面も使う |
| mapdl_warping_factor | 辺の高さの差を、射影した面積の平方根で割った値（12.1.11 節） | 四角形の面だけ |
| mapdl_jacobian_ratio | 標本の点の J の最大を最小で割った値（12.1.10 節） | 要素の全体 |

ヤコビアン比の標本の点は、12.1.10 節の表による。8 節点の四角形は角と中心、20 節点の六面体は全ての節点と中心、ほかの要素は角の節点である。線形の三角形と四面体は、MAPDL が計算しないので出さない。

次の点は、MAPDL の本文から決まらないので、measure は表のとおりに扱う。

| 点 | 扱い | 理由 |
|---|---|---|
| 三角形のアスペクト比 | 出さない。四面体と三角柱のアスペクト比も出さない | 12.1.4 節の最後の式が画像で、本文から読めない |
| 三角柱の断面 | 使わない。面だけを使う | 断面の節点を示す図 12.3 を、本文から読めない |
| 平面の要素の J | 2 本の接ベクトルの外積を、角の節点から作った法線に射影した値 | 12.1.10 節は、四角形の J の求め方を書かない |
| ヤコビアン比の 0 | 最大か最小が 0 なら、-100 にする | 比が値を持たない |
| 全ての点で J が負の要素 | 比はそのまま（例：-1 / -2 = 0.5）である。この要素は j_min で見付かる | 12.1.10 節は、符号が違う場合だけを定める |
| シェルの厚さの反りの係数 | 計算しない | メッシュのファイルが厚さを持たない |

### j_min

j_min は、ccx の積分点での J の最小である。積分点の座標は、ccx 2.24 のソースの gauss.f による。FreeCAD 1.1.4 に付く ccx は 2.22 である。2026-11-24 に、2.22 と 2.24 の gauss.f を比べ、gauss3d1〜gauss3d8 と gauss2d1〜gauss2d5 の値が同じことを確かめた。値は、ccx のパラメーターの座標で測った J である。$\kappa$ は、完全積分と低減積分の型をまとめる。そのため、j_min は、その $\kappa$ の型が使う積分点の和集合で求める。

| $\kappa$ | 積分点 |
|---|---|
| tetra4 | 1 点（gauss3d4） |
| tetra10 | 4 点（gauss3d5） |
| hexa8 | 2 × 2 × 2 点と中心（gauss3d2、gauss3d1） |
| hexa20 | 3 × 3 × 3 点と 2 × 2 × 2 点（gauss3d3、gauss3d2） |
| penta6 | 2 点（gauss3d7） |
| penta15 | 9 点（gauss3d8） |
| tria3、tria6 | 1 点、3 点（三角柱の積分点の、面の中の座標） |
| quad4、quad8 | 2 × 2 点と中心、3 × 3 点と 2 × 2 点（六面体の積分点の、面の中の座標） |

シェルと平面の要素は、ccx が立体の要素に展開してから解く。メッシュのファイルは厚さを持たないので、j_min は、面の中の点で、平面の要素の J から求める。

## 読めないもの

| もの | 理由 |
|---|---|
| inp の、read_inp が読まない型（M3D3、C3D10T など） | read_inp は、その要素を読まずに飛ばす。型の後に別のキーワードが続くと、飛ばしたことは出力に出ない。freecad_read.py は、型を確かめ、誤りにする |
| 非構造格子でない VTK のファイルと、要素のない VTK のファイル | 要素の型を持たない |
| frd の座標の 6 桁より細かい値 | frd は、座標を有効数字 6 桁で書く |

## ファイルの一覧

| 名前 | 中身 |
|---|---|
| `__main__.py` | 最初に動くモジュール。形式を決め、FreeCADCmd と measure を順に動かす |
| runner.py | FreeCADCmd と uv の起動。VTK と NumPy の版 |
| freecad_read.py | FreeCADCmd で動き、feminout で inp と frd を読み、交換のファイルを書く |
| measure/ | uv の環境で動き、測度を計算して結果の JSON を書く |

分け方：動く Python ごとに分ける。`__main__.py` と runner.py は、標準のライブラリーだけで動く。freecad_read.py は、FreeCADCmd で動く。measure/ は、VTK を持つ uv の環境で動く。

runner.py は、freecad_waiso/export/runner.py から、次の 3 個の関数を読む。

- find_uv：uv の実行ファイルを探す
- writer_environment：外の Python に FreeCAD の Python の設定を引き継がない環境変数を作る
- no_window_flag：Windows でコンソールの窓を開かない設定を返す

## 参照するドキュメント

- [measure/README.md](measure/README.md)：測度を計算する部分の説明書
- [../README.md](../README.md)：アドオンの説明書
- [../tests/README.md](../tests/README.md)：試験の手順と結果
- [docs/waiso-auth/cad/addon.md](../../../docs/waiso-auth/cad/addon.md)：$R_{\mathrm{fmt}}$ と $O(\delta)$ の式
- [docs/waiso-auth/cad/formalization.md](../../../docs/waiso-auth/cad/formalization.md)：検査 mesh-count と mesh-quality の述語と、測度の 7 個の族
- [docs/waiso-auth/survey/mesh-quality.md](../../../docs/waiso-auth/survey/mesh-quality.md)：測度の式としきい値の調査
- MAPDL Theory Reference 2026 R1、12.1 節：ansyshelp.ansys.com の ans_thry/thy_et7.html
- ccx 2.24 のソース：www.dhondt.de の ccx_2.24.src.tar.bz2 の src/gauss.f

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-24 | 初版。inp、frd、vtk、vtu を読み、節点、要素、結果の欄の数と、要素の品質の測度を返す部分を書いた |
