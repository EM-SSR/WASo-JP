# CAD モデルの検査：出典の記録

[cad-model-checking.md](../cad-model-checking.md) に記載した数値と主張の出典である。公式ページは 2026-11-23 に確認した。

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| SASIG PDQ Guidelines V2.1 は 2006 年 9 月に ISO/PAS 26183 として発行された | [JIPDEC 報告書（平成 21 年 3 月）](https://www.jipdec.or.jp/archives/publications/J0004276) | 2.1 節 | 「2006 年 9 月に ISO/PAS 26183 として発行されていた」 |
| ISO 10303-59 は 2008 年 10 月に発行された | 同上 | 1.2 節 | 「2008 年 10 月に ISO 10303-59（Quality of product shape data：通称 PDQ-S）として IS（International Standard）が発行された」 |
| V3.0 は V2.1 の形状の節（3.1 節）を削除し、10303-59 を参照する | 同上 | 2.2 節 | 「SASIG PDQ Guidelines V2.1 の形状に関する規定部分（3.1 節）の内容を削除し、10303-59 を参照するように指示する V3.0 を作成して運用する」 |
| JAMA と JAPIA は V4.1 を改訂した V5.0 を作成した | 同上 | 2.3 節 | 「V4.1 の形状に関する規定部分を 10303-59 に合わせて改訂した V5.0 を作成し」 |
| SASIG PDQ は自然言語で記載され、ツールごとに判定が異なった | 同上 | 1.1 節 | 「各社が開発した PDQ チェックツールによって、実際の判断結果が異なるという問題がある」 |
| 基準ごとに検査のアルゴリズムの外部仕様を規定し、アルゴリズムそのものは規定しない | 同上 | 付録 3 の 1 章 | 「PDQ-S はアルゴリズムの詳細に立ち入ることなく、望ましい品質検査アルゴリズムの外部仕様を規定している」 |
| SASIG はコードで要素の型ごとに分類し、PDQ-S は不具合の性質で分類する | 同上 | 付録 3 の 3.10 節 | 「PDQ-S は、不正確データ（erroneous data）、不都合データ（inappropriate data）など、品質不良の性質に基づいて分類している」 |
| SASIG のコードと PDQ-S の基準の対応 | 同上 | 付録 3 の付表 3-1 | G-CU-TI：short_length_curve、short_length_curve_segment など |
| 付録 5 の比較表に 64 と 86 の値がある | 同上 | 付録 5、53 ページ | 「Target ... 64 ... 86」（行名の一部は文字化けで参照できない） |
| 2009 年の Part 59 の価格は 286 CHF | 同上 | 付録 6、第 4 回議事録 | 「ISO の価格は 286 スイスフラン(約 25,000 円)である」 |
| 検査の結果のスキーマは、不具合の要素と程度を表せる | 同上 | 付録 3 の 2.2 節 | 「どの種の品質不良が存在し、それはどの程度致命的かが、その品質不良が発見された形状要素と共に表現可能である」 |
| `shape_data_quality_criterion` の下位型は 112 個、末端は 86 個 | [STEP Tools の AP242 のエンティティー](https://steptools.com/stds/stp_aim/html/t_shape_data_quality_criterion.html) | Subtypes の一覧と、各ページの「No subtypes」 | 112 ページを取得し、「No subtypes」の 86 個を計数した |
| `erroneous_data` の末端は 17 個で、全て論理の判定 | 同上（[erroneous_data](https://steptools.com/stds/stp_aim/html/t_erroneous_data.html)） | 各ページの assessment_specification | `shape_data_quality_assessment_by_logical_test` |
| 論理の判定は 30 個、数値の判定は 56 個 | 同上 | 同上 | `by_logical_test` 30、`by_numerical_test` 56 |
| 最大値 21、下限 33、範囲 2 | 同上 | 各ページの WR1 | `SHAPE_DATA_QUALITY_UPPER_VALUE_LIMIT`、`LOWER_VALUE_LIMIT`、`VALUE_RANGE` |
| 測定する量の内訳（長さ 22、数 13、角度 7 など） | 同上 | 各ページの wr2 | `validate_measured_data_type ( SELF , 'STEP_MERGED_AP_SCHEMA.LENGTH_MEASURE' )` など |
| `short_length_edge` は `edge_curve` の長さで、最大値のしきい値 | [short_length_edge](https://steptools.com/stds/stp_aim/html/t_short_length_edge.html) | WR1、wr2、wr3 | `SHAPE_DATA_QUALITY_UPPER_VALUE_LIMIT`、`LENGTH_MEASURE`、`EDGE_CURVE` |
| 最大値は `maximum`、下限は `minimum` の名前を有する | [shape_data_quality_upper_value_limit](https://steptools.com/stds/stp_aim/html/t_shape_data_quality_upper_value_limit.html) | WR1 | 「qualifiers [ 1 ] . name = 'maximum'」 |
| ISO 10303-59:2022 は 4 版で、5 版は DIS の段階 | [ISO 10303-59:2022](https://www.iso.org/standard/84678.html) | 検索の結果の要旨（公式ページは 403） | 「ISO/DIS 10303-59 ... will replace ISO 10303-59:2022」 |
| 範囲に測定のアルゴリズムと外観の品質が入らない | 同上 | 同上 | 「does not cover measurement algorithms ... aesthetic quality」 |
| Creo の既定値と VDA 4955 のコードの対応 | [Creo GeomIntegrityCHECK の設定（11.0）](https://support.ptc.com/help/creo/creo_pma/r11.0/usascii/model_analysis/modelcheck/GeomIntegrityCHECK_Configuration_Options_and_The.html) | 表 | M1_TINY_ELMNT 0.020 mm、SU8_TINY_SEG_EDGE 0.200 mm、SU9_TINY_CURV_RAD 0.500 mm、M4_POLYN_DEG 11、F15_SURF_DIST 0.020、F17_NUM_SEG 2、T18_NUM_FACE 3 |
| SASIG PDQ は GALIA で 520 ユーロ | [GALIA](https://www.galia.com/en/product-category/standardsen/engineering/product-data-exchange/digital-product-data-quality) | 製品の一覧 | 「PDQ2_V3R0_en」「520,00€ excl. tax」 |
| GVP の今の版は 4.6（2023-04-21） | [CAx-IF の推奨手順の一覧](https://www.mbx-if.org/home/cax/recpractices/) | AP242 MIM Part 21 の表 | Geometric and Assembly Validation Properties 4.6 |
| 送り手が値を記載し、受け手が再計算して比べる | [CAx-IF GVP 4.6](https://www.mbx-if.org/home/wp-content/uploads/2024/05/rec_prac_gvp_v46.pdf) | 4.1 節 | 「If they are within an agreed tolerance, the exchange is deemed to be valid.」 |
| 相互試験のしきい値（1 %、10 %、1 mm、5 mm、0.1 %、1 %） | 同上 | 4.13.1 節 | 「"green" result: less than 1% deviation」など |
| モデルの大きさは空間対角線、20 mm 未満は絶対の値 | 同上 | 4.13.1 節 | 「Parts with a space diagonal below 20 mm must be checked with the absolute value」 |
| 産業の例のしきい値 | 同上 | 4.13.3 節、図 13 | Solid Volume 0.5%、Solid Centroid 0.02 mm + 0.1% ratio for size > 20 mm、Assembly Structure Notional Solid 0.0001 mm / 0.05 mm |
| COPS の鋭い辺は 1.0 度 | 同上 | 6.2 節 | 「a 1.0 degree limit seems to be practical」 |
| 現行の PMI の推奨手順は版 4.1（2024-06-20） | [CAx-IF PMI 4.1](https://www.mbx-if.org/home/wp-content/uploads/2024/06/rec_pracs_pmi_v41.pdf) | 表紙 | 「Version 4.1, 20 June 2024 Status: Release」 |
| 意味を有する表現は AP242 だけが有する | 同上 | 1 章 | 「In STEP, Semantic Representation of PMI data as described in this document is supported by AP242 only.」 |
| 表示は AP203 の 2 版、AP214 の 3 版、AP242 が有する | 同上 | 1 章 | 「supported by a range of APs including AP203 Ed.2, AP214 Ed.3 and all editions of AP242」 |
| 意味を有する PMI は厳密な形状に使用し、テセレーションに関連付けない | [CAx-IF PMI 4.0.4](https://www.mbx-if.org/home/wp-content/uploads/2024/06/rec_pracs_pmi_v404.pdf) | 3 章 | 「It is not intended to be associated with tessellated geometry.」 |
| PMI の検証用のプロパティーの一覧 | 同上、PMI 4.1 の目次 | 10.1、10.2 節 | affected geometry、datum references、equivalent unicode string、number of linked PMI presentation elements |
| 円柱が半円柱に分かれる例 | PMI 4.0.4 | 10.1.3.1 節 | 「the most popular example being a cylinder becoming split into two half-cylinders」 |
| ISO 10303-242 の 4 版は SIS が 2025-08-25 に承認 | [SIS](https://www.sis.se/en/produkter/manufacturing-engineering/industrial-automation-systems/industrial-process-measurement-and-control/ss-iso-10303-2422025/) | 製品の情報 | Edition 4、Approval date 8/25/2025、「(ISO 10303-242:2024, IDT)」 |
| 検証は元のモデルの品質の検査、妥当性確認は派生のモデルとの比較 | [NIST GCR 15-998](https://nvlpubs.nist.gov/nistpubs/gcr/2015/NIST.GCR.15-998.pdf) | 1.2 節 | 「the process of determining whether the data in a derivative model is equivalent to the native CAD model should be called validation」 |
| CADIQ 8.0 で比べた | 同上 | 2.4 節 | 「The CAD validation software CADIQ 8.0 [35] was used」 |
| 誤りのない変換は一つもなかった | 同上 | 3.1 節 | 「There were no translations without significant differences.」 |
| 注記、座標系、ビュー、プロパティーの割合 | 同上 | 4 章 | 「STEP achieved 76% representation, but only 39% presentation.」など |
| 無視できる差と、計数した差 | 同上 | 1.4 節 | 「Annotation color was not considered negligible」 |
| テストケースは ASME Y14.5-1994 と Y14.41-2003 | 同上 | 2.1 節 | 「Y14.5-1994 [28] and 3D models Y14.41-2003 [29]」 |
| 全ての CAD が座標系の構造を表現できなかった | [NIST GCR 15-997](https://nvlpubs.nist.gov/nistpubs/gcr/2015/NIST.GCR.15-997.pdf) | 3 章 | 「all CAD systems failed to represent the expected structure of the specified coordinate systems」 |
| テストケースの数と年、CAx-IF での利用 | [NIST の配布ページ](https://www.nist.gov/el/systems-integration-division-73400/mbe-pmi-validation-and-conformance-testing/download-free-cad) | 本文 | 「These test cases are used by the CAx-IF to test implementations of STEP AP242 in CAD software.」 |
| OCCT の最新は 8.0.2（2026-11-22）、LGPL-2.1 | [OCCT](https://github.com/Open-Cascade-SAS/OCCT) | GitHub の releases と license | tag_name V8_0_2、spdx_id LGPL-2.1 |
| OCCT の例外 | [OCCT_LGPL_EXCEPTION.txt](https://github.com/Open-Cascade-SAS/OCCT/blob/master/OCCT_LGPL_EXCEPTION.txt) | 本文 | 「Open CASCADE exception (version 1.0) to GNU LGPL version 2.1.」 |
| `BRepCheck_Status` は NoError のほかに 36 個 | [BRepCheck_Status.hxx](https://github.com/Open-Cascade-SAS/OCCT/blob/master/src/ModelingAlgorithms/TKTopAlgo/BRepCheck/BRepCheck_Status.hxx) | enum | BRepCheck_FreeEdge、BRepCheck_NotClosed、BRepCheck_SelfIntersectingWire など |
| `BOPAlgo_ArgumentAnalyzer` の 9 個のモード | [BOPAlgo_ArgumentAnalyzer.hxx](https://github.com/Open-Cascade-SAS/OCCT/blob/master/src/ModelingAlgorithms/TKBO/BOPAlgo/BOPAlgo_ArgumentAnalyzer.hxx) | 59〜91 行 | ArgumentTypeMode、SelfInterMode、SmallEdgeMode ほか |
| `ShapeAnalysis_CheckSmallFace` の検査 | [ShapeAnalysis_CheckSmallFace.hxx](https://github.com/Open-Cascade-SAS/OCCT/blob/master/src/ModelingAlgorithms/TKShHealing/ShapeAnalysis/ShapeAnalysis_CheckSmallFace.hxx) | メソッドのコメント | CheckSpotFace、CheckStripFace、CheckTwisted、CheckPin |
| `ShapeAnalysis_FreeBounds` は一つの面だけが参照する辺 | ShapeAnalysis_FreeBounds.hxx | 34 行 | 「Free bounds are the wires consisting of edges referenced by the faces of the shape only once」 |
| `BRepGProp` は長さ、面積、体積 | BRepGProp.hxx | 88〜246 行 | LinearProperties、SurfaceProperties、VolumeProperties |
| FreeCAD は LGPL-2.1 | [FreeCAD](https://github.com/FreeCAD/FreeCAD) | GitHub の license | spdx_id LGPL-2.1 |
| FreeCAD の BOP の検査は既定で切ってあり、BRepCheck が誤りを検出すると走らない | [TaskCheckGeometry.cpp](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/Part/Gui/TaskCheckGeometry.cpp) | 537、1219 行 | 「don't run BOPAlgo_ArgumentAnalyzer if BRepCheck_Analyzer finds something.」、`GetBool("RunBOPCheck", false)` |
| FreeCAD は面積、体積、長さ、重心を表示する | [ShapeContent.py](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/Part/BasicShapes/ShapeContent.py) | 68〜131 行 | Area、Volume、Length、CenterOfMass |
| SFA は PMI と検証用のプロパティーを CAx-IF の推奨手順で検査する | [SFA の README](https://github.com/usnistgov/SFA) | 本文 | 「reports and analyzes any semantic PMI, graphic PMI, and validation properties for conformance to CAx-IF recommended practices」 |
| SFA の最新は 5.54 | 同上 | Release ディレクトリー | SFA-5.54.zip |
| SFA は米国で著作権の対象外 | [SFA User Guide（NIST AMS 200-12）](https://doi.org/10.6028/NIST.AMS.200-12) | 表紙の裏 | 「works of NIST employees are not subject to copyright protection in the United States」 |
| SFA の構文の検査の範囲と、検査しない規則 | 同上 | 7 章 | 「There are other validation rules defined by STEP schemas (where, uniqueness, and global rules, inverses, derived attributes, and aggregates) that are not checked.」 |
| STEPcode は BSD-3、0.8 | [STEPcode](https://github.com/stepcode/stepcode) | COPYING、README | 「STEPcode is provided as a collective work under the 3-clause BSD license.」 |
| `p21read -s` は必須の属性の欠けを誤りにする | [p21read.cc](https://github.com/stepcode/stepcode/blob/develop/src/test/p21read/p21read.cc) | 160 行 | 「Use '-s' for strict interpretation (attributes that are "missing and required" will cause errors).」 |
| pythonocc-core は LGPL-3.0、OCP は Apache-2.0 | [pythonocc-core](https://github.com/tpaviot/pythonocc-core)、[OCP](https://github.com/CadQuery/OCP) | GitHub の license | spdx_id LGPL-3.0、Apache-2.0 |
| SFA は AP209 のモデルと結果を表示する | SFA の README | 本文 | 「AP209 finite element models and results」 |

## 経緯

- 2026-11-23：CAx-IF の GVP 4.6 と PMI 4.0.4、4.1、NIST GCR 15-997 と 15-998、SFA User Guide を curl で取得し、pdftotext で参照した。PyMuPDF はこの環境に入っていない。
- 2026-11-23：ISO の公式ページは、WebFetch と curl の両方で 403 を返した。ISO 10303-59 の版は、検索の結果の要旨で記録した。ISO 10303-242 の版は SIS のページで確認した。
- 2026-11-23：ISO 10303-59 の基準は、STEP Tools の AP242 の統合スキーマ（2020-07-28 生成）の 112 ページを取得して計数した。このスキーマは、Part 59 の 2022 年版より前の版を反映する。
- 2026-11-23：Creo の新しい URL のページは 404 であった。版ごとの URL（r7.0〜r11.0）で同じ表を確認し、r11.0 を記録した。
- 2026-11-23：FreeCAD の wiki はアクセスを拒んだ。FreeCAD の動作は、GitHub のソースで確認した。
- 2026-11-23：VDA 4955 の今の版と価格は、VDA の公式ページで確認できなかった。
