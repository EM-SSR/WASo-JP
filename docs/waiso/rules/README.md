# WAISO の規則の表の一覧と記述の方法

## 範囲

このディレクトリーは、WAISO の規則の集合 $Q$ を有する。式は [formalization.md](../formalization.md) の「規則」と、[WAISO-Auth の tree.md](../../waiso-auth/formalization/tree.md) の「waiso が出すデータと規則の表の行」にある。管理システム（src/WAISO-harness/waiso/rules.py）が、このディレクトリーの .md の表を読み込む。管理システムは、規則の承認の状態 $\sigma_q$ を $\Sigma$ に保持する。規則の行が変わると、その規則の状態は「要確認」に戻る。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [formalization.md](../formalization.md) | WAISO の規則の式 |
| [WAISO-Auth の tree.md](../../waiso-auth/formalization/tree.md) | 規則の表の行の式、分野の祖先 |
| [WAISO-Auth の review.md](../../waiso-auth/formalization/review.md) | 判定者、重大、件数の式 |
| [docs/organize/rules.md](../../organize/rules.md) | プロジェクトの構造の規則 |

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [formalization.md](../formalization.md) | WAISO の規則の式 |
| [WAISO-Auth の tree.md](../../waiso-auth/formalization/tree.md) | 規則の表の行の式、分野の祖先 |
| [WAISO-Auth の review.md](../../waiso-auth/formalization/review.md) | 判定者、重大、件数の式 |
| [docs/organize/rules.md](../../organize/rules.md) | プロジェクトの構造の規則 |

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [formalization.md](../formalization.md) | WAISO の規則の式 |
| [WAISO-Auth の tree.md](../../waiso-auth/formalization/tree.md) | 規則の表の行の式、分野の祖先 |
| [WAISO-Auth の review.md](../../waiso-auth/formalization/review.md) | 判定者、重大、件数の式 |
| [docs/organize/rules.md](../../organize/rules.md) | プロジェクトの構造の規則 |

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [formalization.md](../formalization.md) | WAISO の規則の式 |
| [WAISO-Auth の tree.md](../../waiso-auth/formalization/tree.md) | 規則の表の行の式、分野の祖先 |
| [WAISO-Auth の review.md](../../waiso-auth/formalization/review.md) | 判定者、重大、件数の式 |
| [docs/organize/rules.md](../../organize/rules.md) | プロジェクトの構造の規則 |

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [formalization.md](../formalization.md) | WAISO の規則の式 |
| [WAISO-Auth の tree.md](../../waiso-auth/formalization/tree.md) | 規則の表の行の式、分野の祖先 |
| [WAISO-Auth の review.md](../../waiso-auth/formalization/review.md) | 判定者、重大、件数の式 |
| [docs/organize/rules.md](../../organize/rules.md) | プロジェクトの構造の規則 |

## ファイルの一覧

識別番号は、このディレクトリーを起点にしたパスである。改訂の記号は、各ファイルで変更の履歴の表が有する行の数で、変更の履歴がないファイルでは 1 である。題名の列の略語の元の用語は、次のとおりである。

- GPS：製品の幾何特性仕様（Geometrical Product Specifications）
- STEP：製品データの交換の規格 ISO 10303（STandard for the Exchange of Product model data）
- CAx-IF：STEP の実装を相互に試験する団体（CAx Implementor Forum）
- GVP：形状の検証用のプロパティー（Geometric Validation Properties）
- PMI：3D モデルの寸法、公差、注記（Product and Manufacturing Information）
- MG：マネジメント（Management）のプロファイル
- Docs：ドキュメントのプロファイル
- Math：数学のプロファイル

