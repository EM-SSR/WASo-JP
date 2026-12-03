# CAD モデルの検査：先行研究の調査

## 範囲

このトピックは、WAISO-Auth の要件（[docs/waiso-auth/requirements.md](../requirements.md)）のうち、次の三つの項目に関わる。

- **規格**：機械（CAD と CAE）の規格の候補を探す。
- **一般化**：分野の規格の集合 $\mathcal{S}_d$ から、規則 $Q_d$ を作成する。
- **管理システム**：プログラムで判定する強い規則を、ツールでテストする。

出典の記録は [cad-model-checking-evidence.md](evidence/cad-model-checking-evidence.md) にある。重なる WAISO の調査は [docs/waiso/survey/circuit-design.md](../../waiso/survey/circuit-design.md)（規則の述語とパラメーター）である。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [requirements.md](../requirements.md) | WAISO-Auth の要件 |
| [evidence/cad-model-checking-evidence.md](evidence/cad-model-checking-evidence.md) | この調査の出典の記録 |
| [cad-model-checking-open-points.md](cad-model-checking-open-points.md) | この調査のこれから確認する点 |
| [abbreviations.md](abbreviations.md) | 調査で使用する略語 |

## 結論

結論を先に記載する。CAD モデルのテストは、次の 3 種類に分かれる。3 種類とも、述語はプログラムで判定できる。

| 種類 | 規格と手順 | 判定に使用する値 |
|---|---|---|
| 形状の品質 | ISO 10303-59、SASIG PDQ、VDA 4955 | 1 個のモデルから測定した値と、しきい値 |
| 交換の検証 | CAx-IF の検証用のプロパティー | 送信側のシステムが記載した値と、受信側のシステムが再計算した値 |
| PMI の適合 | ISO 10303-242、CAx-IF の PMI の推奨手順、NIST の試験 | 要素の数、文字列、関係の数 |

しきい値 $\theta_q$ は、規格の本文に固定されていない。ISO 10303-59 は、基準を選択してしきい値を付けるための手段を、ユーザーに与える。CAx-IF は、相互試験と産業の例の値を公開している。

式の記号は次のとおりである。

- $x$：成果物（CAD モデル、STEP のファイル）
- $q$：規則。$Q_S$ は強い規則の集合
- $\varphi_q$：違反のときに真を返す述語
- $\theta_q$：パラメーター

```math
V(x) = \{\, q \in Q_S : \varphi_q(x;\ \theta_q) = \text{真} \,\}
```

| 略語 | 元の用語 |
|---|---|
| CAD、CAE | Computer-Aided Design、Computer-Aided Engineering |
| STEP、AP | STandard for the Exchange of Product model data（ISO 10303）、その応用規格（Application Protocol） |
| JT | 3D モデルの軽量な交換の形式。ISO JT の名前 |
| G1 | 接線の連続 |
| ASME | 米国機械学会 |
| JIPDEC | 日本情報処理開発協会 |
| SFA | NIST の STEP File Analyzer and Viewer |
| PMI | Product and Manufacturing Information。3D モデルに付ける寸法、公差、注記 |
| SASIG PDQ | Strategic Automotive product data Standards Industry Group（自動車業界の団体）が作成する Product Data Quality のガイドライン |
| VDA | ドイツ自動車工業会 |
| CAx-IF | CAx Implementor Forum。STEP の実装を相互に試験する団体 |
| GVP | CAx-IF の Geometric and Assembly Validation Properties |
| COPS | Cloud Of PointS。面ごとの点群 |
| NIST | 米国国立標準技術研究所 |
| JAMA、JAPIA | 日本自動車工業会、日本自動車部品工業会 |
| PAS、DIS | ISO の公開仕様書、国際規格案 |
| SIS | スウェーデン規格協会 |
| ERC、DRC | 電気的な規則の検査、設計規則の検査 |
| OCCT | Open CASCADE Technology |

## 形状の品質：ISO 10303-59、SASIG PDQ、VDA 4955

この節の結論は二つある。

1. ISO 10303-59 は、SASIG PDQ の形状の基準を、計算機で参照できる形にした規格である。
2. 基準は、次の三つを規定する。
   - 測定する量
   - しきい値の向き
   - 測定する対象の型

   例えば、短い辺の基準は、辺の長さを測定して最大値と比べる。

### 規格の経緯

