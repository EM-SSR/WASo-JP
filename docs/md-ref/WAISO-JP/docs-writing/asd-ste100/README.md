# ASD-STE100 の原文のユニットの一覧

## 範囲

このディレクトリーには、ASD-STE100 の購入した本文から取り出した、原文のユニットを置く。ASD-STE100 の表題は「Simplified Technical English」で、版は Issue 9（2025-01）である。原文は、決定 52 で入手した PDF から pdftotext で取り出したテキスト（.work/waiso-auth/purchased/text/ASD-STE100_ISSUE9.txt）である。ユニットにした範囲は、translation-docs-management-math.md にある。分け方は、tools/segment/docs-management-math-standards.md にある。和訳は、既定では作らない（決定 64）。和訳したユニットがあるときは、ユニットごとの和訳の理由を、節「一覧」の後に書く。

1 ユニットを 1 ファイルにした。ファイル名は「ユニットの ID.en.md」である。ファイルの先頭のコメントには、次の値を書いた。

- ユニットの ID
- 種類
- 語数
- 原文の行の範囲

ユニットは 67 個ある。全てを直下に置くと、要素が 32 個を超える（構造の規則 D-2）。そのため、目次、箇条、附属書、節ごとにディレクトリーを分けた。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [Docs、MG、Math の規格の原文の範囲](../../../../waiso/translation-docs-management-math.md) | ユニットにした範囲と、検査と規則が根拠にする節 |
| [docs-management-math-standards.md](../../../../../tools/segment/docs-management-math-standards.md) | 原文をユニットに分ける方法 |
| [WAISO-JP の内容の一覧](../../../../md-ref/WAISO-JP/README.md) | 購入した本文のユニットの置き方 |

## 一覧

<!-- ユニットの一覧の始まり。tools/segment/md_ref_units.py が書き直す -->

| ディレクトリー | 最初のユニット | 最後のユニット | ユニットの数 |
|---|---|---|---:|
| [front-matter/](front-matter/README.md) | toc | general-introduction#02 | 3 |
| [section-1/](section-1/README.md) | section-1 | rule-1.14 | 16 |
| [section-2/](section-2/README.md) | section-2 | rule-2.2 | 3 |
| [section-3/](section-3/README.md) | section-3 | rule-3.7 | 8 |
| [section-4/](section-4/README.md) | section-4 | rule-4.5 | 6 |
| [section-5/](section-5/README.md) | section-5 | rule-5.5 | 6 |
| [section-6/](section-6/README.md) | section-6 | rule-6.6 | 7 |
| [section-7/](section-7/README.md) | section-7 | rule-7.3 | 4 |
| [section-8/](section-8/README.md) | section-8 | rule-8.7 | 8 |
| [section-9/](section-9/README.md) | section-9 | rule-9.4#02 | 6 |

<!-- ユニットの一覧の終わり -->

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-29 | 最初の版 |
