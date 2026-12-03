# FreeCAD-WAISO の試験の手順、合否の条件、結果

## 範囲

アドオンの試験である。試験は、STEP の書き出しの試験と、メッシュの読み込みの試験の 2 個である。2026-11-24 に、2 個の試験の合否の条件は、全て成り立った。install.py は、このディレクトリーを Mod に写さない。このファイルで使う略語の元の用語と、記号の意味は、次のとおりである。

- SFA：NIST（米国国立標準技術研究所）が作った STEP File Analyzer and Viewer
- STEP：ISO 10303（Standard for the Exchange of Product model data）
- PMI：製品と製造の情報（Product and Manufacturing Information）
- GVP：検証用のプロパティー（Geometric Validation Properties）
- CSV：コンマで区切った値のファイル（Comma-Separated Values）
- JSON：JavaScript Object Notation
- OCCT：Open CASCADE Technology
- XCAF：Extended Common Application Framework（OCCT の、形状と属性を持つドキュメント）
- ccx：CalculiX CrunchiX（CalculiX のソルバー）
- MAPDL：Ansys Mechanical APDL（APDL は Ansys Parametric Design Language）
- VTK：Visualization Toolkit
- NaN：Not a Number（値のないことを表す浮動小数点数）
- J：ヤコビアン。ヤコビ行列の行列式である

## ファイルの一覧

| 名前 | 中身 |
|---|---|
| run_test.py | 最初に動かすスクリプト。アドオンを入れ、モデルを書き出す。そして、FreeCAD の数を、SFA の数、読み戻しの数、PMI の検証用のプロパティーの値と比べる |
| box_with_hole.py | FreeCADCmd で動かす試験のモデル |
| sfa_counts.py | SFA の CSV から、PMI の型ごとの数、GVP の数、CAMERA_MODEL_D3 の数を数える。構文の検査の誤りと警告も数える |
| read_back.py | OCCT 7.8.1 の STEPCAFControl_Reader で STEP を XCAF に読み戻し、ビューごとの立体と PMI を数える |
| pmi_validation.py | STEP の PMI の検証用のプロパティーを、ハーネスの検査 pmi（src/WAISO-harness/waiso_for_cad/checks/validation.py）のモジュールで読む。そして、検査 pmi を走らせる |
| run_mesh_test.py | mesh_reader の試験で、最初に動かすスクリプト。要素 1 個の inp と、ccx で解いた解析を読む |
| mesh_cases.py | mesh_reader の試験の要素 1 個の inp と、手で計算した測度の値 |
| mesh_analysis.py | ccx で解く小さい解析の inp |

分け方：試験する部分ごとに、最初に動かすスクリプトを分ける。STEP の書き出しの試験は run_test.py で、メッシュの読み込みの試験は run_mesh_test.py である。STEP の書き出しの試験では、FreeCAD の中で動くスクリプト（box_with_hole.py）と、外の Python で動くスクリプト（run_test.py、sfa_counts.py、read_back.py、pmi_validation.py）を分ける。pmi_validation.py は、ハーネスのモジュールを読むだけで、ハーネスのファイルを変えない。read_back.py は、xcaf_writer と同じ uv の環境（cadquery-ocp 7.8.1.1.post1）で動く。

## STEP の書き出しの試験の走らせ方

リポジトリーのルートで、次のコマンドを実行する。

```
python src/FreeCAD-WAISO/tests/run_test.py --freecad-cmd D:/Programs/FreeCAD/bin/FreeCADCmd.exe --sfa-cl D:/Programs/SFA/sfa-cl.exe --user-mod
```

データのディレクトリーは、FreeCAD がユーザーのデータと Mod を置くディレクトリーである。run_test.py は、一時的なデータのディレクトリーで、次の手順を 1 回実行する。`--user-mod` を付けると、FreeCAD が普段使うデータのディレクトリーでも、同じ手順を 1 回実行する。

1. install.py でアドオンを入れる。一時的なディレクトリーで試験する回では、環境変数 FREECAD_USER_DATA にそのディレクトリーを指定する。
2. FreeCADCmd で box_with_hole.py を動かす。直方体（60 × 40 × 20 mm）に直径 10 mm の穴を開け、次の PMI と保存したビューを付けて書き出す。
   - データム A：底面
   - 寸法：穴の直径 10 H7（DIMENSIONAL_SIZE）
   - 寸法：左の面から穴まで 30 ± 0.1 mm（DIMENSIONAL_LOCATION）
   - 幾何公差：穴の直角度 ⌀0.05、データム A
   - 幾何公差：上面の平面度 0.02。データムを参照しない
   - 保存したビュー：上から見るビュー
