# COGA の和訳をソサエティーで進める手順

和訳の規則は docs/translation/standard/ にある。ここでは、docs/translation/standard/formalization.md の $X_3$ を、ソサエティーのライターとエディターで計算する手順を書く。

## 準備

ユニットとバッチは、保存した原文から再作成できる。

```
python tools/segment/coga.py .work/sources/coga.html
python tools/segment/batch.py
```

訳し完了したバッチは docs/translation/log/W3C-COGA-JP/ にディレクトリーがある。残りのバッチは、.work/units/coga/batches.json のうち、ログのディレクトリーがないものである。

## 1 バッチの流れ

1. `waso_task` で「和訳 {batch}」のタスクを追加する。
2. `waso_compose` で翻訳のライターのコンテクストを作る。`role` は「翻訳」にする。

| stage | ファイル |
|---|---|
| 0 原則 | docs/md-ref/Official-Docs-JP/本体/ の 5 ファイル、docs/translation/standard/review.md |
| 1 方針 | docs/md-ref/glossary.md、docs/translation/standard/units.md |
| 2 資料 | バッチのユニット（.work/units/coga/{ID}.md。`#01` の付いた ID は {ID}/01.md） |

3. `instruction` には次のことを書く。
   - ユニットを順に訳し、.work/ja/W3C-COGA-JP/{ID}.md に書く。
   - ユニットごとに `python tools/check/lint.py` と `python tools/check/structure.py {原文} {訳文}` を実行し、出た箇所を修正する。
   - 用語集の外の語に当てた訳語は、docs/translation/log/W3C-COGA-JP/{batch}/terms.json に `{"en", "ja", "unit"}` の配列で書く。
   - バッチの全ての訳文を、`waso_review(kind="translation", paths=[訳文], pairs=[[原文, 訳文], …], log="docs/translation/log/W3C-COGA-JP/{batch}")` でレビューする。
   - 完了したら、回の数、各回の指摘の数、確認待ちの指摘を `waso_send` でメインエージェントに送る。
4. 結果に書かれたとおりライターを起動する。同時に実行するライターは 4 体までにする。ライター 1 体がエディターを 3 体ずつ起動するので、同時に動くサブエージェントは 16 体に収まる。

## バッチを閉じるとき

メインエージェントは、ライターのメッセージを受け取ったら次を行う。

1. レビューが「確認待ち」なら、残った指摘の修正を 1 件ずつ確認する。
2. `python tools/check/terms.py` で、用語集の訳語が入っているかを確認する。
3. 訳文を docs/md-ref/W3C-COGA-JP/ の同じパスに置く。
4. `waso_done` でタスクを閉じる。

全てのバッチを閉じたら、formalization.md の 6 項目を確認し、`waso_report` で結果を報告する。
