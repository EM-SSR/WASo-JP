# 製品データの交換と製品製造情報の用語

このファイルは、[WAISO-JP の用語集](../glossary.md)の一部である。glossary.md には、次の 5 点を書いた。

- 表のファイル
- 対象の語
- 訳語の選び方
- 列の意味
- バージョン

解析の検証と妥当性確認の用語は、[simulation.md](simulation.md) と [simulation-nasa.md](simulation-nasa.md) にある。

## このファイルの対象

対象は、STEP（ISO 10303。製品データの表現と交換の規格）でモデルを交換するときの資料の用語である。資料は、モデルの形状と、製品製造情報（PMI。Product and Manufacturing Information。3D モデルに付ける寸法、公差、注記）を扱う。資料は、次のとおりである。

- CAx-IF（CAx Implementor Forum）の推奨手順の 4 本。概念の番号の列では、次の短い名前で書いた。
  - PMI 4.1：Recommended Practices for the Representation and Presentation of PMI (AP242) の 4.1 版
  - GVP 4.6：Recommended Practices for Geometric and Assembly Validation Properties の 4.6 版
  - Polyline 2.3：Recommended Practices for PMI Polyline Presentation (AP203/AP214) の 2.3 版
  - Unicode 1.0：CAx-IF Recommended Practices for PMI Unicode String Specifications の 1.0 版
- ISO 10303-21、ISO 10303-242、ISO 10303-59 の販売ページの概要

行の水準は、次のとおりである。

- 推奨手順の用語の節（Polyline 2.3 の附属書 B、Unicode 1.0 の 3.4 と 3.6 など）か、概念を説明した節で、定義を読んだ用語は「無料」にした。
- 目次、本文、販売ページの概要に繰り返し出るが、定義を読んでいない用語は「知識」にした。

用語集のほかのファイルにある用語は、足していない。例えば、次の用語は、そのファイルの行で訳す。

- annotation、annotated model、saved view、supplemental geometry、coordinate system（[drawing.md](drawing.md)）
- datum、datum feature、datum target、tolerance、tolerance frame（[gps.md](gps.md)）
- dimension（[drawing.md](drawing.md)）、entity（[lifecycle.md](lifecycle.md) の「エンティティー」）

## 訳語のソース

訳語は、WAISO の[決定](../../../waiso/decisions.md) 10 で選んだ。STEP の JIS（JIS B 3700 の各部）は、この作業ではプレビューを読んでいない。そのため、根拠の列はどれも「新規」である。WASo-JP の調査（[cad-model-checking.md](../../../waiso-auth/survey/cad-model-checking.md)）と、原文のディレクトリーの [README](../../../sources/standards/mechanical/product-data/README.md) で使った訳語がある用語は、その訳語に合わせた。

## STEP のエンティティーの名前

STEP のエンティティーの名前（dimensional_size など）は、訳さずに英字で書く。原文は、本文では小文字で、Part 21 のファイルの例では大文字で書く。訳文も、原文の書き方のとおりに書く。この節の行は、訳語の列にも英字を書き、意味を注記に書いた。どの行も定義を読んでいないので、水準は「知識」である。