| 識別番号 | 題名 | 改訂 | 種類 | 規格の群 | 主題 |
|---|---|---|---|---|---|
| [document-items.md](document-items.md) | document の規則（ドキュメントの種類と情報項目） | 2 | 規則の表 | ドキュメントと工程（ISO 29845、ISO 7200、ISO/IEC/IEEE 15289） | ドキュメントの種類、ヘッダーのデータフィールド、情報項目の内容 |
| [document-requirements.md](document-requirements.md) | document の規則（要求と工程） | 2 | 規則の表 | ドキュメントと工程（ISO/IEC/IEEE 15288、29148） | 要求仕様、要求の追跡と検証、設計の判断の記録 |
| [electrotechnical.md](pcb/electrotechnical.md) | electrotechnical の規則の表（回路図の表し方と参照指定） | 2 | 規則の表 | 電気技術のドキュメント（IEC 61082-1、IEC 60617、IEC 81346-1、81346-2） | 回路図の表し方、図記号、参照指定 |
| [pcb-design.md](pcb/pcb-design.md) | pcb の規則（基板の設計） | 2 | 規則の表 | プリント基板と組立て（IPC-2221、2152） | 基板の導体と外形。設計で決定した値を基板メーカーに伝える、製造の指示と製造データ |
| [pcb-land-patterns.md](pcb/pcb-land-patterns.md) | pcb の規則（ランドパターン） | 1 | 規則の表 | プリント基板と組立て（IPC-7352、7351） | コートヤード、フットプリント、フィデューシャルマーク、ビア |
| [pcb-documentation.md](pcb/pcb-documentation.md) | pcb の規則（回路図、製造の指示、組立ての指示） | 2 | 規則の表 | プリント基板と組立て（IPC-2611、2612、6012、J-STD-001、A-610） | 回路図、製造データ、製造と組立ての指示、取付け穴の周りの銅 |
| [cad-drawing.md](cad/cad-drawing.md) | cad-drawing の規則の表（機械製図と 3D モデルの注記） | 3 | 規則の表 | 機械製図（ISO 128-1、128-2、128-3、128-100、129-1、5457、10209、7573、6433、16792） | 図面の表し方、寸法と公差の記入、図面の用紙、部品表、3D モデルの注記 |
| [cad-gps.md](cad/cad-gps.md) | cad-gps の規則の表（GPS の基本原則、幾何公差、データム） | 3 | 規則の表 | 製品の幾何特性仕様（ISO 8015、1101、5459） | GPS（Geometrical Product Specifications。製品の幾何特性仕様）の基本原則、幾何公差、データム |
| [cad-gps-size.md](cad/cad-gps-size.md) | cad-gps-size の規則の表（サイズの公差、公差クラス、普通仕様） | 3 | 規則の表 | 製品の幾何特性仕様（ISO 14405-1、286-1、286-2、2768、22081） | サイズの公差、公差クラス、普通仕様 |
| [cad-product-data-step.md](cad/cad-product-data-step.md) | cad-product-data-step の規則の表（STEP のファイルの構文と形状の品質） | 2 | 規則の表 | 製品データ（ISO 10303-21、242、59） | STEP のファイルの構文、スキーマ、形状の品質 |
| [cad-product-data-gvp.md](cad/cad-product-data-gvp.md) | cad-product-data-gvp の規則の表（形状とアセンブリーの検証用のプロパティー） | 2 | 規則の表 | 製品データ（CAx-IF の GVP 4.6） | 形状とアセンブリーの検証用のプロパティー |
| [cad-product-data-pmi.md](cad/cad-product-data-pmi.md) | cad-product-data-pmi の規則の表（PMI の表現と表示、保存したビュー、PMI の検証用のプロパティー） | 2 | 規則の表 | 製品データ（CAx-IF の PMI 4.1、Polyline 2.3） | PMI（製品と製造の情報）の表現と表示、保存したビュー、PMI の検証用のプロパティー。Polyline 2.3 の規則はない |
| [cad-product-data-unicode.md](cad/cad-product-data-unicode.md) | cad-product-data-unicode の規則の表（PMI の等価な Unicode 文字列） | 2 | 規則の表 | 製品データ（CAx-IF の Unicode String 1.0） | PMI の等価な Unicode 文字列 |
| [cad-simulation-report.md](cad/cad-simulation-report.md) | cad-simulation-report の規則の表（解析の報告書） | 2 | 規則の表 | 解析の検証と妥当性確認（NASA-STD-7009B、FDA-2013-D-1530、FDA-2021-D-0980、ASME V&V 10、20、40、VVUQ 1、10.2、NAFEMS ESQMS:01、JSCES S-HQC001） | 解析の報告書の記録、解の検証、妥当性確認、不確かさ、信頼性の評価 |
| [cad-simulation-mesh.md](cad/cad-simulation-mesh.md) | cad-simulation-mesh の規則の表（メッシュの数と要素の品質） | 2 | 規則の表 | 解析の検証と妥当性確認（FDA-2013-D-1530） | メッシュの節点と要素の数、メッシュの要素の品質。FDA-2013-D-1530 の規則は、対象の成果物で 2 個のファイルに分割した |
| [design-overview.md](design/design-overview.md) | Design の規則の表の一覧と意図した結果 | 2 | 規則の表の一覧 | Design | Design の規則の表の一覧と、Design の意図した結果。規則の表はない |
| [design-color.md](design/design-color.md) | design-color の規則の表（色、コントラスト、トークン） | 2 | 規則の表 | Design（ISO 9241-112、9241-125、24502、24505-1、24505-2、ISO/CIE 11664-6、WCAG（Web Content Accessibility Guidelines）2.2） | 色、コントラスト、色差、デザイントークン |
| [design-layout.md](design/design-layout.md) | design-layout の規則の表（画面の配置、文字の判読性と間隔、ポインターの的、見た目の美しさ） | 2 | 規則の表 | Design（ISO 9241-112、9241-125、WCAG 2.2） | 画面の配置、文字の判読性と間隔、ポインターの的、見た目の美しさ |
| [design-symbols.md](design/design-symbols.md) | design-symbols の規則の表（アイコン、案内用図記号、安全標識、安全色） | 2 | 規則の表 | Design（ISO/IEC 11581-10、ISO 22727、3864-1、3864-4、7010） | アイコン、案内用図記号、安全標識、安全色 |
| [design-audio.md](design/design-audio.md) | design-audio の規則の表（音声のラウドネス、true-peak、報知音、心地よさ） | 2 | 規則の表 | Design（EBU R 128、ISO 24500、7731、9241-112） | 音声のラウドネス、true-peak、報知音、聞いたときの心地よさ |
| [design-report.md](design/design-report.md) | design-report の規則の表（評価の報告書の欄と記述） | 2 | 規則の表 | Design（ISO 9241-210、9241-11） | 評価の報告書の欄と記述 |
| [software-testing.md](software/software-testing.md) | software-testing の規則の表（試験と網羅率） | 2 | 規則の表 | Software（ECSS-E-ST-40C、ISO/IEC/IEEE 29119-1） | 試験の結果、網羅率、試験と検証のドキュメント |
| [software-static-analysis.md](software/software-static-analysis.md) | software-static-analysis の規則の表（静的解析と証明） | 2 | 規則の表 | Software（ECSS-E-ST-40C、ISO/IEC 5055） | 静的解析、型チェック、循環的複雑度、ISO/IEC 5055 の弱点、証明 |
| [software-criticality-trace.md](software/software-criticality-trace.md) | software-criticality-trace の規則の表（重要度の分類とトレース） | 2 | 規則の表 | Software（ECSS-E-ST-40C、ECSS-Q-ST-80C） | 重要度の分類の記録、トレース行列 |
| [neuralware-artifacts.md](neuralware/neuralware-artifacts.md) | neuralware-artifacts の規則の表（モデルのファイルと成果物の項目） | 2 | 規則の表 | Neuralware（Regulation (EU) 2024/1689、ISO/IEC 12792、23053、42005、5338、AISI レッドチーミング手法ガイド） | モデルのファイルの形式、成果物が有する項目と内容 |
| [neuralware-judges.md](neuralware/neuralware-judges.md) | neuralware-judges の規則の表（大規模言語モデルが答えを判定した評価の記録と報告書） | 2 | 規則の表 | Neuralware（Regulation (EU) 2024/1689、ISO/IEC TR 24027、TS 4213） | 大規模言語モデル（LLM）を判定者にした評価の記録と報告書 |
| [neuralware-metrics.md](neuralware/neuralware-metrics.md) | neuralware-metrics の規則の表（モデルの性能を表す量） | 2 | 規則の表 | Neuralware（Regulation (EU) 2024/1689、ISO/IEC TR 24027、TR 24029-1、TS 4213、ISO/PAS 8800） | 分類の性能、校正の誤差、攻撃の成功率、公平性、参照モデルに対する比、破損への頑健性 |
| [neuralware-compute.md](neuralware/neuralware-compute.md) | neuralware-compute の規則の表（計算の誤差、計算の量、エネルギー） | 2 | 規則の表 | Neuralware（ISO/IEC TR 17903、TR 20226、TS 4213） | 量子化とアナログの計算による誤差、NeuroBench の量、エネルギー |
| [management/README.md](management/README.md) | MG の規則の表の一覧、意図した結果、判定者の決定の方法 | 1 | 規則の表の一覧 | MG（GAO-16-89G、GAO-20-195G、NPR 7120.5F、ECSS-M-ST-10C Rev.1、10-01C、60C、80C、ISO/IEC/IEEE 24748-1、24748-4、16326、29148、ISO 55001、21503、21504、56001） | MG の 5 個の規則の表の一覧、意図した結果、判定者の決定の方法、既にある規則との統合 |
| [docs/README.md](docs/README.md) | Docs の規則の表の一覧と意図した結果 | 1 | 規則の表の一覧 | Docs（ISO/IEC Directives Part 2、ASD-STE100、ISO/IEC/IEEE 24765、ISO 7200、ISO/IEC/IEEE 15289、ISO 24495-1、IEC/IEEE 82079-1、Diátaxis、ISO/IEC/IEEE 26513、ISO 214、690、704、999、10241-1） | Docs の 4 個の規則の表（型の項目と見出しの構造、語と文と言語、段落と手順の段と安全の指示、参照と用語の定義と索引）の一覧 |
| [math/README.md](math/README.md) | Math の規則の表の一覧と意図した結果 | 3 | 規則の表の一覧 | Math（ISO/IEC Directives Part 2、ISO 80000-2、JCGM 100、ISO/IEC 10967-1、10967-2、10967-3、13568、14977、40314、Knuth 1989、Inglis 2015） | Math の 3 個の規則の表（math/notation.md、math/numerics.md、math/formal.md）の識別番号、題名、改訂、種類の一覧、意図した結果、判定者の決定の方法、既にある規則との統合 |

