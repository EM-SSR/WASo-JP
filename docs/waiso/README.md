# waiso：電子回路を設計するハーネス WAISO の設計の一覧

このディレクトリーのドキュメントは、電子回路を規格に沿って設計するハーネス WAISO の設計である。WAISO は、WASo-JP harness の管理システムにプラグインとしてつながる。

次の表は、このディレクトリーにあるファイルとディレクトリーの内容である。

| パス | 内容 |
|---|---|
| [requirements.md](requirements.md) | WAISO の要件。使用する 20 本の規格、設計書の要素と規格の対応、作業の順序 |
| [generalization.md](generalization.md) | 要件の一般化。規格の集合からハーネス $(T, Q, \Phi, \Delta, M)$ を作成する問題、要件ごとの帰結、調査結果どうしのトレードオフ |
| [generalization-tradeoffs.md](generalization-tradeoffs.md) | generalization.md の節「調査結果どうしのトレードオフ」を分割したもの |
| [questions.md](questions.md) | 調査で答えが出ず、ユーザーに決定してもらう点 |
| [decisions.md](decisions.md) | questions.md の論点について決定された点 |
| [formalization.md](formalization.md) | WAISO の動作を規定する式 |
| [translation.md](translation.md) | 規格の和訳の手順 |
| [translation-unit-counts.md](translation-unit-counts.md) | 規格の原文を分割したユニットの数、語数、バッチの数 |
| [bootstrap.md](bootstrap.md) | WAISO を作成する順序と、フェーズごとの確認の方法 |
| [survey/](survey/README.md) | 要件を一般化するための先行研究の調査 |
| [rules/](rules/README.md) | WAISO の規則の集合 $Q$。規格の群ごとの規則の表 |
| [log/](log/README.md) | 作業の記録。レビューごとの記録、和訳の用語の記録、和訳の検査の結果と、版 2 で修正する訳文の一覧を置く |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-30 | generalization.md の節を分割した generalization-tradeoffs.md の行を追加した |
