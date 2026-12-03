# cad-product-data-pmi の規則の表（PMI の表現と表示、保存したビュー、PMI の検証用のプロパティー）

製品データの規格のうち、PMI（製品と製造の情報。Product and Manufacturing Information）を STEP で表す推奨手順から立てた規則の表である。推奨手順は、CAx-IF（CAx Implementor Forum）が発行した。表の形と記述の規則は [README.md](../README.md) にある。

製品データの規則は、4 個のファイルに分割した。一つの規格の規則は、一つのファイルにある。

- STEP のファイルの構文と形状の品質：[cad-product-data-step.md](cad-product-data-step.md)
- 形状とアセンブリーの検証用のプロパティー：[cad-product-data-gvp.md](cad-product-data-gvp.md)
- PMI の表現と表示、保存したビュー、PMI の検証用のプロパティー：このファイル
- PMI の等価な Unicode 文字列：[cad-product-data-unicode.md](cad-product-data-unicode.md)

## 規格と、規則を立てた範囲

このファイルは、次の 2 本を扱う。版は src/WAISO-harness/data/standards.tsv の版である。

| 規格 | 版 | 規則を立てた範囲 |
|---|---|---|
| CAx-IF PMI 4.1 | 4.1（2024-06-20） | 適用範囲の形状（箇条 2）、寸法記入の規格（箇条 4）、PMI と形状の結び付き（6.1）、表現と表示の結び付き（7.3）、図形による表示（8.1、8.4、9.1、9.2）、保存したビュー（9.4.2）、PMI の検証用のプロパティー（10.1、10.2.1、10.4） |
| CAx-IF Polyline 2.3 | 2.3（2014-10-13） | 規則を立てていない（次の節） |

意味を有する PMI は、寸法、幾何公差、データムを、機械が読み込める実体で有する PMI である。表示の PMI は、人が参照するための線や面で注記を描いた PMI である。対象の成果物は、3D モデルと 2D 図面（AP242）である。2D 図面（AP242）は、3D モデルの STEP AP242 のファイルが有する、表示の PMI と保存したビューである（[WAISO-Auth の cad/formalization.md](../../../waiso-auth/cad/formalization.md)「成果物の形式」）。

## 規則を立てていない範囲

次の範囲には、規則を立てていない。

- CAx-IF Polyline 2.3 の全体。この推奨手順の適用範囲は、AP203 の第 2 版と AP214 の第 3 版のポリラインによる表示である。AP242 のポリラインによる表示は、PMI 4.1 の箇条 2 が扱う。3D モデルは AP242 のファイルである（[cad-product-data-step.md](cad-product-data-step.md) の WS-3）。Polyline 2.3 の規則に相当する AP242 の規則は、PMI 4.1 の 8.1、9.1、9.2 から立てた（WS-26、WS-28、WS-29）。
- テスト drawing-ap242。このテストの 5 種類の指摘は、[cad-drawing.md](cad-drawing.md) の WM-25、WM-26、WM-33 と、[cad-gps-size.md](cad-gps-size.md) の WG-21 が担当する。同じ指摘に二つの規則を適用すると、一つの違反が 2 件の所見になるので、このファイルでは drawing-ap242 を使用しない。
- PMI 4.1 の箇条 5 と箇条 6 の、寸法と公差の種類ごとの実体の名前と修飾子（表 1〜表 15）。
- PMI 4.1 の次の節。
  - 表示のプレースホルダー（7.2）
  - 編集可能なテキスト（7.4）
  - テセレーションによる表示（8.2）
  - アノテーションの部分集合（8.3）
  - スタイル（8.5）
  - クロスハイライト（9.3）
  - 断面ビュー（9.4.3）
- PMI 4.1 の「影響を受ける形状」（10.1.3.1）、保存したビューの検証用のプロパティー（10.2.2）と、アノテーションの形状の検証用のプロパティー（10.2.3）。これらの値を再計算するテストはない。

## 根拠にした資料と水準

2 本とも、CAx-IF が無料で公開した全文を和訳した（docs/md-ref/WAISO-JP/product-data/cax-if-pmi-4-1/ などのディレクトリー）。全文の原文は、原文のユニットとして .work/units/waiso/units.jsonl にある。箇条の番号は、原文の目次で確認した。

