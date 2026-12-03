# WAISO を作成する順序の計画（ブートストラップ）

メインエージェントとサブエージェントは、前のフェーズの成果物で次のフェーズを確認しながら、WAISO を作成する。各フェーズが作成するものの式は [formalization.md](formalization.md) にある。

次の表は、フェーズごとの成果物と、その確認の方法である。

| フェーズ | 作成するもの | 確認の方法 |
|---|---|---|
| 0 | src/WAISO-harness の骨組み：<br>- $\Sigma$ の表<br>- MCP（Model Context Protocol）のツール<br>- plugins.py への登録 | `tools/list` に WAISO のツールが出る |
| 1 | 和訳。$T$ と $V$ の版 1 を作成し、無料の範囲（目次、適用範囲、用語と定義）を箇条ごとのユニットに分割して qmd（Quarto の Markdown）に訳す | W3C の Making Content Usable for People with Cognitive and Learning Disabilities（COGA。認知と学習に障害がある人に向けたガイド）を和訳したときと同じ 6 項目のテスト（[docs/translation/standard/formalization.md](../translation/standard/formalization.md)「テストの項目」）。Quarto の描画が通る |
| 2 | $Q$ の版 1。規格ごとの群に分類してサブエージェントが記載し、人間が承認する | 全ての $q$ が $(s, c, \ell)$ を有する。強いルールのテストの各種類に、規則が 1 件以上ある |
| 3 | 強いルールのテストの実装 | 違反を追加した例と、違反のない例の両方で、テストの種類ごとに判定が合う |
| 4 | WASo-organize-harness の工程モデルを一般化したものと、WAISO の工程の表 | メインエージェントが ECSS（欧州宇宙標準化協力機構）の表を WASo-organize-harness に提供する。WASo-organize-harness は、変更の前と同じ工程と成果物の状態を返す。WAISO の表では、$\mathrm{pass}(k)$ を確認する |
| 5 | 管理 GUI（グラフィカルユーザーインターフェース）に、規格、規則、工程のビューと、承認を待つ操作の一覧を追加する | 各ビューの件数が、API（アプリケーションプログラミングインターフェース）の値と一致する |
| 6 | スキルの SKILL.md を記載し、スキルを work とグローバルに登録する | 新しいセッションでスキルが参照できる |
| 7 | 小さな回路（電源と発光ダイオード（LED）など）を、システム要求レビュー（SRR）から詳細設計レビュー（CDR）まで通す | 成果物が全て承認か除外になり、$\mathrm{pass}(\mathrm{CDR})$ が真になる |

フェーズ 0 と 1 は並行して進められる。フェーズ 2 は $T$ を使用するので、フェーズ 1 の後に置く。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-30 | 語彙を分野の標準の用語に修正した。この節を追加した |