| 英語 | 訳語 | 種類 | 概念の番号 | 根拠 | 水準 | 注記 |
|---|---|---|---|---|---|---|
| advanced_face | advanced_face | 優先 | PMI 4.1 3.9.1、3.10.2 | 新規。エンティティーの名前は訳さない。 | 知識 | 位相の定まった面を表す。PMI 4.1 は、形体をこのエンティティーで表すよう推奨する。 |
| angular_location | angular_location | 優先 | PMI 4.1 5.1.2 | 新規。エンティティーの名前は訳さない。 | 知識 | 二つの形体の間の角度の寸法を表す。 |
| angular_size | angular_size | 優先 | PMI 4.1 5.1.6 | 新規。エンティティーの名前は訳さない。 | 知識 | 一つの形体の角度サイズの寸法を表す。 |
| annotation_occurrence | annotation_occurrence | 優先 | Polyline 2.3 4.1、4.2、5.1 | 新規。エンティティーの名前は訳さない。 | 知識 | 表示する一つのアノテーションを表す。下位の型に annotation_curve_occurrence と annotation_fill_area_occurrence がある。 |
| annotation_plane | annotation_plane | 優先 | Polyline 2.3 5.1、5.2 | 新規。エンティティーの名前は訳さない。 | 知識 | アノテーション平面を表す。 |
| descriptive_representation_item | descriptive_representation_item | 優先 | Unicode 1.0 3.1 | 新規。エンティティーの名前は訳さない。 | 知識 | 等価な Unicode 文字列を、description の属性に持つ。 |
| dimensional_location | dimensional_location | 優先 | PMI 4.1 5.1.1 | 新規。エンティティーの名前は訳さない。 | 知識 | 二つの形体の間の長さの寸法を表す。 |
| dimensional_size | dimensional_size | 優先 | PMI 4.1 5.1.5 | 新規。エンティティーの名前は訳さない。 | 知識 | 一つのサイズ形体の長さに関わるサイズの寸法を表す。 |
| draughting_callout | draughting_callout | 優先 | Polyline 2.3 4.1、4.2 | 新規。エンティティーの名前は訳さない。 | 知識 | AP242 で、一つの PMI の要素に属する annotation_occurrence をまとめる。 |
| draughting_model | draughting_model | 優先 | Polyline 2.3 5.2、5.4 | 新規。エンティティーの名前は訳さない。 | 知識 | アノテーションと、表示する形状をまとめる。ファイルの全てのアノテーションをまとめたものを、global draughting_model と呼ぶ。 |
| geometric_curve_set | geometric_curve_set | 優先 | Polyline 2.3 4.1、4.2 | 新規。エンティティーの名前は訳さない。 | 知識 | 曲線の集合を表す。name の属性は、表示する PMI の型を示す。 |
| geometric_tolerance | geometric_tolerance | 優先 | PMI 4.1 3.3 | 新規。エンティティーの名前は訳さない。 | 知識 | 幾何公差を表す。データムを参照する公差は、下位の型の geometric_tolerance_with_datum_reference で表す。 |
| next_assembly_usage_occurrence | next_assembly_usage_occurrence | 優先 | GVP 4.6 2 | 新規。エンティティーの名前は訳さない。 | 知識 | 製品構造で、親と子の製品定義をつなぐ。 |
| shape_aspect | shape_aspect | 優先 | PMI 4.1 3.8 | 新規。エンティティーの名前は訳さない。 | 知識 | 形状の一部を表す。PMI 4.1 は、幾何寸法公差（GD&T）の形体と誘導要素を全てこのエンティティーで表し、product_definitional の属性で分ける。 |

## CAx-IF の推奨手順の共通の用語

| 英語 | 訳語 | 種類 | 概念の番号 | 根拠 | 水準 | 注記 |
|---|---|---|---|---|---|---|
| boundary representation、B-Rep | 境界表現 | 優先 | PMI 4.1 2 | 新規。 | 知識 |  |
| geometric dimensioning and tolerancing、geometric dimensions and tolerances、GD&T | 幾何寸法公差 | 優先 | PMI 4.1 1、Polyline 2.3 B.1、Unicode 1.0 1 | 新規。 | 無料 | PMI の主な種類である。GD&T は、CAD が計算するか、ユーザーが入力する。PMI 4.1 は、PMI を GD&T と同じ意味で使う。 |
| long-term archiving and retrieval、LOTAR | 長期保管と取り出し | 優先 | PMI 4.1 1、GVP 4.6 1、ISO 10303-242 の販売ページの概要 | 新規。 | 知識 | 略語の LOTAR は、航空宇宙の業界のプロジェクトの名前でもある。訳文では、プロジェクトの名前は英字で書く。 |
| Product and Manufacturing Information、PMI | 製品製造情報 | 優先 | PMI 4.1 1、Polyline 2.3 B.1、Unicode 1.0 1 | 新規。 | 無料 | CAD の 3D モデルに、形状を補う情報として付ける寸法、公差、表面仕上げ、溶接記号などを指す。訳文では、原文が略語だけで書く箇所は「PMI」と書く。 |
| Recommended Practices（CAx-IF のドキュメント） | 推奨手順 | 優先 | PMI 4.1 1、GVP 4.6 1、Unicode 1.0 3.1 | 新規。原文のディレクトリーの README の訳語に合わせた。 | 知識 | simulation-nasa.md の recommended practices（NASA の定義）と同じ訳語である。 |
| tessellated geometry | テセレーションした形状 | 優先 | PMI 4.1 2、3.4、GVP 4.6 2 | 新規。cad-model-checking.md の訳語に合わせた。 | 知識 | 三角形の面と線分で近似した形状を指す。 |

## PMI 4.1 と Polyline 2.3（PMI の表現と表示）

