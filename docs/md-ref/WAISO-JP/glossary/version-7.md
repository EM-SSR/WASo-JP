# 用語集のバージョン 7 の案の内容

## 範囲

このファイルは、[WAISO-JP の用語集](../glossary.md)の一部である。このファイルには、バージョン 7 の案の対象の語と変更点を書く。

バージョン 7 は案で、人間の承認を待っている。バージョンを上げるのは、人間が承認する操作である。バージョン 7 の案は、承認を待っているバージョン 6 の表に、行を追加した案である。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [glossary.md](../glossary.md) | 列の意味と、バージョンの表 |
| [version-6.md](version-6.md)、[versions.md](versions.md) | バージョン 6 と、バージョン 5 までの内容 |
| [docs-management-math/README.md](docs-management-math/README.md) | 追加した 3 本の表と、語を選んだ条件 |
| [bootstrap-docs-management-math.md](../../../waiso-auth/profiles/bootstrap-docs-management-math.md) | Docs、MG、Math の 3 個のプロファイルを作る計画。フェーズ 1 |

## 対象の語

バージョン 7 の案では、ドキュメント（Docs）、マネジメント（MG）、数学（Math）の 3 個のプロファイルの規格の語を追加する。規格は、WAISO-Auth の決定 49〜52、66 で standards.tsv に追加した規格である。この追加は、計画のフェーズ 1 で、用語集 $T$ を書くライターの作業である。

WAISO-Auth の決定 60 は、ISO の英語の用語を英語のまま書くことを基本にした。そのため、Docs、MG、Math の規則と検査が日本語の語で書く概念の用語だけを追加した。語を選んだ条件は、[docs-management-math/README.md](docs-management-math/README.md) の「語を選んだ条件」の節に書いた。このバージョンには、英語のまま書く用語の集合を選ぶ列と、用語ごとの承認がない（決定 60）。

## 変更点

バージョン 7 の案では、次の点を変える。

- 新しい行を 67 行追加する。表ごとの行の数は、この節の表に書いた。
- 表のファイルを 3 本追加する。表のファイルは、36 本から 39 本になる。
- 既にある行と、表の列は変えない。
- 追加する 67 行のうち、47 行の英語に括弧を付ける。tools/check/terms.py の外れの数は、15,924 件から 15,930 件になる。理由と内訳は、[docs-management-math/README.md](docs-management-math/README.md) の「英語の列の括弧」の節に書いた。

| ファイル | 追加した行 |
|---|---:|
| [docs-management-math/documentation.md](docs-management-math/documentation.md) | 18 |
| [docs-management-math/management.md](docs-management-math/management.md) | 34 |
| [docs-management-math/math.md](docs-management-math/math.md) | 15 |

水準の列に、値「本文」を追加する。「本文」は、決定 52 で購入した規格の本文で定義を読んだ行の値である。値の意味は、glossary.md の「列の意味」の節に書いた。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-29 | 最初の版 |
