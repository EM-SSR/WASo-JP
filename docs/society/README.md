# society：エージェントソサエティーの設計の一覧

## 範囲

このディレクトリーには、スキル WASo-JP harness（エージェントソサエティー）の設計を置く。このファイルは、このディレクトリーのファイルとディレクトリーの一覧である。実装は src/WASo-JP-harness にある。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [../waiso-auth/README.md](../waiso-auth/README.md) | WAISO-Auth の設計の一覧。WAISO-Auth は、このディレクトリーの管理システムにプラグインとしてつながる |
| [../../src/WASo-JP-harness/gui/README.md](../../src/WASo-JP-harness/gui/README.md) | 管理 GUI のファイルの一覧 |

## ファイルとディレクトリー

識別番号は、docs/society を起点にしたパスである。ディレクトリーの行では、識別番号の列にディレクトリーのパスを記載し、内容の列に中のファイルの説明を記載する。ドキュメントは、ディレクトリーの中にあるものも、1 本ずつ行に載せる。改訂の記号は、ドキュメントの変更の履歴の表にある行の数である。変更の履歴がないドキュメントの改訂の記号は、1 である。

参照する順に列挙する。

| 識別番号 | 題名 | 改訂 | 種類 | 内容 |
|---|---|---|---|---|
| README.md | society：エージェントソサエティーの設計の一覧 | 6 | 一覧 | このディレクトリーのファイルとディレクトリーの一覧 |
| [generalization.md](generalization.md) | エージェントソサエティーのスキル：要件の一般化と、ユーザーに決定してもらう点 | 1 | 一般化 | 要件をコンテクストエンジニアリングの一つの問題にまとめた一般化と、ユーザーへの質問。材料は survey/ の 7 本の調査である |
| [generalization-review-criteria.md](generalization-review-criteria.md) | エージェントソサエティーのスキル：レビューの基準のずれ | 1 | 一般化 | generalization.md の節「検閲のルールの運用：レビューの基準のずれ」を分割したもの |
| [decisions.md](decisions.md) | ユーザーの決定 | 1 | 決定 | generalization.md の質問への、2026-11-16 の決定 |
| [formalization.md](formalization.md) | エージェントソサエティーのスキルの定式化 | 4 | 定式化 | 次の式を規定する。<br>・記号<br>・ルールの分類の方法<br>・メッセージと検閲<br>・コンテクストの組立て<br>・状態機械の積と状態の図<br>・フックと強制<br>・記録の概要<br>・エディターの数の最大値と終了<br>・ブートストラップ<br>和訳への適用は、formalization-translation.md にある |
| [formalization-translation.md](formalization-translation.md) | エージェントソサエティーのスキルの定式化：和訳への適用 | 1 | 定式化 | formalization.md の節「和訳への適用」を分割したもの |
| [state-machine.md](state-machine.md) | エージェントソサエティーの状態機械、記録、API の定式化 | 7 | 定式化 | 次の式と表を規定する。<br>・状態機械ごとの状態と遷移<br>・サーバープッシュによる状態の表示と、それに使用する記録の値<br>・記録 $\Sigma$ の表<br>・管理システムの API |
| [canary.md](canary.md) | エディターとジャッジのカナリアの定式化 | 1 | 定式化 | 次の式と表を規定する。<br>・エディターのカナリアと、job の有効性<br>・提出の前のカナリアの除去<br>・ジャッジのカナリアと、判定を採る条件<br>・生成的カナリアの作成の方法と採否 |
| [stats.md](stats.md) | 状態のデータベースの統計の定式化 | 1 | 定式化 | 統計の 7 個のビューの式、GET /api/stats、管理 GUI の統計のビュー |
| [instance.md](instance.md) | 管理システムの起動ごとの状態とポートの定式化 | 2 | 定式化 | 状態のディレクトリーとポートの読み方、サーバーのポートの選択の方法、自分のサーバーの判定 |
| [chat.md](chat.md) | 人間との対話の定式化 | 1 | 定式化 | 次の式と表を規定する。<br>・人間に向けた文の対象、検査（ラテン文字の語、敬語の水準、敬語の誤用）、監視の状態<br>・終了の制限と、差戻しの理由<br>・待機の返る条件<br>・終わりの通知でサブエージェントを終了にする条件 |
| [guard.md](guard.md) | エージェントソサエティーのアクセス制御と、ツールの呼出しを拒否する条件の定式化 | 8 | 定式化 | 停止したエージェントが呼ぶツールの拒否と、人間だけが実行できる操作へのアクセス制御（形 A と形 B）。形 A で拒否しないツールの呼出しの集合 |
| [guard-exempt.md](guard-exempt.md) | 形 A で拒否しないツールの呼出しの定式化 | 1 | 定式化 | 形 A で拒否しない呼出しの集合 $\Xi$ の式と、$\Xi$ の呼出しが人間の操作のイベントを起こさない理由 |
| [design.md](design.md) | 管理システムと管理 GUI の設計（フェーズ 4） | 4 | 設計 | フェーズ 4 で記載するソフトウェア設計ドキュメント（SDD）のうち、最初に参照するファイル。モジュールの構成、ソフトウェア（SW）の工程の表の成果物、重要度の分類の記録、承認する点 |
| [design-records.md](design-records.md) | 記録とサーバープッシュの設計（フェーズ 4） | 2 | 設計 | 変える表と追加する表、遷移の記録を記載するトリガー、書き込みの回数、GET /api/events |
| [design-operations.md](design-operations.md) | 3 個の操作の設計（フェーズ 4） | 2 | 設計 | エージェントの停止、根拠の説明の要求、変更の取消しを起こす関数と API |
| [design-guard.md](design-guard.md) | アクセス制御の設計（フェーズ 4） | 3 | 設計 | 形 A と形 B の関数のモジュール、入出力、呼び出す順序 |
| [design-gui.md](design-gui.md) | 管理 GUI の設計（フェーズ 4） | 1 | 設計 | サーバープッシュ（SSE、Server-Sent Events）の受信、ペアリング、可視化の 5 個の表示、3 個の操作の画面 |
| [design-trial.md](design-trial.md) | 管理 GUI の試験の設計（フェーズ 4） | 2 | 設計 | 試験の記録、API、試験の画面、人間の手順 |
| [design-tests.md](design-tests.md) | 合格基準を確認する試験の設計（フェーズ 4） | 4 | 設計 | 合格基準の 6 個の条件ごとの試験の入力と期待する結果 |
| [design-tests-javascript.md](design-tests-javascript.md) | 合格基準を確認する試験の設計：管理 GUI の JavaScript の試験 | 1 | 設計 | design-tests.md の節「管理 GUI の JavaScript の試験」を分割したもの |
| [prompts/surveyor.md](prompts/surveyor.md) | 先行研究の調査エージェントの指示書 | 1 | 指示 | 先行研究を調査するサブエージェントへの指示。調査のドキュメントの節の構成を規定する |
| [prompts/topics/claude-code.md](prompts/topics/claude-code.md) | Claude Code の機能でスキルを実装できる範囲（調査の指示） | 1 | 指示 | survey/claude-code.md の調査の指示 |
| [prompts/topics/context-order.md](prompts/topics/context-order.md) | コンテクストの連結を調査するための指示 | 1 | 指示 | survey/context-order.md の調査の指示 |
| [prompts/topics/discourse-structure.md](prompts/topics/discourse-structure.md) | 文章のまとまりと、ファイルとディレクトリーへの分割の方法（調査の指示） | 1 | 指示 | survey/discourse-structure.md の調査の指示 |
| [prompts/topics/lexical-check.md](prompts/topics/lexical-check.md) | ジャーゴンと禁止語句を検出する方法（調査の指示） | 1 | 指示 | survey/lexical-check.md の調査の指示 |
| [prompts/topics/organization.md](prompts/topics/organization.md) | エージェントの組織と通信（調査の指示） | 1 | 指示 | survey/organization.md の調査の指示 |
| [prompts/topics/oversight.md](prompts/topics/oversight.md) | 人間による監視とエージェントの相互監視（調査の指示） | 1 | 指示 | survey/oversight.md の調査の指示 |
| [prompts/topics/visualization.md](prompts/topics/visualization.md) | エージェントの状態を可視化し、コンテクストを監視して編集する画面（調査の指示） | 1 | 指示 | survey/visualization.md の調査の指示 |
| [survey/claude-code.md](survey/claude-code.md) | Claude Code の機能でスキルを実装できる範囲の調査 | 1 | 調査 | prompts/topics/claude-code.md の指示による調査の結果 |
| [survey/claude-code-open-points.md](survey/claude-code-open-points.md) | Claude Code の機能でスキルを実装できる範囲の調査：これから確認する点 | 1 | 調査 | survey/claude-code.md の節「これから確認する点」を分割したもの |
| [survey/context-order.md](survey/context-order.md) | コンテクストの連結の順序と強調：先行研究の調査 | 1 | 調査 | prompts/topics/context-order.md の指示による調査の結果 |
| [survey/context-order-open-points.md](survey/context-order-open-points.md) | コンテクストの連結の順序と強調の先行研究：これから確認する点 | 1 | 調査 | survey/context-order.md の節「これから確認する点」を分割したもの |
| [survey/discourse-structure.md](survey/discourse-structure.md) | 文章のまとまりとファイルの分割の方法の先行研究 | 1 | 調査 | prompts/topics/discourse-structure.md の指示による調査の結果 |
| [survey/discourse-structure-open-points.md](survey/discourse-structure-open-points.md) | 文章のまとまりとファイルの分割の方法の先行研究：これから確認する点 | 1 | 調査 | survey/discourse-structure.md の節「これから確認する点」を分割したもの |
| [survey/lexical-check.md](survey/lexical-check.md) | ジャーゴンと禁止語句の検出の先行研究 | 1 | 調査 | prompts/topics/lexical-check.md の指示による調査の結果 |
| [survey/lexical-check-open-points.md](survey/lexical-check-open-points.md) | ジャーゴンと禁止語句の検出の先行研究：これから確認する点 | 1 | 調査 | survey/lexical-check.md の節「これから確認する点」を分割したもの |
| [survey/organization.md](survey/organization.md) | エージェントの組織と通信：先行研究の調査 | 1 | 調査 | prompts/topics/organization.md の指示による調査の結果 |
| [survey/organization-open-points.md](survey/organization-open-points.md) | エージェントの組織と通信の先行研究：これから確認する点 | 1 | 調査 | survey/organization.md の節「これから確認する点」を分割したもの |
| [survey/oversight.md](survey/oversight.md) | 人間による監視と、エージェントの相互監視の先行研究 | 1 | 調査 | prompts/topics/oversight.md の指示による調査の結果 |
| [survey/oversight-open-points.md](survey/oversight-open-points.md) | 人間による監視と、エージェントの相互監視の先行研究：これから確認する点 | 1 | 調査 | survey/oversight.md の節「これから確認する点」を分割したもの |
| [survey/visualization.md](survey/visualization.md) | エージェントの状態の可視化と、コンテクストを監視して編集する画面：先行研究の調査 | 1 | 調査 | prompts/topics/visualization.md の指示による調査の結果 |
| [survey/visualization-open-points.md](survey/visualization-open-points.md) | エージェントの状態の可視化の先行研究：これから確認する点 | 1 | 調査 | survey/visualization.md の節「これから確認する点」を分割したもの |
| log/ | レビューの記録 | なし | 記録 | このディレクトリーのドキュメントをレビューした記録。formalization/、generalization/、prompts/、survey/ の下に、回ごとの指摘と判定の JSON を置く |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-28 | 最初の版 |
| 2026-11-28 | chat.md を追加した。formalization.md の改訂の記号を 2 にした。prompts/topics/ と survey/ のファイルを、1 本ずつ行に載せた |
| 2026-11-28 | フェーズ 4 の設計の 7 本のファイル（design.md、design-records.md、design-operations.md、design-guard.md、design-gui.md、design-trial.md、design-tests.md）を追加した |
| 2026-11-29 | canary.md、stats.md、instance.md、guard-exempt.md を追加した。formalization.md、state-machine.md、guard.md の改訂の記号を、変更の履歴の行の数に合わせた |
| 2026-11-30 | 構造の規則 F-1 の字数の最大値を超えたので、節を分割した次の 8 本のファイルを追加した。<br>・formalization-translation.md<br>・generalization-review-criteria.md<br>・survey/ の claude-code、discourse-structure、lexical-check、organization、oversight、visualization の -open-points.md<br>formalization.md の改訂の記号を、変更の履歴の行の数に合わせた |
| 2026-11-30 | 構造の規則 F-1 の字数の最大値を超えたので、節を分割した design-tests-javascript.md と survey/context-order-open-points.md の行を追加した |
