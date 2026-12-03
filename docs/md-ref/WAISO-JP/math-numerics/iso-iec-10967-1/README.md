# ISO/IEC 10967-1 の原文のユニットの一覧

## 範囲

このディレクトリーには、ISO/IEC 10967-1 の購入した本文から取り出した、原文のユニットを置く。ISO/IEC 10967-1 の表題は「Information technology — Language independent arithmetic — Part 1: Integer and floating point arithmetic」で、版は 2012（第 2 版）である。原文は、決定 52 で入手した PDF から pdftotext で取り出したテキスト（.work/waiso-auth/purchased/text/ISO_IEC_10967-1_2012(en).txt）である。ユニットにした範囲は、translation-docs-management-math.md にある。分け方は、tools/segment/docs-management-math-standards.md にある。和訳は、既定では作らない（決定 64）。和訳したユニットがあるときは、ユニットごとの和訳の理由を、節「一覧」の後に書く。

1 ユニットを 1 ファイルにした。ファイル名は「ユニットの ID.en.md」である。ファイルの先頭のコメントには、次の値を書いた。

- ユニットの ID
- 種類
- 語数
- 原文の行の範囲

ユニットは 43 個ある。全てを直下に置くと、要素が 32 個を超える（構造の規則 D-2）。そのため、目次、箇条、附属書、節ごとにディレクトリーを分けた。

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
| [front-matter/](front-matter/README.md) | toc | toc | 1 |
| [clause-1/](clause-1/README.md) | 1 | 1 | 1 |
| [clause-4-1/](clause-4-1/README.md) | 4 | 4.1.6 | 8 |
| [clause-4-2/](clause-4-2/README.md) | 4.2 | 4.2.26 | 27 |
| [clause-5/](clause-5/README.md) | 5.2 | 5.2.4 | 5 |
| [annex-a/](annex-a/README.md) | A.6 | A.6 | 1 |

<!-- ユニットの一覧の終わり -->

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-29 | 最初の版 |