3. 書き出した STEP を SFA で読み、CSV を数える。SFA の構文の検査で出た誤りと警告も数える。
4. 書き出した STEP を read_back.py で XCAF に読み戻し、ビューごとの立体と PMI を数える。
5. 書き出した STEP の PMI の検証用のプロパティーを、pmi_validation.py で読む。そして、検査 pmi を走らせる。

## STEP の書き出しの試験の合否の条件

全ての回で次の 4 点が成り立ち、回同士の結果も同じなら、終了コードは 0 である。結果の JSON では、回ごとの checks に 4 点の真偽がある。

- counts_match：[addon.md](../../../docs/waiso-auth/cad/addon.md)「AP242 の書き出し」の式の左辺と右辺が一致する。保存したビューの数（saved_view）も比べる。
- no_syntax_error：SFA の構文の検査で、誤りが 0 件である。警告の数は、sfa の syntax_warnings に記録する。
- read_back_match：読み戻した XCAF のビューの名前と、各ビューの立体と PMI の数が、FreeCAD のビューと同じである。
- pmi_validation_match：STEP に書いた PMI の検証用のプロパティーの値が、box_with_hole.py が FreeCAD のドキュメントから数えた値と同じである。比べる値は、部品の水準の 9 個の数と、幾何公差ごとの 'datum references' である。そのうえ、検査 pmi が、指摘を返さず、MissingData も送らない。つまり、送り手の値は、検査 pmi が STEP の実体から数え直した値とも同じである。

```math
n_{\text{SFA}}(\delta_{\text{MDL}}, \tau) = \bigl|\{\, p \in P(M) : \tau(p) = \tau \,\}\bigr|, \qquad
n^{\text{GVP}}_{\text{SFA}}(\delta_{\text{MDL}}) = |G(M)| = 3\,|S(M)|, \qquad
n^{\text{view}}_{\text{SFA}}(\delta_{\text{MDL}}) = |V(M)|
```

Excel のない端末では、SFA は PMI の解析の表を作らず、実体の型ごとの CSV を書く。そのため、$n_{\text{SFA}}$ は、SFA が読んだ実体の数である。

| $\tau$ | 数える CSV |
|---|---|
| 寸法 | dimensional_size、dimensional_location、angular_size、angular_location と、その with_path の型 |
| 幾何公差 | ISO 1101 が定める 15 個の幾何特性に当たる、tolerance で終わる型。複合の実体の CSV も、名前にこの型を含めば数える |
| データム | datum |
| GVP | property_definition のうち、名前が geometric validation property の行 |
| 保存したビュー | camera_model_d3 |

SFA 5.54 は、一部の CSV を、STEP のファイルと同じディレクトリーでなく、ユーザーのホームの Documents に書く。そのとき、SFA 5.54 は「Some CSV files are saved in the home directory.」の 1 行を出す。どの CSV をホームに書くかの条件は、出力にない。sfa_counts.py は、STEP のファイルの横の CSV だけを数える。ホームの CSV は、前の実行の CSV と区別できないからである。試験のモデルでは、数える CSV は全て STEP のファイルの横にある。

## STEP の書き出しの試験の結果

試験のモデルは、穴のある直方体に、次のものを付けたものである。

- 寸法 2 個
- 幾何公差 2 個（直角度と平面度）
- データム 1 個
- 保存したビュー 1 個

2026-11-24 の結果は、次のとおりである。対象は FreeCAD-WAISO 0.1.0（package.xml の版）である。使ったツールは、FreeCAD 1.1.4、cadquery-ocp 7.8.1.1.post1（OCCT 7.8.1）、SFA 5.54 である。一時的なデータのディレクトリーの回と、FreeCAD が普段使うデータのディレクトリーの回で、結果は同じである。

| 確かめた点 | 結果 |
|---|---|
| SFA の構文の検査 | 誤り 0 件、警告 0 件 |
| SFA の CAMERA_MODEL_D3 の数 | 1（FreeCAD の保存したビューの数と同じ） |
| OCCT 7.8.1 で読み戻したビュー | 1 個。名前は TopView、立体は 1 個、PMI は 5 個（FreeCAD のビューと同じ） |
| SFA の PMI と GVP の数 | 寸法 2、幾何公差 2、データム 1、GVP 3（FreeCAD のプロパティーの数と同じ） |
| PMI の検証用のプロパティー | semantic pmi elements 5、dimensional locations 1、dimensional sizes 1、geometric tolerances 2、composite tolerances 0、datums 1、datum targets 0、annotations 5、views 1。datum references は、直角度で 'A'、平面度で 'none'。全て FreeCAD のドキュメントから数えた値と同じである |
| 検査 pmi | 指摘 0 件。MissingData は送らない |

