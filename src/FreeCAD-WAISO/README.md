# FreeCAD-WAISO：FreeCAD のアドオンの説明書

## 範囲

FreeCAD-WAISO は、FreeCAD のアドオンである。アドオンは、次の 3 種類のものを、FreeCAD のドキュメントに足す。

- PMI（製品と製造の情報。Product and Manufacturing Information）：寸法、幾何公差、データム
- 保存したビュー
- GVP（形状の検証用のプロパティー。Geometric Validation Properties）：立体の体積、表面積、重心

PMI と保存したビューはオブジェクトとして、GVP は立体のプロパティーとして足す。

アドオンは、これらを OCCT（Open CASCADE Technology）の XCAF（Extended Common Application Framework）に書く。そして、STEP（Standard for the Exchange of Product model data。ISO 10303）の AP242（応用規格 242。ISO 10303-242）で書き出す。OCCT 7.8.1 は、保存したビューを STEP に書かない。2026-11-24 に GitHub で確かめた OCCT のユーザーガイドにも、同じことが書いてある。そのため、アドオンは、OCCT が書いた STEP のファイルに、保存したビューの実体を足す（「書き出せる範囲」の節）。

アドオンは、AP242 で書き出すとき、PMI の検証用のプロパティーも書く。PMI の検証用のプロパティーは、PMI とビューの数と、幾何公差ごとのデータムの参照の並びである（「PMI の検証用のプロパティー」の節）。

アドオンは、メッシュと結果のファイルも読む（「メッシュと結果の読み込み」の節）。

アドオンの入力と出力の型の式は、[docs/waiso-auth/cad/addon.md](../../docs/waiso-auth/cad/addon.md) にある。

## 必要なもの

| もの | 版 | 理由 |
|---|---|---|
| FreeCAD | 1.1.4 | FreeCAD 1.1.4 は OCCT 7.8.1 を使う |
| uv | 0.5 以降 | FreeCAD の外の Python を、一時的な環境で起動する |
| インターネットへの接続 | 初回だけ | uv が PyPI（Python Package Index）から cadquery-ocp 7.8.1.1.post1（約 50 MB）を取る。mesh_reader では、vtk 9.7.2（約 80 MB）と numpy 2.5.4 も取る |

FreeCAD 1.1.4 の Python には、OCCT の XCAF のバインディングがない。そのため、アドオンは STEP の書き出しを 2 段に分ける。

1. FreeCAD の中で、立体を BREP（境界表現。Boundary Representation。OCCT の形状のファイル）のファイルに書く。PMI とビューと GVP は、JSON（JavaScript Object Notation）のファイルに書く。
2. FreeCAD の外の Python（3.12）で、cadquery-ocp 7.8.1.1.post1 を使い、XCAF のドキュメントを組んで STEP を書く。

uv は、2 段目の環境をユーザーのキャッシュに置く。FreeCAD のインストール先とリポジトリーには、ファイルを置かない。

## 入れ方

アドオンは、FreeCAD のユーザーの Mod ディレクトリー（`FreeCAD.getUserAppDataDir()` の下の Mod）に入れる。FreeCAD のインストール先のファイルは変えない。ほかの端末にも、同じ手順で入れられる。

1. FreeCAD を閉じる。
2. このディレクトリーで、次のコマンドを実行する。

   ```
   python install.py --freecad-cmd D:/Programs/FreeCAD/bin/FreeCADCmd.exe
   ```

   install.py は、FreeCADCmd にユーザーの Mod ディレクトリーを聞き、そこに FreeCAD-WAISO を写す。前に入れたものがあれば、消してから写す。
3. FreeCAD を起動する。ワークベンチの一覧に WAISO が出る。

FreeCADCmd のない端末に入れるときと、Mod ディレクトリーを自分で決めるときは、`--target` で Mod ディレクトリーを直接指定する。

```
python install.py --target C:/Users/<ユーザー>/AppData/Roaming/FreeCAD/v1-1/Mod
```

## 使い方

### GUI（グラフィカルユーザーインターフェース）

ワークベンチ WAISO を選ぶ。メニュー WAISO とツールバーに、次のコマンドがある。

