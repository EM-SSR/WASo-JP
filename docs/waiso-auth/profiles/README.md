# profiles のファイルの一覧：6 個のプロファイル

## 範囲

このファイルは、このディレクトリーのファイルの一覧である。

このディレクトリーには、プロファイルを追加するときのファイルを置く。ファイルの種類は、次のとおりである。

- 一般化
- 判定の式
- ユーザーへの質問
- 作成する順序の計画
- コードの設計

プロファイルは、二つの依頼で追加した次の 6 個である。

- 2 個目の依頼：waiso-for-design、waiso-for-software、waiso-for-neuralware
- 3 個目の依頼：waiso-for-docs、waiso-for-management、waiso-for-math

Docs、MG、Math の 3 個の分野のファイルは、名前に docs-management-math を含む。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [../generalization.md](../generalization.md) | WAISO-Auth の要件の一般化。このディレクトリーのファイルは、その記号と式を使用する |
| [../questions.md](../questions.md) | 質問 1〜15 |
| [../decisions.md](../decisions.md) | 決定の索引。このディレクトリーに関わる決定は、次のとおりである。<br>・質問 16〜30：決定 33〜47<br>・和訳の範囲：決定 48<br>・質問 31〜42：決定 49〜60<br>・質問 43〜45：決定 61〜63<br>・ブートストラップの計画とフェーズ 3 の設計の質問：決定 64〜70 |

## ファイル

次の表に、このディレクトリーのファイルを示す。SW、NW、MG などの略語の元の用語は、generalization.md と generalization-docs-management-math.md の略語の表にある。識別番号は、docs/waiso-auth を起点にしたパスである。改訂の記号は、各ドキュメントにある変更の履歴の行数である。