規則の列には、根拠の箇条の原文の文を写した。写した文が規定の表現（shall、should、must、will など）を含む規則は、水準を本文にした。写した文が規定の表現を含まない規則（WS-20、WS-24、WS-34、WS-37）は、水準を知識にした（README.md「記述の規則」）。その理由は、節「水準が知識の規則の資料」にある。

## 規則の表

DMIA は、表現と表示を結ぶ実体 draughting_model_item_association である。

| ID | 規格 | 箇条 | 水準 | 範囲 | 対象 | テスト | 規則 | パラメーター | 判定者 | 分野 | 重大 | 件数 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WS-20 | CAx-IF PMI 4.1 | 2 | 知識 | W' | 3D モデル | なし | Definition of PMI data (namely GD&T) as Semantic Representation applied to boundary representation (B-Rep) solid models (precise geometry) | なし | L | CAD | 1 | なし |
| WS-21 | CAx-IF PMI 4.1 | 4 | 本文 | W' | 3D モデル | なし | For the receiving system to create the correct visual representation of the tolerance, the dimensioning standard must be known. | なし | L | CAD | 1 | なし |
| WS-22 | CAx-IF PMI 4.1 | 4 | 本文 | W' | 3D モデル | なし | In addition, an application_context is required when there is geometric dimension and tolerance information present in the physical file. | なし | L | CAD | 0 | なし |
| WS-23 | CAx-IF PMI 4.1 | 6.1 | 本文 | W' | 3D モデル | なし | For a single item, geometric_item_specific_usage will be used to define the shape aspect, as shown in Figure 27 below. | なし | L | CAD | 1 | なし |
| WS-24 | CAx-IF PMI 4.1 | 7.3 | 知識 | W' | 2D 図面（AP242） | なし | The core entity to create these links is draughting_model_item_association (DMIA), with its attributes used in the following way: | なし | L | CAD | 0 | 3 |
| WS-25 | CAx-IF PMI 4.1 | 7.3 | 本文 | W' | 2D 図面（AP242） | なし | However, it shall be ensured that the link between any representation element and associated presentation element is created only once; i.e., the combination of DMIA.definition and DMIA.identified_item is unique. | なし | L | CAD | 0 | 3 |
| WS-26 | CAx-IF PMI 4.1 | 8.1 | 本文 | W' | 2D 図面（AP242） | なし | The starting point for every annotation shall be a draughting_callout. | なし | L | CAD | 0 | 3 |
| WS-27 | CAx-IF PMI 4.1 | 8.4 | 本文 | W' | 2D 図面（AP242） | なし | It is recommended that the name of the geometric_curve_set (for Basic Polylines), the annotation_fill_area (for Filled Polylines) or the tessellated_geometric_set (for Tessellated Presentation) to be included in the STEP file is taken from the list given below. | なし | L | CAD | 0 | 3 |
| WS-28 | CAx-IF PMI 4.1 | 9.1 | 本文 | N | 2D 図面（AP242） | なし | In the case of Polyline Presentation, the three-dimensional cartesian_points defining the polylines shall be located in a plane that is parallel to the definition plane of the annotation_plane. | なし | L | CAD | 0 | 3 |
| WS-29 | CAx-IF PMI 4.1 | 9.2 | 本文 | W' | 2D 図面（AP242） | なし | In order to correctly include all the annotations in the STEP file structure so that they can be easily found and organized later, they will be collected in one draughting_model. Since this draughting_model relates to all annotations in the file, it is called the “global” draughting_model. It references all annotation_planes in the file, which, in turn, include all draughting_callouts in their sets of elements: | なし | L | CAD | 0 | なし |
| WS-30 | CAx-IF PMI 4.1 | 9.4.2 | 本文 | W' | 2D 図面（AP242） | なし | For each collection of elements (geometry and annotations) to be displayed, create a draughting_model with a name representing this collection. The name shall not be empty. | なし | L | CAD | 0 | 3 |
| WS-31 | CAx-IF PMI 4.1 | 9.4.2.6 | 本文 | W' | 2D 図面（AP242） | なし | The projection_point shall be at the origin (0/0/0) of the view_reference_system. | なし | L | CAD | 0 | 3 |
| WS-32 | CAx-IF PMI 4.1 | 9.4.2.6 | 本文 | W' | 2D 図面（AP242） | なし | view_volume.front_plane_clipping and .back_plane_clipping shall be set to .F. (false). | なし | L | CAD | 0 | 3 |
| WS-33 | CAx-IF PMI 4.1 | 10.1.1.2 | 本文 | S | 3D モデル | pmi | The “\<PMI Type>” can be one of the values given in Table 22, corresponding to the number of instances of the respective entity type, or any of its subtypes. | {"kinds": ["number of dimensional locations", "number of dimensional sizes", "number of geometric tolerances", "number of composite tolerances", "number of datums", "number of datum targets"]} | P | CAD | 1 | なし |
| WS-34 | CAx-IF PMI 4.1 | 10.1.3.2 | 知識 | S | 3D モデル | pmi | To ensure completeness of the data, the list of datum references in their correct order is a good validation property: | {"kinds": ["datum references"]} | P | CAD | 1 | なし |
| WS-35 | CAx-IF PMI 4.1 | 10.1.1.2 | 本文 | W' | 3D モデル | なし | Whenever Semantic PMI Representation Validation Properties are included, all values listed in Table 22 shall always be given. | なし | L | CAD | 0 | なし |
| WS-36 | CAx-IF PMI 4.1 | 10.4 | 本文 | W' | 3D モデル | なし | Note: The value of integer_representation_item always must be written as a REAL number, i.e., with trailing decimal point. | なし | L | CAD | 0 | 3 |
| WS-37 | CAx-IF PMI 4.1 | 10.2.1.2 | 知識 | W' | 2D 図面（AP242） | なし | The total number of views for a part is also linked to the respective product in the file. | なし | L | CAD | 0 | なし |