| 英語 | 訳語 | 種類 | 概念の番号 | 根拠 | 水準 | 注記 |
|---|---|---|---|---|---|---|
| annotation plane | アノテーション平面 | 優先 | Polyline 2.3 5.1 | 新規。drawing.md の annotation の訳語に合わせた。 | 無料 | アノテーションを置き、向きを合わせる基準の平面を指す。 |
| character-based presentation | 文字による表示 | 優先 | Polyline 2.3 B.3.1、PMI 4.1 3.4 | 新規。 | 無料 | 伝える情報を文字として持つ表示を指す。見え方はフォントで変わる。 |
| derived element | 誘導要素 | 優先 | PMI 4.1 3.8、3.9.1 | 新規。gps.md の derived feature の訳語「誘導形体」に合わせた。 | 無料 | 部品の表面にない、中心の点、線、面などを指す。 |
| dimensional tolerance | 寸法公差 | 優先 | PMI 4.1 3.6、目次 5 | 新規。 | 知識 |  |
| dimensional tolerancing | 寸法公差表示方式 | 優先 | PMI 4.1 3、3.1 | 新規。gps.md の geometrical tolerancing の訳語「幾何公差表示方式」に合わせた。 | 無料 | 寸法を定めた箇所にだけ公差を付ける方式を指す。 |
| explicit dimension | 明示的な寸法 | 優先 | Polyline 2.3 B.1.1 | 新規。 | 無料 | CAD モデルを測らなくても、呼び値が分かる寸法を指す。 |
| explicit tolerance | 明示的な公差 | 優先 | Polyline 2.3 B.1.1 | 新規。 | 無料 | 数値を書いた公差を指す。 |
| geometric tolerance | 幾何公差 | 優先 | PMI 4.1 3.2、3.7 | 新規。gps.md の tolerance の訳語に合わせた。 | 知識 |  |
| geometric tolerancing | 幾何公差表示方式 | 優先 | PMI 4.1 3、3.2 | 新規。gps.md の geometrical tolerancing と同じ訳語にした。 | 無料 | 実際の形体が入るべき領域を定める方式を指す。 |
| graphic presentation | 図形による表示 | 優先 | Polyline 2.3 B.3.2、PMI 4.1 2、3.4 | 新規。 | 無料 | 情報を線、円弧、面に変えて、見え方を保つ表示を指す。コンピューターは、表示した内容を読めない。 |
| implicit dimension | 暗黙の寸法 | 優先 | Polyline 2.3 B.1.1 | 新規。 | 無料 | CAD モデルで形体の間を測って初めて、呼び値が分かる寸法を指す。 |
| implicit tolerance | 暗黙の公差 | 優先 | Polyline 2.3 B.1.1 | 新規。 | 無料 | 数値がなく、CAD モデルの見た目と比べて合否を決める公差を指す。 |
| polyline | ポリライン | 優先 | Polyline 2.3 B.3.2.1、4.1 | 新規。 | 無料 | 3D の点の順序付きのリストで、続く点を線分でつないだ線を指す。エンティティーの polyline も、同じ英字で書く。 |
| polyline presentation | ポリラインによる表示 | 優先 | Polyline 2.3 B.3.2.1、4.1 | 新規。 | 無料 |  |
| presentation（PMI の表示） | 表示 | 優先 | PMI 4.1 1、3.4、Polyline 2.3 B.3 | 新規。cad-model-checking.md の訳語に合わせた。 | 無料 | 人が読める形で情報を見せる、格納の仕方を指す。standard-structure.md の presentation（表記）は、別の行である。 |
| representation（PMI の表現） | 表現 | 優先 | PMI 4.1 3.4 | 新規。 | 無料 | データの意味を、コンピューターが解釈できる形で持つ側面を指す。 |
| semantic representation | 意味を持つ表現 | 優先 | PMI 4.1 1、2、Polyline 2.3 B.2 | 新規。cad-model-checking.md の訳語に合わせた。 | 無料 | 人が読むための文字や線を使わずに、意味と関係を機械が読める形で持つ格納の仕方を指す。semantic PMI は「意味を持つ PMI」と訳す。 |
| tessellated presentation | テセレーションによる表示 | 優先 | Polyline 2.3 B.3.2.2 | 新規。 | 無料 |  |

## Unicode 1.0（PMI の文字列）

