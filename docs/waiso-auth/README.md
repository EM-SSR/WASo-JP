# waiso-auth：WAISO-Auth の設計の一覧

WAISO-Auth は、ハーネスである。このハーネスでは、大規模言語モデル（LLM）が、認証官に提出する前の成果物を審査する。WAISO-Auth は、WASo-JP harness の管理システムに、プラグインとしてつながる。

## 範囲

このディレクトリーには、WAISO-Auth の設計を置く。このファイルは、その設計のファイルとディレクトリーの一覧である。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [docs/society/formalization.md](../society/formalization.md) | WASo-JP harness の管理システムの式 |
| [docs/waiso/README.md](../waiso/README.md) | 規格のデータ waiso の一覧 |

## ファイルとディレクトリー

次の表に、設計のファイルとディレクトリーを示す。識別番号には、このディレクトリーを起点にしたパスを使用する。ディレクトリーは、その README.md の行で示す。改訂の記号は、各ドキュメントで変更の履歴の表が有する行の数である。変更の履歴がないドキュメントの改訂の記号は、1 である。

| 識別番号 | 題名 | 改訂 | 種類 | 内容 |
|---|---|---|---|---|
| README.md | waiso-auth：WAISO-Auth の設計の一覧 | 15 | 一覧 | このディレクトリーの設計のファイルとディレクトリーの一覧 |
| [requirements.md](requirements.md) | WAISO-Auth の要件 | 5 | 要件 | WAISO-Auth の要件。次の節がある。<br>・範囲<br>・参照するドキュメント<br>・略語<br>・用語<br>・作成するもの：waiso、waiso-auth と、8 個のプロファイル（waiso-for-pcb から waiso-for-math まで）<br>・スキルの登録<br>・規格<br>・作業の順序<br>・管理システムと管理 GUI（グラフィカルユーザーインターフェース）<br>・一般化<br>・構造、コメント、文体<br>・要求仕様の項目<br>・検証<br>・変更の履歴 |
| [requirements-gui.md](requirements-gui.md) | WAISO-Auth の要件：管理システムと管理 GUI | 1 | 要件 | requirements.md の節「管理システムと管理 GUI」を分割したもの |
| [log/reviews/README.md](log/reviews/README.md) | reviews：設計のファイルのレビューの記録の一覧 | 3 | 一覧 | 設計のファイルをレビューした記録 {範囲}/review-{ID}.json の一覧。{範囲} は、範囲のディレクトリーの名前（reviews-1-32 など）である。範囲は、レビューの番号を 32 個ずつに分割した区間である。記録は、管理システムがレビューの回ごとに記載する |
| [survey/README.md](survey/README.md) | survey：WAISO-Auth の先行研究の調査に使用するファイルの一覧 | 4 | 一覧 | 要件を一般化するための先行研究の調査。次のファイルを置く。<br>・調査を担当するサブエージェントへの指示（[method.md](survey/method.md)）<br>・調査するトピック（[topics.md](survey/topics.md)）<br>・調査の略語の表（[abbreviations.md](survey/abbreviations.md)）<br>・トピックごとの調査のドキュメント（{トピック}.md）<br>・トピックごとの出典の記録（{トピック}-evidence.md）<br>・ファイルの一覧（[README.md](survey/README.md)） |
| [generalization.md](generalization.md) | WAISO-Auth の要件の一般化 | 3 | 一般化 | 要件の一般化。次の事項を記載する。<br>・分野の規格と成果物の形式から、審査のプロファイルを作成する問題<br>・WAISO-Auth とプロファイルの分担の方法<br>・所見の形<br>・判定者の分類の方法<br>・コンテクストの組立て<br>・変数と目的と制約 |
| [generalization-tradeoffs.md](generalization-tradeoffs.md) | WAISO-Auth の要件の一般化：調査結果同士のトレードオフ | 1 | 一般化 | generalization.md の節「調査結果同士のトレードオフ」を分割したもの |
| [questions.md](questions.md) | WAISO-Auth について、ユーザーに決定してもらう点 | 1 | 質問 | ユーザーに決定してもらう 15 の質問。主な質問は次のとおりである。<br>・規格の利用規約<br>・機械の規格の組<br>・成果物の形式と検査のツール<br>・所見の分類<br>・WAISO の分割の方法 |
| [decisions.md](decisions.md) | WAISO-Auth の設計の決定の索引（2026-11-23〜29） | 11 | 索引 | 2026-11-23〜29 のユーザーの決定 1〜81 の索引。決定の番号の範囲ごとに、次の事項を示す。<br>・ファイル<br>・主題<br>・決定の日付<br>質問への決定の番号の付け方も示す |
| [decisions/README.md](decisions/README.md) | decisions：ユーザーの決定のファイルの一覧 | 5 | 一覧 | ユーザーの決定の表を、主題ごとのファイルに置く。次の決定がある。<br>・questions.md の 15 の質問への決定<br>・定式化に残った選択と、CAD（Computer-Aided Design、コンピューターによる設計）の成果物の作成の方法への決定<br>・FreeCAD を測定した結果を受けた、アドオンへの決定<br>・メッシュの要素品質のしきい値への決定<br>・2D 図面の注記の比べ方への決定<br>・6 個のプロファイルの質問 16〜42 への決定<br>・和訳の範囲への決定<br>・管理 GUI の操作しやすさの質問 43〜45 への決定<br>・ブートストラップの計画とフェーズ 3 の設計の質問への決定 64〜70<br>・フェーズ 4 の設計の承認する点への決定 71〜74<br>・規則の表と語彙についての決定 75〜81 |
| [formalization/README.md](formalization/README.md) | formalization：WAISO-Auth の定式化のファイルの一覧 | 6 | 一覧 | WAISO-Auth の動作の式のうち、分野によらないものと、その式についての質問。次の式と質問がある。<br>・記号<br>・依存の木と、部分の間の型<br>・審査<br>・許諾<br>・コンテクストの組立て<br>・管理 GUI<br>・管理 GUI の操作しやすさを判定する条件と、質問 43〜45<br>・管理 GUI に追加する 3 個の操作の状態遷移（[gui-operations.md](formalization/gui-operations.md)） |
| [pcb/README.md](pcb/README.md) | pcb：waiso-for-pcb の設計の一覧 | 1 | 一覧 | プロファイル waiso-for-pcb の設計。プリント基板（PCB）について、次の事項を記載する。<br>・規格<br>・検査<br>・工程の表の式 |
| [cad/README.md](cad/README.md) | cad：waiso-for-cad の設計の一覧 | 1 | 一覧 | プロファイル waiso-for-cad の設計。機械の分野について、次の事項を記載する。<br>・CAD の規格<br>・成果物の形式と、FreeCAD での作成の方法<br>・検査<br>・解析の報告書の検査<br>・工程の式 |
| [design/README.md](design/README.md) | design：waiso-for-design の設計の一覧 | 3 | 一覧 | プロファイル waiso-for-design の設計。デザインについて、次の事項を記載する。<br>・Design の規格<br>・成果物の 7 形式<br>・検査<br>・美しさ、分かりやすさ、色の調和の規則の判定者<br>・デザインを提供する流れ<br>・工程の式と、工程と成果物の表 |
| [software/README.md](software/README.md) | software：waiso-for-software の設計の一覧 | 2 | 一覧 | プロファイル waiso-for-software の設計。ソフトウェアについて、次の事項を記載する。<br>・規格<br>・成果物の形式と型<br>・言語のアダプター<br>・検査<br>・重要度の分類<br>・工程と成果物の表 |
| [neuralware/README.md](neuralware/README.md) | neuralware：waiso-for-neuralware の設計の一覧 | 2 | 一覧 | プロファイル waiso-for-neuralware の設計。ニューラルウェアについて、次の事項を記載する。<br>・規格<br>・Software のプロファイルとの関係<br>・成果物の形式と型<br>・検査<br>・工程と成果物の表 |
| [documentation/README.md](documentation/README.md) | documentation：waiso-for-docs の設計の一覧 | 6 | 一覧 | プロファイル waiso-for-docs の設計。ドキュメントについて、次の事項を記載する。<br>・規格<br>・成果物の型と必須の項目<br>・メモ書きと成果物を区別する条件<br>・10 個の検査と、47 個の規則の候補<br>・工程と成果物の表 |
| [management/README.md](management/README.md) | management：waiso-for-management の設計の一覧 | 7 | 一覧 | プロファイル waiso-for-management の設計。計画について、次の事項を記載する。<br>・規格<br>・成果物の形式と型<br>・13 回のレビューの工程の列と、成果物の表<br>・計画の式と、13 個の検査<br>・LLM が立てた計画を修正する手順<br>・41 個の規則と、しきい値 |
| [math/README.md](math/README.md) | math：waiso-for-math の設計の一覧 | 5 | 一覧 | プロファイル waiso-for-math の設計。数学の成果物について、次の事項を記載する。<br>・規格<br>・Software のプロファイルとの関係<br>・成果物の形式と型<br>・8 個の検査と、28 個の規則の候補<br>・正しさと美しさの規則<br>・定理と形式の証明<br>・工程と成果物の表 |
| [profiles/README.md](profiles/README.md) | profiles のファイルの一覧：6 個のプロファイル | 10 | 一覧 | 6 個のプロファイルを追加するときのファイルの一覧。次のファイルを置く。<br>・Design、SW、NW（デザイン、ソフトウェア、ニューラルウェアの各プロファイル）の一般化（[generalization.md](profiles/generalization.md)）と、質問 16〜30（[questions.md](profiles/questions.md)）<br>・Design、SW、NW を作成する順序の計画（[bootstrap.md](profiles/bootstrap.md)）<br>・Docs、MG、Math（ドキュメント、マネジメント、数学の各プロファイル）の一般化（[generalization-docs-management-math.md](profiles/generalization-docs-management-math.md)）と、判定の式（[judgment-docs-management-math.md](profiles/judgment-docs-management-math.md)）<br>・質問 31〜42（[questions-docs-management-math.md](profiles/questions-docs-management-math.md)）<br>・Docs、MG、Math の計画（[bootstrap-docs-management-math.md](profiles/bootstrap-docs-management-math.md)）と、計画のコードのファイル、日程のファイル、設計のファイル<br>・計画の質問（[questions-bootstrap-docs-management-math.md](profiles/questions-bootstrap-docs-management-math.md)） |
| [bootstrap.md](bootstrap.md) | WAISO-Auth を作成する順序の計画（ブートストラップ） | 1 | 計画 | WAISO-Auth を作成する順序。フェーズごとに、次の事項を記載する。<br>・成果物<br>・置くディレクトリー<br>・合否の条件 |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-23 | 最初の版。設計のファイルとディレクトリーの一覧を記載した |
| 2026-11-24 | requirements.md の行に 5 個のプロファイルを追加した。decisions.md の行を、32 の決定に合わせて修正した。次の節を追加した。<br>・範囲<br>・参照するドキュメント<br>・変更の履歴<br>この版で、profiles/ の行も追加した |
| 2026-11-24 | software/ の行を追加した |
| 2026-11-24 | design/ の行を追加した。decisions.md の行を、47 の決定に合わせて修正した |
| 2026-11-25 | neuralware/ の行を追加した |
| 2026-11-28 | 次の変更をした。<br>・requirements.md の行を、8 個のプロファイルと全ての節に合わせて修正した<br>・survey/ の行に、topics.md と abbreviations.md を追加した<br>・一覧に、規則 WD-4 が求める列と、このファイルの行を追加した<br>・decisions.md の行を、48 の決定に合わせて修正した<br>・改訂の記号を、変更の履歴の行の数にした |
| 2026-11-28 | profiles/ の行を、6 個のプロファイルのファイルに合わせて修正した。formalization/ の行に、管理 GUI の操作しやすさを追加した。ディレクトリーの行の種類を「一覧」にした |
| 2026-11-28 | decisions.md の行を、決定の索引に合わせて修正した。decisions/ の行を追加した。レビューの指摘に従い、次の箇所を修正した。<br>・formalization/ の行：質問も有することを記載した<br>・profiles/ の行：内容の書き方<br>・2026-11-24 の行：最後の句点を取った |
| 2026-11-28 | 次の行を追加した。<br>・documentation/<br>・management/<br>・math/<br>・log/reviews/README.md<br>レビューの記録の行は、log/reviews/README.md の行に移した。formalization/ の行に、管理 GUI の操作の状態遷移を追加した |
| 2026-11-28 | decisions.md の行を、決定 1〜70 の索引に合わせて修正した。decisions/ の行に、決定 64〜70 を追加した。改訂の列の値を、各ファイルの変更の履歴の行の数に合わせた。レビューの指摘に従い、formalization/ の行の題名を、formalization/README.md の題名に合わせた。profiles/ の行に、計画のファイルを追加した。profiles/ の行で、プロファイルの略語の元の用語を記載した |
| 2026-11-28 | log/reviews/ の行で、記録のパスを {範囲}/review-{ID}.json にした。次の行の改訂を、各ファイルの変更の履歴の行の数に合わせた。<br>・log/reviews/<br>・documentation/<br>・management/<br>・math/<br>レビューの指摘に従い、profiles/ の行で、計画のファイルの並びを修正した |
| 2026-11-29 | 規則 D-5 に合わせて、log/reviews/ の行の範囲の例を reviews-1-32 にした。log/reviews/ の行の改訂を 3 にした |
| 2026-11-29 | 決定 75〜81 の追加に合わせ、decisions.md と decisions/ の行の題名、改訂、内容を修正した。generalization.md の改訂を 2 に、profiles/ の改訂を 9 にした |
| 2026-11-30 | generalization.md の節「調査結果同士のトレードオフ」を分割した generalization-tradeoffs.md の行を追加した。generalization.md の改訂の記号を、変更の履歴の行の数に合わせた |
| 2026-11-30 | requirements.md の節を分割した requirements-gui.md の行を追加した |