| コマンド | すること |
|---|---|
| 寸法を足す | 選んだ面か辺に寸法を足す。2 個を選ぶと、位置の寸法にできる |
| 幾何公差を足す | 選んだ面か辺に幾何公差を足す |
| データムを足す | 選んだ面か辺をデータムにする |
| ビューを保存する | 今の 3D ビューのカメラを、保存したビューにする |
| GVP を計算する | 最終の結果である立体について、GVP を計算してプロパティーに書く |
| STEP AP242 で書き出す | 立体、PMI、GVP、保存したビューを STEP AP242 で書き出す |

「ファイル」→「エクスポート」の形式の一覧にも、「STEP AP242 with PMI and GVP」が出る。

### Python、FreeCADCmd、freecad-mcp

関数は `freecad_waiso.api` にある。freecad-mcp の execute_code と FreeCADCmd から、同じ形で呼べる。長さの単位は mm、角度の単位は ° である。

```python
import FreeCAD
import freecad_waiso.api as waiso

document = FreeCAD.ActiveDocument
part = document.getObject("BoxWithHole")
datum = waiso.add_datum(document, [(part, "Face5")], "A")
size = waiso.add_dimension(document, [(part, "Face7")], "diameter", 10.0, tolerance_class="H7")
location = waiso.add_dimension(document, [(part, "Face1")], "length", 30.0,
                               second_references=[(part, "Face7")],
                               upper_deviation=0.1, lower_deviation=-0.1)
tolerance = waiso.add_geometric_tolerance(document, [(part, "Face7")], "perpendicularity", 0.05,
                                          ["A"], diameter_zone=True)
waiso.add_saved_view(document, position=(30, 20, 100), direction=(0, 0, -1), up=(0, 1, 0),
                     pmi_objects=[datum, size, location, tolerance], window=(80, 60))
result = waiso.export_ap242(document, "C:/work/part.step")
```

`export_ap242` は、xcaf_writer の結果を辞書で返す。辞書のキーは、次のとおりである。

| キー | 値 |
|---|---|
| step | 書いた STEP のパス |
| xcaf | XCAF に足した立体、寸法、幾何公差、データム、ビュー、GVP の数 |
| fixes | xcaf_writer/model_fixes.py が、書く前のモデルで直した実体の数 |
| patches | xcaf_writer/part21_patch.py が書いた後のファイルで直した実体の数と、足した実体の数。足した実体は、保存したビューと、部品と幾何公差に付けた PMI の検証用のプロパティーである |
| file | 書いた STEP の FILE_SCHEMA と、実体の型ごとの数 |

### メッシュと結果のファイル

アドオンのルートで、次のコマンドを実行する。結果の JSON は、標準出力の最後の行に出る。JSON の形は、[mesh_reader/README.md](mesh_reader/README.md) の「結果の JSON」の節にある。

```
python -m mesh_reader <ファイルのパス> --freecad-cmd D:/Programs/FreeCAD/bin/FreeCADCmd.exe
```

## PMI のプロパティーと STEP の実体

| PMI の型 | プロパティー |
|---|---|
| 全て | References（指す面と辺）、AnnotationOrigin、AnnotationNormal、AnnotationXDirection（注記の平面）、TextPosition（注記の位置） |
| 寸法 | DimensionKind（length、diameter、radius、angle）、SecondReferences、NominalValue、UpperDeviation、LowerDeviation、ToleranceClass |
| 幾何公差 | Characteristic（ISO 1101 の幾何特性）、ToleranceValue、DiameterZone、DatumReferences |
| データム | DatumLetter |

寸法の型は、次の規則で STEP の実体になる。

| SecondReferences | DimensionKind | STEP の実体 |
|---|---|---|
| 空 | length（面）、length（辺）、diameter、radius、angle | DIMENSIONAL_SIZE（thickness、curve length、diameter、radius、angular） |
| 空でない | length、angle | DIMENSIONAL_LOCATION（linear distance、angular） |

GVP は、書き出すたびに、そのときの Shape から計算し直す。値は、立体のプロパティー GvpVolume、GvpArea、GvpCentroid に残る。

## 書き出せる範囲

アドオンが STEP に書ける範囲は、次のとおりである。