| 年月 | 出来事 |
|---|---|
| 2006 年 9 月 | SASIG PDQ Guidelines V2.1 が ISO/PAS 26183 として発行された |
| 2008 年 10 月 | ISO 10303-59（通称 PDQ-S）が国際規格として発行された |
| 2008 年 10 月 | SASIG パリ会議で、V2.1 の形状の節（3.1 節）を ISO 10303-59 の参照に置き換える V3.0 が合意された |
| 2009 年 3 月以前 | JAMA と JAPIA は、PDQ ガイドライン V4.1 の形状の部分を ISO 10303-59 に合わせた V5.0 を作成した |

JIPDEC の報告書によると、SASIG PDQ Guidelines は検査の内容を自然言語で記載する。そのため、ツールごとに判定の結果が異なった。ISO 10303-59 は、基準ごとに検査のアルゴリズムの外部仕様（measurement requirement）を規定する。アルゴリズムそのものは、ツールの開発元に任せる。
### 基準の構成

STEP Tools の AP242 の統合スキーマ（2020 年生成）で、`shape_data_quality_criterion` の下位型を計数した。サブタイプを有しない末端の基準は 86 個である。JIPDEC の報告書は、付録 5 の比較表に、SASIG 側 64、Part 59 側 86 の値を示す。

| 分類 | 末端の基準 | 判定の型 |
|---|---:|---|
| `erroneous_data`（不正確なデータ） | 17 | 全て論理の判定 |
| `inapt_data`（不都合なデータ） | 69 | 論理の判定 13、数値の判定 56 |

数値の判定 56 個の、しきい値の型と測定する量は次のとおりである。

| しきい値の型 | 数 | 例 |
|---|---:|---|
| 最大値（`maximum`） | 21 | `short_length_edge`、`small_area_face`、`multiply_defined_vertices` |
| 下限（`minimum`） | 33 | `gap_between_faces_related_to_an_edge`、`g1_discontinuity_between_adjacent_faces` |
| 範囲 | 2 | `nearly_degenerate_surface_boundary`、`nearly_degenerate_surface_patch` |

測定する量の内訳は次のとおりである。

- 長さ：22 個
- 数：13 個
- 角度：7 個
- 面積：6 個
- 比、体積など：8 個

しきい値の型の名前から、述語を次のように仮定する。$m(e)$ は要素 $e$ で測定した値である。

```math
\varphi_q(x;\theta_q) =
\begin{cases}
\exists e \in E_q(x):\ m(e) \le \theta_q & (\text{最大値。短い辺、小さい面}) \\
\exists e \in E_q(x):\ m(e) \ge \theta_q & (\text{下限。隙間、G1 の不連続}) \\
\exists e \in E_q(x):\ P_q(e) & (\text{論理。自己交差、開いたシェル})
\end{cases}
```

この式は仮説である。等号を含むかどうかは、規格の本文で確認する。

### SASIG と VDA 4955 のコードとしきい値の例

SASIG PDQ は、要素の型でコードを付ける。G-CU は曲線、G-SU は曲面を表す。G-ED は辺、G-FA は面を表す。ISO 10303-59 は、不具合の性質で分類する。対応は JIPDEC の報告書の付表 3-1 にある。PTC Creo の GeomIntegrityCHECK は、VDA 4955 の基準ごとに既定のしきい値を有する。

| SASIG と VDA 4955 のコード | ISO 10303-59 の基準 | Creo の既定値 |
|---|---|---|
| G-CU-TI（小さい曲線、セグメント） | `short_length_curve`、`short_length_curve_segment` | 0.020 mm |
| G-SU-TI（小さい曲面、パッチ） | `small_area_surface`、`small_area_surface_patch` | 0.200 mm |
| G-SU-CR（曲面の小さい曲率半径） | `surface_with_small_curvature_radius` | 0.500 mm |
| G-FA-EG（辺と面の大きい隙間） | `gap_between_edge_and_base_surface` | 0.020（原文は単位を省く。） |
| G-ED-FG（分割の多い辺） | `edge_with_excessive_segments` | 2 |

まとめると、ISO 10303-59 は、形状の基準を 86 個規定し、基準ごとに判定の型と測定する量を決定する。SASIG PDQ V3.0 は、形状の基準をこの規格に置き換えた。しきい値は、規格の外で決定される。Creo の既定値は、その値の一例である。

出典は次のとおりである。