一つの群のファイルが字数の最大値（14,000 字。プロジェクトの構造の規則 F-1、[docs/organize/rules.md](../../organize/rules.md)）を超えたので、群を複数のファイルに分割した。群ごとのファイルの数は、次のとおりである。

- document、gps、simulation の群：2 個
- pcb の群：3 個
- product-data の群：4 個

document、pcb、gps、product-data の群は、規格ごとに分割し、主題の近い規格を同じファイルに格納した。simulation の群は、対象の成果物（解析の報告書、メッシュと解析の結果）で分割したので、FDA-2013-D-1530 の規則は 2 個のファイルにある。規則の ID は、分割する前のままである。

分野ごとの規則の表は、分野ごとのサブディレクトリー cad/、design/、software/、neuralware/、pcb/、docs/、management/、math/ に置いた。pcb/ には、PCB の分野の electrotechnical.md も置いた。全ての分野で共有する document の 2 個の表だけを、直下に置いた（WAISO-Auth の決定 81）。分野の表を直下に置くと、直下の要素が 32 個を超え、プロジェクトの構造の規則 D-2 を満たさないためである。1 個のファイルは F-1 の 14,000 字までなので、ファイルの数は減らせない。そのため、ディレクトリーの深さを、D-1 の基準の 2 段より 1 段深くした。管理システム（src/WAISO-harness/waiso/rules.py）は、直下とサブディレクトリーの両方の表を読み込む。