## メッシュの読み込みの試験の走らせ方

mesh_reader の試験である。リポジトリーのルートで、次のコマンドを実行する。

```
python src/FreeCAD-WAISO/tests/run_mesh_test.py --freecad-cmd D:/Programs/FreeCAD/bin/FreeCADCmd.exe --ccx D:/Programs/FreeCAD/bin/ccx.exe
```

run_mesh_test.py は、一時的なディレクトリーに inp を書き、`python -m mesh_reader` で読む。

## メッシュの読み込みの試験の合否の条件

run_mesh_test.py は、次の 5 点を確かめる。全ての点が成り立てば、終了コードは 0 である。

| 点 | 要素とファイル | 合否の条件 |
|---|---|---|
| ideal | 正三角形、正方形、正四面体、立方体、正三角柱。線形と 2 次の要素の 10 種である。2 次の要素の中間節点は、辺の中点に置く | aspect_ratio、edge_ratio、scaled_jacobian、mapdl_aspect_ratio、mapdl_jacobian_ratio が 1 で、skew、equiangle_skew、mapdl_parallel_deviation が 0 である。その要素の種類が持たない測度は比べない |
| distorted | 直角二等辺三角形、座標の軸の上に節点を持つ四面体、2 × 1 の長方形、平行四辺形、台形の四角形と六面体、反った四角形、矢じりの形の四角形 | 測度が、mesh_cases.py で手で計算した値と、相対の差 $10^{-6}$ 以内で一致する。ヤコビアン比は、角の J の比で計算した値である |
| inverted | 上と下の面を入れ替えた立方体（8 節点、20 節点）と、2 個の節点を入れ替えた正四面体（4 節点、10 節点） | j_min が負である |
| vtk | 立方体 1 個の VTK の旧形式のファイル。節点の欄 temperature は、1 個の節点で NaN である | nodes が 8、elements が 1、element_types が hexa8 の 1、fields の temperature が 7 で、scaled_jacobian が 1 である |
| ccx | 立体の解析（C3D20R を 2 × 1 × 1 個）と、シェルの解析（S8R を 2 × 2 個）。ccx で解き、inp と frd を読む | 立体では、inp と frd の nodes と elements が一致し、全ての測度の最小と最大が相対の差 $10^{-4}$ 以内で一致する。両方の frd で、各欄の値を持つ節点の数が、frd の nodes と同じである |

frd と比べる差を $10^{-4}$ にする理由は、frd が座標を有効数字 6 桁で書くことである。

## メッシュの読み込みの試験の結果

2026-11-24 の結果は、次のとおりである。5 点の全てが成り立った。対象は FreeCAD-WAISO 0.1.0（package.xml の版）である。使ったツールは、FreeCAD 1.1.4、FreeCAD 1.1.4 に付く ccx 2.22、VTK 9.7.2、NumPy 2.5.4 である。

| 点 | 結果 |
|---|---|
| ideal | 10 種の全てで成り立った |
| distorted | 8 個の全てで成り立った。矢じりの形の四角形の mapdl_jacobian_ratio は -100 である |
| inverted | j_min は、立方体で -0.125、正四面体で -16 である。立方体の mapdl_jacobian_ratio は 1 である。全ての点で J が負なので、最大と最小の符号は同じである |
| vtk | 期待した値の全てと一致した |
| ccx の立体 | inp と frd の両方で、nodes が 32、elements が 2（hexa20）である。frd の欄 disp[1] と stress[1] は、32 個の節点に値を持つ |
| ccx のシェル | inp は nodes が 21、elements が 4（quad8）である。frd は nodes が 51、elements が 4（hexa20）である。ccx は、シェルを frd で立体の要素に展開する。そのため、節点の数と要素の種類が違う。frd の欄は、51 個の節点に値を持つ |

## 参照するドキュメント

- [docs/waiso-auth/cad/addon.md](../../../docs/waiso-auth/cad/addon.md)：合否の条件の式
- [../README.md](../README.md)：アドオンの説明書
- [../mesh_reader/README.md](../mesh_reader/README.md)：mesh_reader の説明書。測度の一覧がある

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-24 | 初版。SFA の数と FreeCAD の数を比べる試験を書いた |
| 2026-11-24 | SFA の構文の検査、CAMERA_MODEL_D3 の数、読み戻し（read_back.py）の確かめを足した |
| 2026-11-24 | メッシュの読み込みの試験（run_mesh_test.py、mesh_cases.py、mesh_analysis.py）を足した |
| 2026-11-24 | PMI の検証用のプロパティーの確かめ（pmi_validation.py）と、試験のモデルの平面度を足した |
