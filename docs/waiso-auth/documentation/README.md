# documentation：waiso-for-docs の設計の一覧

## 範囲

このディレクトリーには、ドキュメントを審査するプロファイル waiso-for-docs の設計を置く。[decisions.md](../decisions.md) の決定 24 の置き方に従い、このディレクトリーを docs/waiso-auth の下に置く。このファイルは、このディレクトリーのファイルの一覧である。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [decisions/docs-management-math.md](../decisions/docs-management-math.md) | Docs のプロファイルに関わる決定 49、52、53、54、57、60 |
| [profiles/generalization-docs-management-math.md](../profiles/generalization-docs-management-math.md) | 3 個のプロファイルを追加するときの一般化 |
| [survey/docs-standards.md](../survey/docs-standards.md) | Docs の規格の調査 |

## ファイル

識別番号は、このディレクトリーを起点にしたパスである。改訂の記号は、各ドキュメントの変更の履歴の行の数である。





表の行は、参照する順に列挙する。

| 識別番号 | 題名 | 改訂 | 種類 | 内容 |
|---|---|---|---|---|
| documentation/README.md | documentation：waiso-for-docs の設計の一覧 | 2 | 一覧 | このディレクトリーのファイルの一覧 |
| documentation/README.md | documentation：waiso-for-docs の設計の一覧 | 5 | 一覧 | このディレクトリーのファイルの一覧 |
| [documentation/formalization.md](formalization.md) | プロファイル Docs の定式化 | 3 | 定式化 | プロファイル Docs の式。次の事項を記載する。<br>・規格<br>・成果物の型と必須の項目 $R(y)$<br>・成果物の条件 $\mathrm{deliv}(\delta)$<br>・判定者<br>・既にある成果物の type |
| [documentation/checks.md](checks.md) | Docs の検査としきい値の定義 | 3 | 定式化 | 次の事項を記載する。<br>・10 個の検査の入力<br>・kind<br>・違反の式<br>・しきい値 $\Theta^{0}_{\text{Docs}}$ |
| [documentation/rule-candidates.md](rule-candidates.md) | Docs の規則の候補 | 3 | 規則の候補 | 47 個の規則の候補（WI-1〜WI-47）。各候補は、次の事項を有する。<br>・規格と箇条<br>・水準<br>・判定者<br>・対象<br>・検査 |
| [documentation/process.md](process.md) | Docs の工程と成果物の表 | 2 | 工程の表 | Docs の工程と成果物の表。各レビューで求める成熟度 |
| [documentation/design.md](design.md) | waiso_for_docs の設計 | 4 | 設計 | パッケージ waiso_for_docs の設計。次の節から成る。<br>・モジュールの構成<br>・既にあるコードとの接続<br>・検査ごとの設計<br>・成果物の条件の計算<br>・外部のツール<br>・試験の設計<br>・確認する点 |
| [documentation/design-tests.md](design-tests.md) | waiso_for_docs の試験の設計 | 1 | 設計 | design.md の節「試験の設計」を分割したもの |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-28 | 最初の版 |
| 2026-11-28 | ファイルの表に、題名、改訂、種類の列を追加した |
| 2026-11-28 | formalization.md の節の名前と、規則の ID の群を修正した。ファイルの表に、次の 3 個の列を追加した。<br>・題名<br>・改訂<br>・種類 |
| 2026-11-28 | design.md の行を追加した |
| 2026-11-28 | 改訂の列の値を、各ファイルの変更の履歴の行の数に合わせた。次の 6 本のファイルの行を修正した。<br>・検査の名前に接頭辞 docs- を付けた 4 本のファイル<br>・process.md<br>・このファイル<br>design.md の行の節の名前を、design.md の節の名前に合わせた。表記のルールに従い、「からなる」を「から成る」にした |
| 2026-11-28 | design.md を実装に合わせて改訂したので、ファイルの表の design.md の行とこのファイルの行で、改訂の値を更新した。レビューの指摘に従い、formalization.md、checks.md、rule-candidates.md の行の並びを箇条書にし、行の順の文の主語を記載した |
| 2026-11-30 | design.md の節「試験の設計」を分割した design-tests.md の行を追加した。design.md の改訂の記号を、変更の履歴の行の数に合わせた |
