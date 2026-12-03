# 指示書

[和訳の手順](../standard/README.md)を、各エージェントが読んで動ける形にしたものである。メインエージェントは翻訳エージェントに translator.md を、翻訳エージェントはレビューエージェントに reviewer.md を、判定エージェントに judge.md を読ませる。プロンプトには、指示書のファイル名と入力の値を書く。

| 指示書 | 読むエージェント | 元にした手順 |
|---|---|---|
| [translator.md](translator.md) | 翻訳エージェント | [原文の分割の方法と訳し方](../standard/units.md)、[レビュー](../standard/review.md)の手順と終了条件 |
| [reviewer.md](reviewer.md) | レビューエージェント | [レビュー](../standard/review.md)のルール、指摘の書き方、観点ごとのレビュー |
| [judge.md](judge.md) | 判定エージェント | [レビュー](../standard/review.md)の手順 |