エディターは、STEP のファイルの DATA 節の実体を文字として参照する。WS-28 では、エディターは、cartesian_point の座標と annotation_plane の軸の配置から、平面の上にあるかを計算する。計算できない箇所は「人の確認」にする。その箇所は、人間が、SFA（NIST（米国国立標準技術研究所）の STEP File Analyzer and Viewer）のビューアーで注記を回転して確認する。

## 判定者、重大、件数の理由

判定者は、WAISO-Auth の決定 75 に従い、範囲が S の規則を P に、ほかの規則を L（エディター）にした。

| ID | 判定者の理由 | 重大の理由 | 件数の理由 |
|---|---|---|---|
| WS-20 | PMI が指す面の実体の型は、DATA 節の参照をたどれば判定できる。 | 受け手は、テセレーションした形状に付けた PMI を、形状に適用できない（PMI 4.1 の箇条 2）。 | なし |
| WS-21 | applied_document_reference の実体は、DATA 節の文字として参照できる。 | 規格が分からないと、受け手は独立の原則と包絡の条件のどちらで検査するかを決定できない。 | なし |
| WS-22 | application_context の実体は、DATA 節の文字として参照できる。 | なし | なし |
| WS-23 | shape_aspect から面への参照は、DATA 節の参照をたどれば判定できる。 | PMI が形状に結び付かないと、受け手はどの形体の公差かを決定できず、部品を検査できない。 | なし |
| WS-24 | DMIA の name は、DATA 節の文字として参照できる。 | なし | 名前の違う DMIA が多いと、受け手は表現と表示の結び付きを発見できない。 |
| WS-25 | 組の重なりは、DMIA の属性を列挙すれば分かる。 | なし | 重なった組が多いと、受け手は同じ結び付きを何度も読み込む。 |
| WS-26 | annotation_occurrence を含む draughting_callout は、DATA 節の参照として追跡できる。 | なし | 起点のないアノテーションが多いと、受け手はアノテーションの数を誤る。 |
| WS-27 | 実体の名前は、DATA 節の文字として参照できる。 | なし | 表にない名前が多いと、受け手のモデルツリーで PMI の型が分からない。 |
| WS-28 | 点の座標と平面の軸の配置は、DATA 節の文字として参照できる。点と平面の距離は、座標から計算できる。 | なし | 平面から外れた注記が多いと、受け手のシステムの表示で、注記が判読できない向きになる。 |
| WS-29 | annotation_plane の参照は、DATA 節の参照として追跡できる。 | なし | なし |
| WS-30 | draughting_model の名前は、DATA 節の文字として参照できる。 | なし | 名前のないビューが多いと、受け手はビューを選択できない。 |
| WS-31 | projection_point の座標は、DATA 節の文字として参照できる。 | なし | 原点から外れたカメラが多いと、受け手のビューの向きと拡大率が変わる。 |
| WS-32 | クリッピングの値は、DATA 節の文字として参照できる。 | なし | クリッピングを真（.T.）にしたカメラが多いと、受け手のビューで形状が欠ける。 |
| WS-33 | なし | 数の違いは、意味を有する PMI が欠けたか増えたことを示す。 | なし |
| WS-34 | なし | データムの参照の順が違うと、受け手は部品を違う基準で検査する。 | なし |
| WS-35 | 数の名前は、DATA 節の文字として参照できる。 | なし | なし |
| WS-36 | 値の記述の形式は、DATA 節の文字として参照できる。 | なし | 記述の形式の誤りは、数の検証用のプロパティーの全てに発生しやすい。 |
| WS-37 | 'number of views' の値と camera_model_d3 の数は、DATA 節の文字として参照できる。 | なし | なし |

