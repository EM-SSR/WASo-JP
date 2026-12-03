# formalization：WAISO-Auth の定式化のファイルの一覧

## 範囲

このディレクトリーのファイルは、[一般化した問題](../generalization.md)と[ユーザーの決定](../decisions.md)から、WAISO-Auth の部分の動作のうち、分野によらない動作を式で規定する。この式について、ユーザーに決定してもらう質問も、このディレクトリーに置く。分野のプロファイルの式は、分野のディレクトリー（documentation/、pcb/、cad/、design/、software/、neuralware/、management/、math/）にある。Docs、MG、Math の判定の式は、[profiles/judgment-docs-management-math.md](../profiles/judgment-docs-management-math.md) にあり、3 個の分野のディレクトリーの定式化がその式を引く。プロファイルを追加するときの一般化は、[profiles/](../profiles/README.md) にある。「決定 N」は decisions.md の決定である。「WAISO の決定 N」は [docs/waiso/decisions.md](../../waiso/decisions.md) の決定である。式は、[WAISO の式](../../waiso/formalization.md)と [WASo-JP harness の式](../../society/formalization.md)から変える点だけを書く。作る順序は [bootstrap.md](../bootstrap.md) にある。調査は [survey/](../survey/README.md) にある。本文では、調査のファイルへのリンクと「節の名前」で調査を引く。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [../generalization.md](../generalization.md) | 一般化した問題と、記号と略語の表 |
| [../profiles/README.md](../profiles/README.md) | 6 個のプロファイルを追加するときの一般化と質問 |
| [../decisions.md](../decisions.md) | ユーザーの決定 |
| [../../waiso/formalization.md](../../waiso/formalization.md)、[../../society/formalization.md](../../society/formalization.md) | WAISO の式と、WASo-JP harness の式 |

## ファイル

分野によらない式とその質問をこのディレクトリーに置き、分野のプロファイルの式を分野のディレクトリーに置く（決定 24）。識別番号は、docs/waiso-auth を起点にしたパスである。改訂の記号は、各ドキュメントにある変更の履歴の行数で、変更の履歴がないドキュメントでは 1 である。

| 識別番号 | 題名 | 改訂 | 種類 | 内容 |
|---|---|---|---|---|
| formalization/README.md | formalization：WAISO-Auth の定式化のファイルの一覧 | 6 | 一覧 | このディレクトリーのファイルの一覧 |
| [formalization/symbols.md](symbols.md) | formalization の定式化に共通の記号と略語 | 1 | 記号 | 定式化に共通の記号と略語の表 |
| [formalization/tree.md](tree.md) | WAISO-Auth の部分の構成の定式化 | 2 | 定式化 | 次の式を規定する。<br>・依存の木<br>・部分のパッケージとドキュメントの場所<br>・部分の間の型<br>・プロファイルの祖先と型の制約<br>・成果物の型と適用する規則<br>・読み込みの順序<br>・ツールを置く部分 |
| [formalization/review.md](review.md) | WAISO-Auth の審査の定式化 | 3 | 定式化 | 次の式を規定する。<br>・判定の値と所見<br>・成果物が書くしきい値<br>・分類と扱い<br>・判定者と、成熟度で変わる判定者<br>・反論<br>・レビューを通る条件<br>・許諾<br>・コンテクストの組立て |
| [formalization/gui.md](gui.md) | WAISO-Auth の管理 GUI の定式化 | 1 | 定式化 | 管理 GUI のビューと、件数の式 |
| [formalization/gui-usability.md](gui-usability.md) | 管理 GUI の操作しやすさの定式化 | 5 | 定式化 | 管理 GUI の合格基準 $\mathrm{pass}(G)$ と試験の手順、サーバープッシュ（Server-Sent Events、SSE）による状態の表示の遅延時間の最大値 |
| [formalization/gui-visualization.md](gui-visualization.md) | 完全情報を可視化する管理 GUI の定式化 | 1 | 定式化 | 管理 GUI が記録 $\Sigma$ の全ての状態を見せる条件 $\mathrm{full}(G)$、今のビューとの対応、追加する表示 |
| [formalization/gui-usability-questions.md](gui-usability-questions.md) | 管理 GUI の操作しやすさについて、ユーザーに決定してもらう点 | 3 | 質問 | 管理 GUI の質問 43〜45 と、推奨 |
| [formalization/gui-operations.md](gui-operations.md) | 管理 GUI の操作の状態遷移の定式化 | 5 | 定式化 | 決定 61 で管理 GUI に追加する 3 個の操作（エージェントの停止、根拠の説明の要求、変更の取消し（ロールバック））の状態遷移と、記録に残る値 |