| 項目 | 状態 |
|---|---|
| 意味を持つ PMI（DIMENSIONAL_SIZE、DIMENSIONAL_LOCATION、幾何公差の型、DATUM） | 書ける |
| 表示の PMI（注記の平面、引出線） | 書ける。文字の形は書かない |
| GVP（体積、表面積、重心） | 書ける |
| 保存したビュー | 書ける。OCCT が書いた後のファイルに、xcaf_writer/part21_patch.py が実体を足す（「保存したビューの実体」の節） |
| PMI の検証用のプロパティー（部品ごとの PMI とビューの数、幾何公差ごとのデータムの参照の並び） | 書ける。OCCT が書いた後のファイルに、xcaf_writer/pmi_validation.py が実体を足す（「PMI の検証用のプロパティー」の節） |
| ほかの PMI の検証用のプロパティー（影響を受ける形状、等価な Unicode 文字列、保存したビューごとの値、注記の形状ごとの値など） | 書かない |
| 公差クラス IT0 と IT1 | 書けない。理由を、xcaf_writer/dimtol.py のコメント（MIN_WRITABLE_GRADE の前）に書いた |

### 保存したビューの実体

OCCT のユーザーガイドに、「Saved Views are not exported by OCCT.」とある。ユーザーガイドは、GitHub のリポジトリー Open-Cascade-SAS/OCCT にあるファイル dox/user_guides/step/step.md である。OCCT 7.8.1 の STEPCAFControl_Writer も、XCAF のビュー（XCAFView_Object）を STEP に書かない。そのため、xcaf_writer は、STEPCAFControl_Writer が書いたファイルのテキストに、ビューごとに次の実体を足す。実体の形は、PMI の推奨手順（版 4.1）の 9.4 節による。推奨手順は、CAx-IF（CAx Implementor Forum）が出した。実体の番号は、ファイルにある最大の番号の次から付ける。

| 実体 | 推奨手順の節 | 中身 |
|---|---|---|
| CAMERA_MODEL_D3 | 9.4.2.6 | 名前は、ビューの名前（FreeCAD の Label）である |
| AXIS2_PLACEMENT_3D、CARTESIAN_POINT、DIRECTION | 9.4.2.6 | カメラの座標系。原点はカメラの位置、z 軸は見る向き、y 軸は上の向きである |
| VIEW_VOLUME | 9.4.2.6 | 投影の種類、投影の点（カメラの座標系の原点）、ビューの平面までの距離。前と後ろの平面では切らない |
| PLANAR_BOX | 9.4.2.6 | ビューの窓の幅と高さ。窓の中心を (0, 0) に置く |
| REPRESENTATION_MAP、MAPPED_ITEM | 9.4.2.1 | ビューに出す立体の形状の表現。写像は恒等の変換である |
| STYLED_ITEM、PRESENTATION_STYLE_ASSIGNMENT（NULL_STYLE） | 9.4.2.1 | 立体を、立体の色で出す |
| DRAUGHTING_MODEL | 9.4.2、9.4.2.5 | ビューの中身。カメラ、立体、ビューに出す PMI の DRAUGHTING_CALLOUT を持つ。表現の文脈（GEOMETRIC_REPRESENTATION_CONTEXT）は、立体の形状の表現の文脈と同じである |
| MECHANICAL_DESIGN_AND_DRAUGHTING_RELATIONSHIP | 9.4.4 | ビューの DRAUGHTING_MODEL（rep_1）と、全体の DRAUGHTING_MODEL（rep_2）を結ぶ |

VIEW_VOLUME の view_plane_distance は、見る向きに測った、カメラから立体の中心までの距離である。立体の中心は、ビューに出す立体を囲むバウンディングボックスの中心である。推奨手順では、view_plane_distance は、カメラの位置から、カメラが見る点までの距離である。FreeCAD のビューは、見る点を持たない。そのため、xcaf_writer は、立体の中心を見る点にする。

推奨手順の MODEL_GEOMETRIC_VIEW は、足さない。理由は、ファイルのスキーマに、この実体がないことである。MODEL_GEOMETRIC_VIEW は、AP242 の第 2 版で入った。一方、OCCT 7.8.1 が書く FILE_SCHEMA は、AP242 の第 1 版である。ビューの名前は、CAMERA_MODEL_D3 に書く。推奨手順 9.4.2 節は、MODEL_GEOMETRIC_VIEW がないとき、ビューの名前を CAMERA_MODEL_D3 から読むことを求めるからである。