## パラメーターの値と根拠

### WS-33 の kinds

kinds は、PMI 4.1 の表 22 の integer_representation_item の 6 個の名前である。pmi のテスト（src/WAISO-harness/waiso_for_cad/checks/validation.py）は、名前ごとに、送り手の数と、実体から再計数した数を比べる。テストは、バージョン 4.0.7 より前の名前 'number of datum features' も参照する。10.1.1.2 は、この名前の出力を推奨していない。そのため、WS-33 の kinds には、この名前を含めていない。

### WS-34 の kinds

kinds の 'datum references' は、PMI 4.1 の表 24 の descriptive_representation_item の名前である。pmi のテストは、幾何公差ごとに、送り手の順と、datum_system から再読み込みした順を比べる。

## 水準が知識の規則の資料

水準が知識の 4 規則の資料は、CAx-IF PMI 4.1 の全文の原文である。規則の列に写した文は、次の場所にある。

| 規則 | 規則の列に写した文の場所 | 知識にした理由と、規則が求める内容の場所 |
|---|---|---|
| WS-20 | 箇条 2 の、適用範囲に入る項目の 1 番目 | 適用範囲の項目で、規定の表現を含まない。テセレーションした形状への意味の PMI の適用は、適用範囲の外の項目の 1 番目にある。 |
| WS-24 | 7.3 の表 16 の前の文 | 規定の表現を含まない。DMIA の name の値 'PMI representation to presentation link' は、表 16 にある。 |
| WS-34 | 10.1.3.2 の 1 番目の文 | 規定の表現を含まない。プロパティーの名前と値の形は、表 24 にある。 |
| WS-37 | 10.2.1.2 の 1 番目の文 | 規定の表現を含まない。プロパティーの名前 'number of views' は、10.2.1.2 の表と 10.4 にある。 |

## 水準を見直す条件

このファイルの規則の資料は、全文の原文で、購入する本文はない。水準が知識の 4 規則は、表 16、表 24、10.2.1.2 の表の値を要求として扱うかの決定に従って、水準を見直す。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 記録なし | 最初の版。日付ごとの変更の記録はない |
| 2026-11-30 | 規則の列を、根拠の箇条の原文の文にした（WAISO-Auth の決定 76）。WS-23、WS-26、WS-28、WS-30、WS-36 の箇条を、写した文の箇条にした。写した文が規定の表現を含まない WS-20、WS-24、WS-34、WS-37 の水準を知識にした。WS-28 の判定者を、WAISO-Auth の決定 75 に従い、H から L にした。節「水準が知識の規則の資料」を追加した。禁止の語を規定の語にした |