| 英語 | 訳語 | 種類 | 概念の番号 | 根拠 | 水準 | 注記 |
|---|---|---|---|---|---|---|
| all around | 全周 | 優先 | Unicode 1.0 3.2、6.5、7.5.1、8.5.1 | 新規。 | 知識 |  |
| all over | 全面 | 優先 | Unicode 1.0 3.2、6.6、7.5.3 | 新規。 | 知識 |  |
| compartment | 区画 | 優先 | Unicode 1.0 3.4、4.1 | 新規。ISO 1101 の symbol section などに drawing.md が当てた訳語「区画」に合わせた。 | 無料 | アノテーションの中で、一つの目的か意味を持つ、区切られた情報を指す。 |
| concatenation | 連結 | 優先 | Unicode 1.0 3.6.1 | 新規。 | 無料 |  |
| datum feature symbol | データム記号 | 優先 | Unicode 1.0 3.2、6.3 | 新規。 | 知識 |  |
| datum target symbol | データムターゲット記号 | 優先 | Unicode 1.0 3.2 | 新規。gps.md の datum target の訳語に合わせた。 | 知識 |  |
| delimiter | 区切り文字 | 優先 | Unicode 1.0 3、目次 4 | 新規。 | 知識 |  |
| equivalent Unicode string | 等価な Unicode 文字列 | 優先 | Unicode 1.0 3.1、Polyline 2.3 4.1 | 新規。 | 知識 | PMI の内容を、キーワード、記号、区切り文字で書いた文字列を指す。検証用のプロパティーの一つに使う。 |
| feature control frame、FCF | 公差記入枠 | 優先 | Unicode 1.0 3.1、3.2、6.2 | 新規。gps.md の tolerance frame と同じ訳語にした。 | 知識 | ASME の用語である。Unicode 1.0 は、ASME の feature control frame と ISO の tolerance frame を、同じキーワードの FCF で表す。 |
| grouping | グループ化 | 優先 | Unicode 1.0 3.6.2 | 新規。 | 無料 |  |
| keyword | キーワード | 優先 | Unicode 1.0 3、3.2 | 新規。 | 知識 |  |
| mapping | マッピング | 優先 | Unicode 1.0 3.6.3 | 新規。 | 無料 | アノテーションの文字を、Unicode 文字列の区画に分けて書くことを指す。 |
| material removal | 除去加工 | 優先 | Unicode 1.0 3.2、7.4 | 新規。 | 知識 |  |
| surface finish | 表面仕上げ | 優先 | Unicode 1.0 1、3.2 | 新規。 | 知識 |  |
| surface texture | 表面性状 | 優先 | Unicode 1.0 3.4.3、目次 7 | 新規。 | 知識 |  |
| weld symbol | 溶接記号 | 優先 | Unicode 1.0 1、2、3.4.2 | 新規。 | 知識 |  |
| zone（記号の中の区域） | 区域 | 優先 | Unicode 1.0 3.4.2、3.4.3 | 新規。 | 無料 | 溶接記号と表面性状の記号の中で、決まった情報を置く場所を指す。 |

## GVP 4.6（検証用のプロパティー）

| 英語 | 訳語 | 種類 | 概念の番号 | 根拠 | 水準 | 注記 |
|---|---|---|---|---|---|---|
| assembly validation properties | アセンブリーの検証用のプロパティー | 優先 | GVP 4.6 1、4.1、7 | 新規。 | 無料 | 部品の形状を処理せずに、アセンブリーの構造の完全さと変換の正しさを確かめる値を指す。 |
| basic validation properties | 基本の検証用のプロパティー | 優先 | GVP 4.6 1、4.1 | 新規。 | 無料 |  |
| bounding box | バウンディングボックス | 優先 | GVP 4.6 4.11、ISO/IEC 5259-4 3.5、ISO/IEC 5259-2 3.18 | 新規。cad-model-checking.md の訳語に合わせた。 | 知識 | ISO/IEC 5259-4 と ISO/IEC 5259-2 では、アノテーションを付けた物体を囲む長方形の領域を指す。 |
| centroid | 重心 | 優先 | GVP 4.6 1、2、PMI 4.1 10.2.3.1.2 | 新規。cad-model-checking.md の訳語に合わせた。 | 知識 |  |
| Cloud Of PointS、COPS | 点群 | 優先 | GVP 4.6 1、4.1、6 | 新規。 | 無料 | 面の上の点を使って、面のずれを確かめる方法を指す。送り手は、面ごとに点を交換のファイルに入れる。受け手は、その点で面のずれを確かめる。 |
| extended validation properties | 拡張の検証用のプロパティー | 優先 | GVP 4.6 1、4.1 | 新規。 | 無料 | アセンブリーの中のインスタンスに付け、位置の誤りを見付ける値を指す。 |
| geometric validation properties、GVP | 形状の検証用のプロパティー | 優先 | GVP 4.6 1、4.1、PMI 4.1 2 | 新規。 | 無料 |  |
| independent curves | 独立した曲線 | 優先 | GVP 4.6 1、2 | 新規。 | 無料 | ソリッドの辺にも面の境界にもならない曲線を指す。 |
| notional solid | 仮想のソリッド | 優先 | GVP 4.6 2、7.2 | 新規。 | 知識 |  |
| product structure | 製品構造 | 優先 | GVP 4.6 2、4 | 新規。 | 知識 |  |
| solid model | ソリッドモデル | 優先 | GVP 4.6 1、2 | 新規。 | 知識 |  |
| surface area | 表面積 | 優先 | GVP 4.6 1、2 | 新規。 | 知識 |  |
| surface model | サーフェスモデル | 優先 | GVP 4.6 1、2 | 新規。 | 知識 |  |
| validation properties | 検証用のプロパティー | 優先 | GVP 4.6 1、4.1、PMI 4.1 2、10 | 新規。cad-model-checking.md の訳語に合わせた。 | 無料 | 送り手が交換のファイルに書いた値を、受け手が計算し直した値と比べ、交換を確かめるための値を指す。[simulation-nasa.md](simulation-nasa.md) の validation（計算モデルの妥当性確認）とは別の概念なので、「検証用」と訳す。 |
| volume | 体積 | 優先 | GVP 4.6 1、2 | 新規。 | 知識 |  |
| wireframe | ワイヤーフレーム | 優先 | GVP 4.6 2、目次 4.9 | 新規。 | 知識 |  |

