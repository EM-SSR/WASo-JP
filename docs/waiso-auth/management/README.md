# management：waiso-for-management の設計の一覧

## 範囲

このディレクトリーには、計画を審査し、大規模言語モデル（LLM）が立てた計画を修正させるプロファイル waiso-for-management の設計を置く。このファイルは、このディレクトリーのファイルの一覧である。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [decisions/docs-management-math.md](../decisions/docs-management-math.md) | ユーザーの決定。MG（マネジメント）のプロファイルに関わる決定は、50、52、53、54、55、56、57 である |
| [profiles/generalization-docs-management-math.md](../profiles/generalization-docs-management-math.md) | 3 個のプロファイルを追加するときの一般化 |
| [survey/management-standards.md](../survey/management-standards.md) | 計画の規格の調査 |

## ファイル

識別番号は、このディレクトリーを起点にしたパスである。改訂の記号は、各ドキュメントの変更の履歴の行の数である。





| 識別番号 | 題名 | 改訂 | 種類 | 内容 |
|---|---|---|---|---|
| management/README.md | management：waiso-for-management の設計の一覧 | 2 | 一覧 | このディレクトリーのファイルの一覧 |
| management/README.md | management：waiso-for-management の設計の一覧 | 7 | 一覧 | このディレクトリーのファイルの一覧 |
| [management/formalization.md](formalization.md) | プロファイル MG の定式化 | 3 | 定式化 | プロファイル MG の式。次の節から成る。<br>・規格<br>・成果物の形式と型<br>・工程の列<br>・成果物と成熟度<br>・ほかのファイルへの変更 |
| [management/checks.md](checks.md) | MG の計画の式、検査、計画を修正する手順 | 3 | 定式化 | 計画の式と、13 個の検査。次の節から成る。<br>・計画<br>・計画の量<br>・検査<br>・計画を修正する手順 |
| [management/rules.md](rules.md) | MG の規則、既定の値、レビューの合格基準 | 5 | 規則 | 規則の表に書く 41 個の行（WR-1〜WR-41）と、しきい値と、成果物が書く計算の値。次の節から成る。<br>・規則<br>・既定の値と、成果物が書くしきい値と、計算の値<br>・レビューの合格基準と決定 |
| [management/design.md](design.md) | waiso_for_management の設計 | 3 | 設計 | パッケージ waiso_for_management の設計。次の節から成る。<br>・モジュールの構成<br>・計画のデータ<br>・既にあるコードとの接続<br>・検査ごとの設計<br>・テーラリングの表<br>・試験の設計<br>・確認する点 |
| [management/process.md](process.md) | MG の工程と成果物の表 | 1 | 工程の表 | 13 個のレビューの列を持つ成果物の表と、各行の値を選択した理由。次の節から成る。<br>・表の読み方（列、レビュー、成熟度、表 F-1 の印の確認、根拠の水準）<br>・共通の行<br>・成果物の表<br>・レビューと成熟度を選択した理由<br>・レビューに出さない成果物<br>・確認する点 |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-28 | 最初の版 |
| 2026-11-28 | ファイルの表に、題名、改訂、種類の列を追加した |
| 2026-11-28 | rules.md の行に、規則の ID の範囲と、成果物が書く計算の値を書いた。ファイルの表に、次の 3 個の列を追加した。<br>・題名<br>・改訂<br>・種類 |
| 2026-11-28 | design.md の行を追加した |
| 2026-11-28 | design.md の行の節の名前を「テーラリングの表」にした。全ての行の改訂を、各ファイルの変更の履歴の行の数に合わせた |
| 2026-11-28 | process.md の行を追加した |
| 2026-11-28 | レビューの指摘に従い、rules.md の行の題名と節の名前を、rules.md の題名と節の名前に合わせた。MG の元の用語を書いた。rules.md と design.md の行の節の名前を、各ファイルの節の名前に合わせた。表記のルールに従い、「からなる」を「から成る」にした |
| 2026-11-28 | design.md を実装に合わせて改訂したので、ファイルの表の design.md の行とこのファイルの行で、改訂の値を更新した |