OCCT のユーザーガイドの同じファイルによると、OCCT は、ビューを読む処理を、推奨手順の 9.4.1〜9.4.4 節に従って作った。

### PMI の検証用のプロパティー

OCCT 7.8.1 の STEPCAFControl_Writer は、PMI の検証用のプロパティーを書かない。そのため、xcaf_writer/pmi_validation.py が、STEPCAFControl_Writer が書いたファイルのテキストに、その実体を足す。実体の形は、CAx-IF の PMI の推奨手順（版 4.1）の 10 章による。

値は、STEP の実体でなく、FreeCAD のドキュメントの PMI とビューから数える。受け手は、この値を、STEP の実体から数え直した値と比べる。式は [docs/waiso-auth/cad/addon.md](../../docs/waiso-auth/cad/addon.md) の「PMI の検証用のプロパティー」の節にある。

部品ごとの検証用のプロパティーは、立体を表す PRODUCT_DEFINITION_SHAPE に付ける。PMI は、最初の参照が指す立体の部品に数える。プロパティーは、次の 9 個の INTEGER_REPRESENTATION_ITEM である。

- 10.1.1.1 節の number of semantic pmi elements
- 10.1.1.2 節の表 22 の 6 個の数。アドオンは複合公差とデータムターゲットを作らないので、その 2 個の数は 0 である。10.1.1.2 節の注（note）は、0 の数も書くことを求める
- 10.2.1.1 節の number of annotations と、10.2.1.2 節の表 28 の number of views

値は、末尾に小数点を付けて書く（例：`5.`）。推奨手順 10.1 節の注（note）が、この書き方を求めるからである。9 個の値は、推奨手順 10.3 節に従い、1 個の PROPERTY_DEFINITION（名前 'pmi validation property'）と 1 個の REPRESENTATION（名前は空）にまとめる。

幾何公差の水準の検証用のプロパティーは、幾何公差の実体に付ける。名前は 'datum references' で、値は DESCRIPTIVE_REPRESENTATION_ITEM の文字列である（推奨手順 10.1.3.2 節の表 24）。値は、DatumReferences の文字を順にコンマでつないだ文字列（例：'A,B,C'）である。データムを参照しない幾何公差では、値は 'none' である。xcaf_writer は、DRAUGHTING_MODEL_ITEM_ASSOCIATION をたどって、幾何公差の実体を探す。DRAUGHTING_MODEL_ITEM_ASSOCIATION は、幾何公差の実体と DRAUGHTING_CALLOUT を結ぶ。xcaf_writer は、DRAUGHTING_CALLOUT に、PMI のオブジェクトが FreeCAD で持つ Name を付ける。

推奨手順 10.1.2.2 節によると、AP242 の第 1 版は、幾何公差に検証用のプロパティーを付けることに対応しない。一方、OCCT 7.8.1 が書く FILE_SCHEMA は、AP242 の第 1 版である。それでも、xcaf_writer は、'datum references' を幾何公差に付ける。理由は、次の 2 点である。

- 推奨手順 10.1.3.2 節は、この値を幾何公差ごとに書くことを推奨する。
- SFA（NIST（米国国立標準技術研究所）の STEP File Analyzer and Viewer）5.54 の構文の検査は、試験のモデルのこの実体について、誤りと警告を 1 件も出さなかった（[tests/README.md](tests/README.md)）。

## アドオンが直す OCCT 7.8.1 の誤り

OCCT 7.8.1 は、次の表の誤りを持つ STEP を作る。xcaf_writer は、表の全ての誤りを直す。表の SFA の版は、5.54 である。

| 誤り | SFA 5.54 の指摘 | 直す段 |
|---|---|---|
| 寸法の許容差を表す値に、型の名前がない | error | ファイルに書く前のモデル（model_fixes.py） |
| 表示の PMI の名前が空 | error | ファイルに書く前のモデル（model_fixes.py） |
| 円筒の公差域（DiameterZone）に、属性 orientation のない RUNOUT_ZONE_DEFINITION を書く | error 1 件 | 書いた後のファイル（part21_patch.py） |
| データムを参照する幾何公差を、型を並べた複合の実体（外部の写像）で書く | warning 1 件 | 書いた後のファイル（part21_patch.py） |