## ISO 10303-21、242、59（販売ページの概要）

| 英語 | 訳語 | 種類 | 概念の番号 | 根拠 | 水準 | 注記 |
|---|---|---|---|---|---|---|
| additive manufacturing | 付加製造 | 優先 | ISO 10303-242 の販売ページの概要 | 新規。 | 知識 |  |
| application protocol | アプリケーションプロトコル | 優先 | ISO 10303-242 の題名、GVP 4.6 附属書 A | 新規。 | 知識 | 略語は AP である。AP242 などの番号付きの名前は、英字で書く。 |
| breakdown | ブレークダウン | 優先 | ISO 10303-242 の販売ページの概要 | 新規。 | 知識 | 機能、物理、システム、区域などで、製品を親と子に分けた構造を指す。 |
| character encoding | 文字の符号化 | 優先 | ISO 10303-21 の販売ページの概要、Polyline 2.3 B.3.1 | 新規。 | 知識 |  |
| clear text encoding | 平文の符号化 | 優先 | ISO 10303-21 の題名 | 新規。 | 知識 |  |
| delta change | 差分の変更 | 優先 | ISO 10303-242 の販売ページの概要 | 新規。 | 知識 | 前に送ったデータとの差だけを交換することを指す。 |
| exchange structure | 交換構造 | 優先 | ISO 10303-21 の題名、販売ページの概要 | 新規。 | 知識 | ISO 10303-21 の形式で書いたファイルを、原文は Part 21 file とも呼ぶ。Part 21 は英字で書く。 |
| integrated generic resource | 統合汎用リソース | 優先 | ISO 10303-59 の題名 | 新規。 | 知識 |  |
| managed model-based 3D engineering | 管理されたモデルベースの 3D エンジニアリング | 優先 | ISO 10303-242 の題名、販売ページの概要 | 新規。 | 知識 |  |
| manufacturing feature | 加工フィーチャー | 優先 | ISO 10303-242 の販売ページの概要 | 新規。 | 知識 |  |
| product data | 製品データ | 優先 | ISO 10303-21、242、59 の販売ページの概要 | 新規。原文のディレクトリーの README の訳語に合わせた。 | 知識 |  |
| product data management、PDM | 製品データ管理 | 優先 | ISO 10303-242 の販売ページの概要 | 新規。原文のディレクトリーの README の訳語に合わせた。 | 知識 |  |
| product shape data | 製品形状データ | 優先 | ISO 10303-59 の販売ページの概要 | 新規。 | 知識 |  |
| quality assessment specification | 品質の評価の仕様 | 優先 | ISO 10303-59 の販売ページの概要 | 新規。information-items.md の specification の訳語に合わせた。 | 知識 |  |
| quality criteria | 品質基準 | 優先 | ISO 10303-59 と 242 の販売ページの概要 | 新規。information-items.md の criteria の訳語に合わせた。 | 知識 |  |
| quality inspection result | 品質の検査の結果 | 優先 | ISO 10303-59 の販売ページの概要 | 新規。 | 知識 |  |
| quality measurement requirement | 品質の測定の要件 | 優先 | ISO 10303-59 の販売ページの概要 | 新規。lifecycle.md の requirement の訳語に合わせた。 | 知識 |  |