分野のディレクトリーにある定式化は、次のとおりである。

| 識別番号 | 題名 | 改訂 | 種類 | 内容 |
|---|---|---|---|---|
| [pcb/formalization.md](../pcb/formalization.md) | プロファイル PCB の定式化 | 1 | 定式化 | プロファイル PCB |
| [cad/formalization.md](../cad/formalization.md) | プロファイル CAD の定式化 | 2 | 定式化 | プロファイル CAD。次の事項を書く。<br>・規格<br>・成果物の形式と FreeCAD での作り方<br>・検査<br>・解析の報告書の検査<br>・工程と成果物 |
| [design/formalization.md](../design/formalization.md) | プロファイル Design の定式化 | 2 | 定式化 | プロファイル Design |
| [software/formalization.md](../software/formalization.md) | プロファイル Software の定式化 | 2 | 定式化 | プロファイル Software |
| [neuralware/formalization.md](../neuralware/formalization.md) | プロファイル Neuralware の定式化 | 2 | 定式化 | プロファイル Neuralware |
| [documentation/formalization.md](../documentation/formalization.md) | プロファイル Docs の定式化 | 3 | 定式化 | プロファイル Docs。次の事項を書く。<br>・規格<br>・成果物の型と必須の項目<br>・成果物の条件<br>・既にある成果物の type |
| [management/formalization.md](../management/formalization.md) | プロファイル MG の定式化 | 3 | 定式化 | プロファイル MG。次の事項を書く。<br>・規格<br>・成果物の形式と型<br>・工程の列<br>・成果物と成熟度 |
| [math/formalization.md](../math/formalization.md) | プロファイル Math の定式化 | 3 | 定式化 | プロファイル Math。次の事項を書く。<br>・Software との関係<br>・成果物の形式と型<br>・正しさと美しさ<br>・定理と形式の証明 |

## 記号と略語

このディレクトリーの定式化に共通の記号と略語の表は、[symbols.md](symbols.md) にある。ほかのファイルが「README.md の表」と書いて引く記号も、この表にある。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 記録なし | 最初の版。日付ごとの変更の記録はない |
| 2026-11-28 | 範囲、参照するドキュメント、変更の履歴の節を追加した。ファイルの表に、識別番号、題名、改訂、種類の列を追加した。gui-usability.md、gui-usability-questions.md と、design、software、neuralware の定式化の行を追加した。範囲に、式についての質問を追加した。題名に、一覧と共通の記号を示した |
| 2026-11-28 | gui-operations.md と、documentation、management、math の定式化の行を追加した。範囲の分野のディレクトリーに、3 個の分野を追加した。記号の表に、$d_{\mathrm{type}}(\delta)$ と $x(\delta, k)$ を追加した |
| 2026-11-28 | gui-usability.md を、操作しやすさと完全情報の可視化の 2 本に分割した。gui-visualization.md の行を追加し、gui-usability.md の行の内容と改訂を修正した。gui-operations.md と gui-usability-questions.md の行の題名と改訂を、各ファイルに合わせた。gui-operations.md の行の操作の名前を、決定 61 の名前にした |
| 2026-11-28 | 1 ファイルに一つの主題を書くため、記号と略語の表を symbols.md に移し、標題を一覧だけにした |
| 2026-11-28 | 改訂の列の値を、各ファイルの変更の履歴の行の数に合わせた。値を修正したのは、このファイル、review.md、gui-usability.md と、documentation、management、math の定式化の行である |