表の下の 2 行の誤りを、書いた後のファイルで直す理由は、[xcaf_writer/README.md](xcaf_writer/README.md) にある。

### 属性 orientation のない RUNOUT_ZONE_DEFINITION の直し方

推奨手順 6.9.2 節の図 51 は、RUNOUT_ZONE_DEFINITION を振れ公差（RUNOUT_TOLERANCE）だけに使い、属性 orientation に RUNOUT_ZONE_ORIENTATION を入れる。円筒の公差域は、TOLERANCE_ZONE と TOLERANCE_ZONE_FORM で表す。そのため、part21_patch.py は、次のように直す。

- 振れ公差（CIRCULAR_RUNOUT_TOLERANCE、TOTAL_RUNOUT_TOLERANCE）では、OCCT が書いた RUNOUT_ZONE_ORIENTATION を、orientation に入れる。
- ほかの幾何公差では、RUNOUT_ZONE_DEFINITION を消す。RUNOUT_ZONE_DEFINITION だけが参照していた RUNOUT_ZONE_ORIENTATION も消す。その角度の値は、ほかの実体が参照しないときに消す。TOLERANCE_ZONE_FORM の 'cylindrical or circular' は残る。

### 幾何公差の外部の写像を内部の写像にする直し方

ISO 10303-21 の内部の写像は、実体を 1 個の型の名前と全ての属性で書く形である。外部の写像は、型ごとに、型の名前と属性を括弧の中に並べる形である。推奨手順 6.9.7 節は、データムを参照する幾何公差を、GEOMETRIC_TOLERANCE と GEOMETRIC_TOLERANCE_WITH_DATUM_REFERENCE を並べた複合の実体で示す。節の例の POSITION_TOLERANCE は、GEOMETRIC_TOLERANCE の下位の型で、修飾子も持つ。そのため、例の実体は、複合の実体で書く必要がある。一方、PERPENDICULARITY_TOLERANCE を含む 8 個の型は、GEOMETRIC_TOLERANCE_WITH_DATUM_REFERENCE の下位の型である。例えば、PERPENDICULARITY_TOLERANCE の実体は、次の 3 個の型を持つ。

- GEOMETRIC_TOLERANCE
- GEOMETRIC_TOLERANCE_WITH_DATUM_REFERENCE
- PERPENDICULARITY_TOLERANCE

この 3 個の型は、末端の型 PERPENDICULARITY_TOLERANCE の 1 個で表せる。ISO 10303-21 は、末端の型が 1 個の実体を内部の写像で書くことを求める。SFA 5.54 も、外部の写像に警告を出す。そのため、part21_patch.py は、推奨手順と同じ実体を、内部の写像で書き直す（例：`PERPENDICULARITY_TOLERANCE('','',#512,#513,(#511))`）。2 個以上の末端の型から成る実体（例：修飾子を持つ幾何公差）は、複合の実体のまま残す。

## メッシュと結果の読み込み

mesh_reader は、CalculiX の inp と frd、VTK（Visualization Toolkit）の vtk と vtu を読む。そして、次のものを JSON で返す。

- 節点の数と要素の数
- 結果の欄ごとに、値を持つ節点の数
- 要素の種類と測度の組ごとに、測度の最小と最大

ハーネスの waiso_for_cad は、この JSON から、検査 mesh-count と mesh-quality の所見を作る。mesh_reader を動かすコマンドは、「使い方」の節の「メッシュと結果のファイル」にある。

| 段 | 動く Python | 使う実装 |
|---|---|---|
| inp と frd を読む | FreeCADCmd | FreeCAD 1.1.4 の feminout（importInpMesh.read_inp、importCcxFrdResults.read_frd_result） |
| vtk と vtu を読み、測度を計算する | uv の一時的な環境（Python 3.12） | VTK 9.7.2（ファイルの読み込みと、vtkMeshQuality による Verdict の測度。Verdict は、要素の品質の測度のライブラリーである）、NumPy 2.5.4 |

Verdict にない測度は、mesh_reader が計算する。その測度は、MAPDL（Ansys Mechanical APDL。APDL は Ansys Parametric Design Language）の測度と j_min である。j_min は、ヤコビアンの最小である。ヤコビアンは、ccx（CalculiX CrunchiX）が使う積分点で求める。[mesh_reader/README.md](mesh_reader/README.md) には、次のものがある。