## 表の形

各ファイルの規則の表は、次の列をこの順に有する。管理システムは、この順の見出しの表だけを規則の表として読み込む。

| ID | 規格 | 箇条 | 水準 | 範囲 | 対象 | テスト | 規則 | パラメーター | 判定者 | 分野 | 重大 | 件数 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|

| 列 | 記載するもの |
|---|---|
| ID | 群の記号と番号。document は WD-1、electrotechnical は WE-1、pcb は WP-1、drawing は WM-1、gps は WG-1、product-data は WS-1、simulation は WV-1 の形。Design は WY-1、Software は WF-1、Neuralware は WN-1、Docs は WI-1、MG（Management）は WR-1、Math は WT-1 の形。 |
| 規格 | standards.tsv の規格の番号（例「IPC-2221」） |
| 箇条 | 根拠の箇条の番号。目次で確認した番号を記載する。目次がない規格は「全体」。 |
| 水準 | 本文、無料、知識のどれか（[requirements.md](../requirements.md)「原文の入手」） |
| 範囲 | S、W'、N、F のどれか。S（強い）はプログラムで判定する規則である。W'（弱い）は語と隣り合う語のつながり、N（近い）は文と段落、F（遠い）はドキュメントとファイルとディレクトリーを参照して判定する規則である（[docs/society/formalization.md](../../society/formalization.md)）。 |
| 対象 | 回路図、ネットリスト、基板、部品表、製造データ、ドキュメント、要求仕様のどれか。CAD（コンピューターによる設計）は、3D モデル、2D 図面（PDF）、2D 図面（DXF）、2D 図面（AP242）、メッシュと解析の結果、解析の報告書のどれか（[WAISO-Auth の cad/formalization.md](../../waiso-auth/cad/formalization.md)「成果物の形式」）。Docs、Design、Software、Neuralware、MG、Math の型は、各分野の formalization.md（docs/waiso-auth/documentation/、design/、software/、neuralware/、management/、math/）にある。一つの規則が複数の型に適用されるときは、型を「、」で列挙する。 |
| テスト | 範囲が S の規則は、判定するテストの名前。範囲が W'、N、F の規則で、エディターが参照する候補の行を集めるテストがある規則は、そのテストの名前。テストがない規則は「なし」。テストの一覧のファイルは、この表の後にある。前の版の見出し「検査」も、管理システムは同じ列として読み込む。 |
| 規則 | 根拠の箇条の原文の文。原文のユニットの文を、言い換えず、要約せず、そのまま写す。水準が知識の規則は、根拠にした資料の文をそのまま写す。 |
| パラメーター | テストに与える値の JSON。値がない規則は「なし」。kinds で、規則が受け持つ指摘の種類を選べる（src/WAISO-harness/waiso_auth/checks/README.md）。 |
| 判定者 | P、L、H、LH のどれか。P はプログラム、L は LLM（大規模言語モデル）のエディター、H は人間である。LH は、途中の成果物ではエディターも人間も判定でき、最終成果物では人間だけが判定する（[WAISO-Auth の review.md](../../waiso-auth/formalization/review.md)「成熟度で変わる判定者」）。LH の規則の範囲は、S にしない。 |
| 分野 | 0、Docs、PCB、CAD、Design、SW、NW、MG、Math のどれか。Docs、SW、NW、MG、Math は、ドキュメント、ソフトウェア、ニューラルウェア、マネジメント、数学のプロファイルである。0 は全ての分野で共有する規則である。分野の成果物には、祖先の分野の規則も適用される。祖先は [WAISO-Auth の tree.md](../../waiso-auth/formalization/tree.md)「プロファイルの祖先と型の制約」にある。例えば、NW の成果物には、SW と Docs の規則も適用される。 |
| 重大 | 1 か 0。1 の規則の違反は、重大な不適合になる。 |
| 件数 | 同じ成果物で、同じ規則の軽微な不適合がこの件数以上になると、それらを全て重大な不適合にする。件数を記載しない規則は「なし」。 |