| 識別番号 | 題名 | 改訂 | 種類 | 内容 |
|---|---|---|---|---|
| profiles/README.md | profiles のファイルの一覧：6 個のプロファイル | 9 | 一覧 | このディレクトリーのファイルの一覧 |
| [profiles/generalization.md](generalization.md) | デザイン、ソフトウェア、ニューラルウェアのプロファイルを追加するときの一般化 | 4 | 一般化 | Design、SW、NW の 3 個のプロファイルを追加するときの一般化。次の事項を記載する。<br>・3 個の分野の $\Pi_d$ の候補<br>・プロファイルの間の依存と工程の列<br>・判定者の分類の方法<br>・出典にしきい値がない量<br>・LLM（大規模言語モデル）で LLM を評価するときの記録<br>・デザインの提供<br>・ISO 以外の発行元の許諾<br>・変数、目的、制約 |
| [profiles/generalization-thresholds.md](generalization-thresholds.md) | デザイン、ソフトウェア、ニューラルウェアのプロファイルの一般化：出典にしきい値がない量 | 1 | 一般化 | generalization.md の節「出典にしきい値がない量」を分割したもの |
| [profiles/questions.md](questions.md) | デザイン、ソフトウェア、ニューラルウェアのプロファイルについて、ユーザーに決定してもらう点 | 2 | 質問 | Design、SW、NW について、ユーザーに決定してもらう 15 の質問（16〜30）。主な質問は次のとおりである。<br>・3 個の分野の規格と、本文を買う規格<br>・利用規約と許諾<br>・プロファイルの依存と工程<br>・判定者としきい値<br>・成果物の形式と対象 |
| [profiles/bootstrap.md](bootstrap.md) | 3 個のプロファイルを作成する順序の計画（ブートストラップ） | 2 | 計画 | Design、SW、NW の 3 個のプロファイルを作成する順序の計画。9 個のフェーズから成る。フェーズごとに、次のことを記載する。<br>・作成するものと書き手<br>・置くディレクトリー<br>・合格基準<br>フェーズの主題は、次のとおりである。<br>・原文、切り分けと用語集、和訳<br>・ハーネスのコード<br>・規則の表の版 1<br>・管理 GUI とスキル<br>・例 |
| [profiles/generalization-docs-management-math.md](generalization-docs-management-math.md) | ドキュメント、マネジメント、数学のプロファイルを追加するときの一般化 | 4 | 一般化 | Docs、MG、Math の 3 個のプロファイルを追加するときの一般化。次の事項を記載する。<br>・3 個の分野の $\Pi_d$ の候補<br>・型の分離<br>・プロファイルの間の依存<br>・工程の列<br>・判定者の分類の方法<br>・変数、目的、制約（ISO 以外の発行元の資料の許諾を含む） |
| [profiles/judgment-docs-management-math.md](judgment-docs-management-math.md) | ドキュメント、マネジメント、数学のプロファイルの判定の定式化 | 4 | 定式化 | Docs、MG、Math の判定の式。次の事項を記載する。<br>・メモ書きと成果物を区別する条件<br>・計画の式<br>・出典にしきい値がない量<br>・正しさと美しさ<br>・英語の用語と Language Confusion |
| [profiles/questions-docs-management-math.md](questions-docs-management-math.md) | ドキュメント、マネジメント、数学のプロファイルについて、ユーザーに決定してもらう点 | 4 | 質問 | ユーザーに決定してもらう 12 の質問（31〜42）と、推奨。主な質問は次のとおりである。<br>・3 個の分野の規格と、本文を買う規格<br>・型、依存、工程<br>・判定 |
| [profiles/bootstrap-docs-management-math.md](bootstrap-docs-management-math.md) | Docs、MG、Math の 3 個のプロファイルと管理 GUI を作成する順序の計画（ブートストラップ） | 2 | 計画 | Docs、MG、Math の 3 個のプロファイルと、管理システムと管理 GUI の変更（決定 56、61〜63）を作成する順序の計画。次の事項を記載する。<br>・9 個のフェーズの順序<br>・フェーズ 0〜2、5〜8 の作成するもの<br>・置くディレクトリー<br>・合格基準 |
| [profiles/bootstrap-docs-management-math-code.md](bootstrap-docs-management-math-code.md) | Docs、MG、Math の計画：ハーネスのコードと、管理システムと管理 GUI のフェーズ | 4 | 計画 | メインエージェントがコードを記載するフェーズ 3、4 と、ログの出力先の式。形 A で拒否しないツールの呼出しの集合 $\Xi$ は、docs/society/guard.md にある |
| [profiles/bootstrap-docs-management-math-schedule.md](bootstrap-docs-management-math-schedule.md) | Docs、MG、Math の計画：作業の日程、資源、予算と、検査の見込み | 3 | 計画 | 計画を MG の計画 $\mathcal{P}$ の値で記載する。次の事項を記載する。<br>・作業の間の辺<br>・所要時間の三点見積り<br>・資源の量と予算<br>・クリティカルパス法（CPM）と、コストと日程の同時信頼水準（JCL）の結果<br>・成果物が記載する値（決定 57） |
| [profiles/questions-bootstrap-docs-management-math.md](questions-bootstrap-docs-management-math.md) | ブートストラップの計画の質問（決定 64〜70） | 3 | 質問 | 計画について聞いた 3 個の質問と、フェーズ 3 の設計について聞いた 4 個の質問と、選択肢の文。答えは decisions/bootstrap-docs-management-math.md にある |
| [profiles/bootstrap-docs-management-math-design.md](bootstrap-docs-management-math-design.md) | Docs、MG、Math の計画：フェーズ 3 の共通の部分の設計 | 3 | 設計 | フェーズ 3 のうち、3 個のパッケージの外の部分の設計。次の節から成る。<br>・読み込みの順序と型の条件<br>・既にあるパッケージへの変更<br>・タスクの記録と作業中への遷移<br>・管理 GUI の 3 個の画面<br>・ログの出力先<br>・試験の設計<br>・SW の工程の表の成果物<br>・重要度の分類の記録を置くディレクトリー<br>・決定した点 |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-24 | 最初の版 |
| 2026-11-24 | 決定 33〜47 に合わせて、参照するドキュメントの表と、generalization.md の節の名前を修正した |
| 2026-11-25 | bootstrap.md を追加した。題名と範囲に、計画を追加した |
| 2026-11-28 | Docs、MG、Math について、3 個のファイルを追加した。題名と範囲を、6 個のプロファイルに合わせて修正した。ファイルの表に、識別番号、題名、改訂、種類の列を追加した |
| 2026-11-28 | ISO 以外の発行元の資料の許諾の節を、judgment-docs-management-math.md から generalization-docs-management-math.md に移したので、2 個のファイルの行を修正した。和語の言い換えを、「追加する」「内容」「合格基準」の分野の標準の用語に修正した |
| 2026-11-28 | Docs、MG、Math の計画の 3 本のファイルの行を追加した。一般化、判定、質問の 3 本のファイルの改訂を、各ファイルの変更の履歴の行数に合わせた |
| 2026-11-28 | フェーズ 3 の共通の部分の設計のファイルの行と、ファイルの種類の「コードの設計」を追加した。3 個の分野のファイルの名前の規則を、「名前に docs-management-math を含む」に修正した |
| 2026-11-28 | questions-bootstrap-docs-management-math.md の行の題名と内容を、決定 67〜70 の質問の追加に合わせた。bootstrap-docs-management-math-design.md の行の節の名前を「決定した点」にした。参照するドキュメントの表に、決定 64〜70 を追加した。改訂の列の値を、各ファイルの変更の履歴の行の数に合わせた。表記のルールに従い、「からなる」を「から成る」にした。schedule.md の行の題名を、ファイルの題名に合わせた |
| 2026-11-29 | generalization-docs-management-math.md の行の改訂を 4 にし、内容に判定者の分類の方法を追加した（決定 75） |
| 2026-11-30 | generalization.md の節「出典にしきい値がない量」を分割した generalization-thresholds.md の行を追加した。generalization.md の改訂の記号を、変更の履歴の行の数に合わせた |