- 本文を参照したもの：[JIPDEC の報告書（2009 年）](https://www.jipdec.or.jp/archives/publications/J0004276)（まえがき、1、2 章、付録 3 の 1〜4 章）、[STEP Tools の AP242 のエンティティー](https://steptools.com/stds/stp_aim/html/t_shape_data_quality_criterion.html)（基準 112 ページ）
- 本文の一部を参照したもの：[Creo GeomIntegrityCHECK の設定](https://support.ptc.com/help/creo/creo_pma/r11.0/usascii/model_analysis/modelcheck/GeomIntegrityCHECK_Configuration_Options_and_The.html)（表）、[SASIG PDQ の販売ページ](https://www.galia.com/en/product-category/standardsen/engineering/product-data-exchange/digital-product-data-quality)
- 要旨を参照したもの：[ISO 10303-59:2022](https://www.iso.org/standard/84678.html)（検索の結果の要旨。公式ページは 403 を返した。）

## 交換の検証：CAx-IF の検証用のプロパティー

この節の結論は、次のとおりである。検証用のプロパティーは、送り手の値と受け手の値の差で判定する。しきい値は公開されている。

### 手順

CAx-IF の推奨手順「Geometric and Assembly Validation Properties」（4.6 版、2023 年 4 月 21 日）は、次の手順を規定する。

1. 送り手の CAD が、プロパティーを計算して STEP のファイルに記載する。
2. 受け手が、モデルを読み込んで同じプロパティーを計算する。
3. 二つの値の差が合意した許容差に収まれば、交換は正しい。

プロパティーは次のとおりである。

- ソリッドの体積、表面積、重心
- 独立した曲面、曲線、点の値
- バウンディングボックス
- 面ごとの点群（COPS）
- アセンブリーの子の数と、仮想のソリッドの重心

### 判定の式

$v_s$ を送り手の値、$v_r$ を受け手の値とする。体積、面積、曲線の長さは、相対の差で判定する。重心は、距離 $d$ をモデルの大きさ $L$ で割る。$L$ はバウンディングボックスの空間対角線の長さである。

```math
\delta_v = \frac{|v_r - v_s|}{|v_s|}, \qquad d = \lVert c_r - c_s \rVert, \qquad \delta_c = \frac{d}{L}
```

| プロパティー | 相互試験の緑 | 相互試験の赤 | 産業の例（合否） |
|---|---|---|---|
| 体積、表面積、曲線の長さ | 1 % 未満 | 10 % 超 | 0.5 % |
| 重心（絶対） | 1 mm 未満 | 5 mm 超 | 0.02 mm |
| 重心（相対 $\delta_c$） | 0.1 % 未満 | 1 % 超 | 0.1 %（$L > 20$ mm） |
| バウンディングボックスの角 | 重心と同じ | 重心と同じ | 0.0001 mm、0.05 mm |

黄は緑と赤の間である。$L$ が 20 mm 未満の部品は、絶対の値で判定する。モデルの精度を 0.02 mm とすると、相対の値が意味を有する最小の $L$ は $0.02\ \text{mm} / 0.1\,\% = 20\ \text{mm}$ になるからである。COPS では、面の法線の角度の差が 1.0 度を超える辺を鋭い辺とする。

まとめると、交換の検証では、述語としきい値を公開された値で記載できる。体積と重心は、受け手の幾何カーネルで再計算する。

出典は次のとおりである。

- 本文を参照したもの：[CAx-IF GVP 4.6](https://www.mbx-if.org/home/wp-content/uploads/2024/05/rec_prac_gvp_v46.pdf)（1〜4 章、6.2 節）
- 本文の一部を参照したもの：[CAx-IF の推奨手順の一覧](https://www.mbx-if.org/home/cax/recpractices/)

## PMI の適合：意味を有する PMI と検証用のプロパティー

この節の結論は、次のとおりである。意味を有する PMI は、要素の数と文字列で照合できる。

### 意味を有する PMI と表示の PMI

SIS は、ISO 10303-242 の 4 版と同じ内容の SS-ISO 10303-242:2025 を、2025 年 8 月 25 日に承認した。CAx-IF の PMI の推奨手順（4.1 版、2024 年 6 月 20 日）は、PMI を次の 2 種類に分類する。

| 種類 | 性質 |
|---|---|
| 意味を有する表現（semantic representation） | 機械が参照できる形で、表示の要素なしに仕様を理解できる情報を有する。STEP では AP242 だけが有する |
| 表示（presentation） | 人が参照する形で、3D モデルの中に見える。AP203 の 2 版、AP214 の 3 版、AP242 が有する |

意味を有する PMI は、厳密な形状と組み合わせて使用する。テセレーションした形状とは関連付けない。

### PMI の検証用のプロパティー

推奨手順の 10 章は、次のプロパティーを規定する。

| 対象 | プロパティー | 型 |
|---|---|---|
| 部品 | 意味を有する PMI の要素の総数、PMI の型ごとの数 | 整数 |
| PMI の要素 | 関連する形状の面積か長さ（affected geometry） | 面積、長さ |
| 幾何公差 | データムの参照の並び | 文字列（例：`D,E,F`） |
| PMI の要素 | 同じ内容を表す Unicode の文字列 | 文字列 |
| PMI の要素 | リンクした表示の要素の数 | 整数 |
| 表示 | 注記の総数、ビューの数、ポリラインの長さと重心、ファセットの数 | 整数、長さ、点 |

関連する形状の面積は、円柱が二つの半円柱に分かれても変わらない。そのため、トポロジーが変わる交換でも照合できる。判定は、整数と文字列の一致と、面積と長さの相対の差である。

まとめると、PMI の検査は、意味を有する PMI の数と文字列と関係の数で記載できる。PMI の値が設計の意図に合うかどうかは、この推奨手順の対象の外にある。

出典は次のとおりである。

- 本文の一部を参照したもの：[CAx-IF PMI 4.1](https://www.mbx-if.org/home/wp-content/uploads/2024/06/rec_pracs_pmi_v41.pdf)（1 章、目次、10 章の見出し）、[CAx-IF PMI 4.0.4](https://www.mbx-if.org/home/wp-content/uploads/2024/06/rec_pracs_pmi_v404.pdf)（1、3、10.1 章）、[SIS の SS-ISO 10303-242:2025](https://www.sis.se/en/produkter/manufacturing-engineering/industrial-automation-systems/industrial-process-measurement-and-control/ss-iso-10303-2422025/)

## NIST の PMI の試験

この節の結論は、次のとおりである。NIST の報告書は、業界団体の呼び方に従い、PMI の検査を検証（verification）と妥当性確認（validation）に区別する。2015 年の試験では、全ての変換に有意な差があった。

### 検証と妥当性確認

NIST GCR 15-998 によると、業界団体は次のように区別して呼ぶ。

| 呼び名 | 比べるもの |
|---|---|
| 検証 | 元の CAD モデルと、テストケースの仕様（完全さ、一貫性、規格への適合） |
| 妥当性確認 | 派生のモデル（STEP、JT、3D PDF）と、元の CAD モデル |

### テストケース

| 種類 | 数 | 年 |
|---|---:|---|
| 組合せのテストケース（CTC） | 5 | 2015 年に完了した計画 |
| 完全に公差を付けたテストケース（FTC） | 6 | 同上 |
| 簡易化したテストケース（STC） | 5 | 2023 年 |
| 穴のテストケース | 1 組 | 2024 年。CAx-IF で使用する |

テストケースは、ASME Y14.5-1994 と Y14.41-2003 の PMI の構成要素を組み合わせる。CAx-IF は、AP242 の実装の試験にこれらを使用する。

### 2015 年の妥当性確認の結果

CAD の検証の専門家が、検証ソフトウェア CADIQ 8.0 で、派生のモデルの PMI の要素を元のモデルと対応付けた。要素は、除かれた、加わった、変わった、のどれかに分類する。誤りなく変換された割合は、100 % から除かれた割合と変わった割合を引いた値である。

| PMI の要素 | STEP | JT | 3D PDF |
|---|---|---|---|
| 注記（表現 / 表示） | 76 % / 39 % | 52 % / 57 % | 48 % / 66 % |
| 座標系（表現 / 表示） | 45 % / 45 % | 83 % / 33 % | 25 % / 25 % |
| 保存したビュー（表示） | 18 % | 58 % | 92 % |
| モデルのプロパティー（表現） | 42〜56 % | 42〜56 % | 42〜56 % |

NIST は、次の差を無視できる差とした。

- 文字のフォントと配置
- 引出線の経路
- 矢印の形

色と名前の差は、意味を有することがあるので計数した。元の CAD モデルの検証（GCR 15-997）では、試験した全ての CAD が、仕様の座標系の構造を表現できなかった。

まとめると、NIST の試験は、要素の対応付けと、数と属性の比較で、PMI の検査を自動化した。どの差を無視するかは、専門家が決定している。結果は 2015 年の版の CAD のものである。

出典は次のとおりである。

- 本文の一部を参照したもの：[NIST GCR 15-998](https://nvlpubs.nist.gov/nistpubs/gcr/2015/NIST.GCR.15-998.pdf)（図表を除く）、[NIST GCR 15-997](https://nvlpubs.nist.gov/nistpubs/gcr/2015/NIST.GCR.15-997.pdf)（2、3 章）、[NIST のテストケースの配布ページ](https://www.nist.gov/el/systems-integration-division-73400/mbe-pmi-validation-and-conformance-testing/download-free-cad)

## オープンソースのツール

この節の結論は、次のとおりである。形状のテストと重心の計算は Open CASCADE で、STEP の構文と PMI の推奨手順のテストは NIST の SFA でできる。

| ツール | 版（2026 年 11 月 23 日に確認） | ライセンス | 検査できる項目 |
|---|---|---|---|
| Open CASCADE（OCCT） | 8.0.2（2026 年 11 月 22 日） | LGPL-2.1 と OCCT の例外 | 次の表 |
| FreeCAD の Part CheckGeometry | main ブランチ | LGPL-2.1 | OCCT の検査を使用する（次の表の `BRepCheck_Analyzer` と `BOPAlgo_ArgumentAnalyzer`）。面積、体積、長さ、重心を表示する |
| NIST STEP File Analyzer and Viewer（SFA） | 5.54 | 米国では著作権の対象外（17 U.S.C. 105） | 構文、意味を有する PMI、表示の PMI、検証用のプロパティーを CAx-IF の推奨手順で検査する |
| STEPcode | 0.8 | BSD-3-Clause | EXPRESS のスキーマから Part 21 の読み書きの C++ を作成する。`p21read -s` は必須の属性の欠けを誤りにする |

OCCT の検査の部品は次のとおりである。

| クラス | 検査できる項目 |
|---|---|
| `BRepCheck_Analyzer` | 36 種類の状態。自由な辺、閉じていないシェル、自己交差するワイヤー、交差するワイヤー、向きの誤り、曲面上の曲線の誤り、許容差の値の誤りなど |
| `BOPAlgo_ArgumentAnalyzer` | 9 個のモード。自己交差、小さい辺、面の再作成、接線、頂点の併合、辺の併合、連続性、曲面上の曲線、引数の型 |
| `ShapeAnalysis_CheckSmallFace` | 点と見なせる面、2 本の辺の距離が許容差より小さい帯状の面、ねじれた面 |
| `ShapeAnalysis_FreeBounds` | 一つの面だけが参照する辺のワイヤー |
| `BRepGProp` | 長さ、面積、体積、重心。GVP の $v_r$ と $c_r$ に使用する |

SFA の構文の検査の範囲は、次のとおりである。

- 属性の欠けと余り
- 参照の不整合
- 不正な文字

スキーマの WHERE 規則と一意性の規則は、範囲の外にある。FreeCAD の `BOPAlgo_ArgumentAnalyzer` は、既定で無効にしてある。`BRepCheck_Analyzer` が誤りを検出した形状では、この検査は実行されない。

まとめると、交換の検証と PMI の検査は、SFA と OCCT の組合せで記載できる。ISO 10303-59 の基準とそのまま対応するオープンソースの検査は、参照した範囲になかった。OCCT の状態と ISO 10303-59 の基準は、名前で対応を付けられる（例：`BRepCheck_FreeEdge` と `free_edge`、`BRepCheck_NotClosed` と `open_closed_shell`）。この対応は仮説である。OCCT は、形状に記録した許容差で判定する。ISO 10303-59 は、ユーザーのしきい値で判定する。

出典は次のとおりである。

- 本文を参照したもの：[OCCT](https://github.com/Open-Cascade-SAS/OCCT) のヘッダー（`BRepCheck_Status.hxx`、`BOPAlgo_ArgumentAnalyzer.hxx`、`ShapeAnalysis_CheckSmallFace.hxx`）と `OCCT_LGPL_EXCEPTION.txt`、[SFA の README](https://github.com/usnistgov/SFA)
- 本文の一部を参照したもの：[FreeCAD TaskCheckGeometry.cpp](https://github.com/FreeCAD/FreeCAD/blob/main/src/Mod/Part/Gui/TaskCheckGeometry.cpp)、[SFA User Guide（NIST AMS 200-12）](https://doi.org/10.6028/NIST.AMS.200-12)（1、6.3、7 章、表紙の裏）、[STEPcode](https://github.com/stepcode/stepcode)（README、p21read.cc）、OCCT の `BRepGProp.hxx`、`ShapeAnalysis_FreeBounds.hxx`

## ERC、DRC と同じ流れの検査

この節の結論は、次のとおりである。CAD でも、WAISO の ERC や DRC と同じ流れを組める。規格の値から $\theta_q$ を出力し、ツールで判定する。流れは次の 3 段である。

1. SFA で、STEP の構文と CAx-IF の推奨手順への適合をテストする。
2. OCCT で、体積、面積、重心、バウンディングボックスを再計算し、ファイルの検証用のプロパティーと比べる。
3. OCCT の `BRepCheck_Analyzer` などで、ISO 10303-59 の基準の一部をテストする。

強いルールの候補を次の表にまとめる。

| 項目 | 判定の式 | パラメーター | 値のソース | ツール |
|---|---|---|---|---|
| STEP の構文 | 誤りの数 $= 0$ | なし | ISO 10303-21 と EXPRESS のスキーマ | SFA、STEPcode |
| 体積と表面積 | $\delta_v \le \theta$ | $\theta$ | GVP 4.6 の産業の例 0.5 % | OCCT `BRepGProp` |
| 重心 | $\delta_c \le 0.1\,\%$（$L < 20$ mm は $d \le 0.02$ mm） | 絶対と相対の値 | GVP 4.6 の 4.13.1 節と産業の例 | OCCT `BRepGProp` |
| アセンブリーの子の数 | $n_r = n_s$ | なし | GVP 4.6 の 7.1 節 | SFA で値を参照する |
| 意味を有する PMI の数 | 型ごとに $n_r = n_s$ | なし | PMI 4.1 の 10.1 節 | SFA |
| データムの参照の並び | 文字列の一致 | なし | PMI 4.1 の 10.1.3 節 | SFA |
| 自由な辺、閉じていないシェル | 該当する要素の数 $= 0$ | なし | ISO 10303-59 の論理の判定 | OCCT `BRepCheck_Analyzer` |
| 短い辺、小さい面 | $\min_e m(e) > \theta_q$ | 長さ、面積 | 契約で決定する。例は Creo の 0.020 mm | OCCT で長さと面積を測定する |
| 辺と面の隙間 | $\max_e m(e) < \theta_q$ | 長さ | 契約で決定する。例は Creo の 0.020 | OCCT で距離を測定する |

まとめると、交換の検証と PMI の数の照合は、公開された値で強いルールにできる。ISO 10303-59 の数値の判定は、しきい値を人が決定して記録すれば、強いルールに入る。この結論は、回路設計の調査と同じ形である。

## 要件との対応

| 要件の項目 | 一般化した問題 | その問題を扱った研究の結果 |
|---|---|---|
| 規格（機械） | 形状と PMI の品質の規格を選択する | ISO 10303-59 は形状の 86 の基準を規定する。SASIG PDQ V3.0 は形状をこれに置き換えた。PMI は ISO 10303-242 と CAx-IF の推奨手順が規定する |
| 一般化（規則 $Q_d$） | 規則を述語 $\varphi_q$ としきい値 $\theta_q$ に分割する | ISO 10303-59 は述語と測定する量を規定する。しきい値はユーザーが選択する。CAx-IF はしきい値の例を公開する |
| 管理システム（強いルール） | ツールで判定できる規則を集める | SFA は構文と PMI と検証用のプロパティーを、OCCT は形状の妥当性と質量の性質を検査する |

## これから確認する点

この節の内容は、[cad-model-checking-open-points.md](cad-model-checking-open-points.md) にある。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-30 | 構造の規則 F-1 の字数の最大値を超えたので、節「これから確認する点」を cad-model-checking-open-points.md に分割した。語彙を分野の標準の用語に修正した。範囲、参照するドキュメント、結論、変更の履歴の節を追加した |