### テストの一覧

テストの一覧は、次のファイルにある。

| テスト | ファイル |
|---|---|
| titleblock、doctype、requirement | src/WAISO-harness/waiso_auth/checks/README.md |
| erc、drc、conductor、refdes | src/WAISO-harness/waiso_for_pcb/checks/README.md |
| CAD の 18 個のテスト | src/WAISO-harness/waiso_for_cad/checks/README.md |
| Design の 8 個のテスト | src/WAISO-harness/waiso_for_design/checks/README.md |
| Software の 13 個のテスト | src/WAISO-harness/waiso_for_software/checks/README.md |
| Neuralware の 14 個のテスト | src/WAISO-harness/waiso_for_neuralware/checks/README.md |
| Docs の 10 個のテスト | [WAISO-Auth の documentation/checks.md](../../waiso-auth/documentation/checks.md)。パッケージを作成するまでは、このファイルで規定する |
| MG の 13 個のテスト | [WAISO-Auth の management/checks.md](../../waiso-auth/management/checks.md)。同上 |
| Math の 8 個のテスト | [WAISO-Auth の math/checks.md](../../waiso-auth/math/checks.md)。同上 |

## 判定者、分野、重大、件数の決定の方法

決定の方法は、[column-values.md](column-values.md) にある。

## 記述の規則