- JSON の形
- 族ごとの測度
- MAPDL の本文から決まらない点の扱い

uv は、初回に vtk（約 80 MB）を PyPI から取る。2 回目からはキャッシュを使う。

## 試験

試験は、STEP の書き出しの試験と、メッシュの読み込みの試験の 2 個である。2 個の試験の手順、合否の条件、結果は、[tests/README.md](tests/README.md) にある。

## 困ったとき

| 症状 | 原因と対処 |
|---|---|
| 「uv が見付からない」と出る | PATH に uv がない。uv を入れるか、環境変数 WAISO_UV に uv.exe のパスを書く |
| 初回の書き出しが長い | uv が cadquery-ocp を取っている。2 回目からはキャッシュを使う |
| 「xcaf_writer が失敗した」と出る | ダイアログか例外の文に、外の Python の標準エラーが出る。インターネットに接続できるかと、uv のキャッシュの容量を確かめる |
| ワークベンチ WAISO が出ない | Mod の下に FreeCAD-WAISO があるかを確かめる。install.py の出力に、写した先が出る |
| 「立体に入れていない」と出る | PMI かビューが、書き出さない立体を指している。書き出す立体を `export_ap242` の solid_objects に入れる |
| 開いたドキュメントの PMI に値がない | アドオンを入れていない端末で開いた。FreeCAD は、PMI のオブジェクトを開くとき、アドオンのモジュールを読んでプロキシーを作る。アドオンを入れてから、ドキュメントを開き直す |

## ディレクトリーの中身

| 名前 | 中身 |
|---|---|
| package.xml | FreeCAD のアドオンの定義 |
| Init.py | 書き出しの形式の登録。FreeCAD が起動するときに実行する |
| InitGui.py | ワークベンチ WAISO の登録。GUI で起動するときに実行する |
| install.py | 入れ方のスクリプト |
| freecad_waiso/ | FreeCAD の中で動く部分 |
| xcaf_writer/ | FreeCAD の外の Python で動く部分。XCAF を組み、STEP を書く。書いた STEP に、保存したビューと PMI の検証用のプロパティーを足す |
| mesh_reader/ | メッシュと結果のファイルを読み、要素の品質の測度を計算する部分 |
| tests/ | 試験のスクリプト。install.py は、このディレクトリーを写さない |

分け方：FreeCAD の中で動くコードと、外の Python で動くコードを、ディレクトリーで分ける。外の Python で動くコードは、addon.md の部分ごとに分ける。xcaf_writer/ は AP242 の書き出しに、mesh_reader/ はメッシュと結果の読み込みに当たる。外のコードが FreeCAD の中のコードから読むのは、次の 2 個のモジュールである。どちらも FreeCAD を import しない。

- xcaf_writer は、freecad_waiso/pmi/vocabulary.py から PMI の値の一覧を読む。
- tests/run_test.py と mesh_reader/runner.py は、freecad_waiso/export/runner.py から uv の起動の設定を読む。

## 参照するドキュメント

- [docs/waiso-auth/cad/addon.md](../../docs/waiso-auth/cad/addon.md)：アドオンの入力と出力の型の式
- [xcaf_writer/README.md](xcaf_writer/README.md)：STEP を書く部分の説明書
- [mesh_reader/README.md](mesh_reader/README.md)：メッシュと結果を読む部分の説明書
- [tests/README.md](tests/README.md)：試験の手順と合否の条件
- CAx-IF の PMI の推奨手順（版 4.1）：docs/sources/standards/mechanical/product-data/caxif-2024-pmi-v41-ap242.txt
- OCCT のユーザーガイド：GitHub のリポジトリー Open-Cascade-SAS/OCCT の dox/user_guides/step/step.md

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-24 | 初版。PMI、保存したビュー、GVP のオブジェクトと、STEP AP242 の書き出しを書いた |
| 2026-11-24 | 保存したビューの実体を STEP に足す段と、OCCT 7.8.1 の 2 件の誤りの直し方を足した。試験の結果を足した |
| 2026-11-24 | メッシュと結果の読み込み（mesh_reader）と、その試験を足した |
| 2026-11-24 | PMI の検証用のプロパティー（CAx-IF の PMI の推奨手順 4.1 の 10 章）の書き出しと、その試験を足した |