- 規則の列には、規格の原文の文をそのまま記載する。規則は、規格の要求そのものである。書き手の言葉による言い換え、要約、独自の要素の追加をしない。
- 水準が本文か無料の規則では、規則の文が、規格の原文のユニットのいずれかに含まれる（src/WAISO-harness/waiso/quotes.py の quoted(q)）。含まれない規則は、レビューの強いルールで差し戻す。
- 和訳が必要な規則は、原文の文の後に「<br>訳：」と、translation.md の手順で作成した訳文を添える。訳文は原文の文を置き換えない。判定は「<br>訳：」の前の文で行う。
- 水準が知識の規則は、根拠にした資料の文をそのまま記載し、資料を表の後の節に記載する。
- 水準が本文か無料の規則の文は、規定の表現（shall、should、may など。[forms.md](../../md-ref/WAISO-JP/forms.md)）を含む。原文が目次しかなく、規則の文が見出しになる規則は、水準を知識にする（ユーザーの決定、2026-11-30）。この規則の要求の内容は、Docs は [documentation/rule-candidates.md](../../waiso-auth/documentation/rule-candidates.md)、MG は [management/rules.md](../../waiso-auth/management/rules.md)、Math は [math/checks.md](../../waiso-auth/math/checks.md)、ほかの分野は各表のファイルの「要求の内容と本文で確認する点」の節にある。本文を入手した後に、要求の文で規則を記載し、水準を上げる。
- パラメーターの値は、根拠と一緒に表の後の節に記載する。人間が承認するまで、テストには使用されない。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 記録なし | 最初の版。日付ごとの変更の記録はない |
| 2026-11-28 | ID の列に、Docs、MG、Math の群の記号 WI、WR、WT を追加した。分野と対象の列に、3 個の分野を追加した。範囲、参照するドキュメント、変更の履歴の節を追加した |
| 2026-11-29 | ファイルの一覧に、MG の規則の表のディレクトリー management/ の行を追加した。重大の決定の方法の節に、MG の意図した結果の場所を記載した。理由の節に載せる規則の決定の方法を、分野ごとに決定する形にした |
| 2026-11-29 | ファイルの一覧に、Docs の規則の表のディレクトリー docs/ の行を追加した |
| 2026-11-29 | ファイルの一覧に、Math の規則の表のディレクトリー math/ の行を追加した |
| 2026-11-29 | math/README.md の行の改訂を 2 にし、規格に Knuth 1989 と Inglis 2015 を追加した。Math の判定者の決定の方法を記載した。節の名前を「判定者、分野、重大、件数の決定の方法」にし、禁止の語を規定の語にした |
| 2026-11-29 | math/README.md の行の改訂を 3 にした。Knuth 1989 と Inglis 2015 の全文を保存し、2 本の規則の水準を本文にしたためである |
| 2026-11-29 | ファイルの一覧に pcb-land-patterns.md の行を追加した。pcb と document と electrotechnical の 5 個の表の改訂を 2 にした |
| 2026-11-30 | CAD、Design、Software、Neuralware、PCB の規則の表を、分野ごとのサブディレクトリーに移した（規則 D-2、WAISO-Auth の決定 81）。CAD、Design、Software、Neuralware の 22 個の表の改訂を、規則の列を原文の引用にした改訂に合わせて更新した。節の名前「要求の内容と本文で確認する点」を記載した |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 記録なし | 最初の版。日付ごとの変更の記録はない |
| 2026-11-28 | ID の列に、Docs、MG、Math の群の記号 WI、WR、WT を追加した。分野と対象の列に、3 個の分野を追加した。範囲、参照するドキュメント、変更の履歴の節を追加した |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 記録なし | 最初の版。日付ごとの変更の記録はない |
| 2026-11-28 | ID の列に、Docs、MG、Math の群の記号 WI、WR、WT を追加した。分野と対象の列に、3 個の分野を追加した。範囲、参照するドキュメント、変更の履歴の節を追加した |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 記録なし | 最初の版。日付ごとの変更の記録はない |
| 2026-11-28 | ID の列に、Docs、MG、Math の群の記号 WI、WR、WT を追加した。分野と対象の列に、3 個の分野を追加した。範囲、参照するドキュメント、変更の履歴の節を追加した |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 記録なし | 最初の版。日付ごとの変更の記録はない |
| 2026-11-28 | ID の列に、Docs、MG、Math の群の記号 WI、WR、WT を追加した。分野と対象の列に、3 個の分野を追加した。範囲、参照するドキュメント、変更の履歴の節を追加した |
