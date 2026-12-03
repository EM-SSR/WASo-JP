# WAISO-JP の内容の一覧

## 範囲

このファイルは、docs/md-ref/WAISO-JP/ の内容を示す。このディレクトリーには、WAISO が使う規格の和訳を置く。和訳の手順と、規格ごとに訳す範囲は、[translation.md](../../waiso/translation.md) にある。規格ごとのユニットの数は、[translation-unit-counts.md](../../waiso/translation-unit-counts.md) にある。例えば、18 本の規格では、無料で読める次の部分を訳した。

- 目次
- まえがきの変更点
- 適用範囲
- 用語と定義
- IPC の本文の最初の 1 ページにある箇条 1
- IEC の販売ページの概要

このディレクトリーには、決定 52 で購入した規格の本文から作った原文のユニットも置く（決定 64）。置き方は、節「群と規格のディレクトリー」にある。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [translation.md](../../waiso/translation.md) | 和訳の手順と、規格ごとに訳す範囲 |
| [translation-docs-management-math.md](../../waiso/translation-docs-management-math.md) | Docs、MG、Math の規格の原文の範囲 |
| [translation-unit-counts.md](../../waiso/translation-unit-counts.md) | 規格ごとのユニットの数と語数 |
| [WAISO-Auth の決定](../../waiso-auth/decisions.md) | 決定 52、64 |

## 内容

| パス | 内容 | 書く人 |
|---|---|---|
| README.md | このディレクトリーの内容の一覧 | 用語集のサブエージェント |
| glossary.md | 用語集。英語の用語ごとに訳語を決め、訳語を選んだ根拠などを添える。表の列は、glossary.md の「列の意味」の節にある。バージョン 2 から、用語の表は glossary/ に置き、glossary.md には表のほかの節を書く | 用語集のサブエージェント |
| glossary/ | 用語集の表を主題ごとに分けたファイル | 用語集のサブエージェント |
| forms.md | 規定の種類と文末の形の対応表。規定の種類（要求、推奨、許容、可能など）ごとに、日本語の文末の形を決める | 対応表のサブエージェント |
| forms/ | 対応表の、人間の承認を待つ版の案。README.md に、ファイルの一覧がある | 対応表のサブエージェント |
| _quarto.yml | Quarto の設定。訳文の qmd と、glossary.md、glossary/ の表のファイル、forms.md を HTML に描画する。リポジトリーのルートで「quarto render docs/md-ref/WAISO-JP」を実行すると描画する。HTML は .work/quarto/WAISO-JP/ に出し、リポジトリーには入れない。README.md は描画しない | 仕上げのサブエージェント |
| {群}/{規格}/ | 規格ごとの訳文と、購入した本文の原文のユニット。訳文は、1 ユニットを 1 ファイルの qmd で置く。README.md に、ファイルと内容の一覧がある | 訳文は和訳のライター。README.md は、仕上げのサブエージェントか tools/segment/md_ref_units.py |
| {群}/{規格}/{ユニットの ID}.en.md | 決定 52 で購入した本文の、原文のユニット（決定 64）。節「群と規格のディレクトリー」に、置き方がある | tools/segment/md_ref_units.py。tools/segment/standards.py が呼ぶ |

glossary.md のバージョン 1 と forms.md の版 1 は、和訳を始める前に固定した。その後のバージョンと版は、和訳の後に上げた。glossary.md のバージョンごとの変更点は、[glossary/versions.md](glossary/versions.md) にある。固定した後にバージョンか版を上げるには、人間の承認が必要である（[translation.md](../../waiso/translation.md) の「作業の順序」）。

## 群と規格のディレクトリー

規格が 50 本を超え、1 個のディレクトリーの直下に置ける要素の数の最大値（構造の規則 D-2 の 32 個）を超えた。そのため、規格のディレクトリーは、群のディレクトリーに入れる。群は、src/WAISO-harness/data/standards.tsv の group の列の値である。各群の README.md に、規格の一覧がある。

| 群 | ディレクトリー | 分野 | 規格の数 |
|---|---|---|---|
| ドキュメントと工程 | [document/](document/README.md) | 全て | 5 |
| 電気技術のドキュメント | [electrotechnical/](electrotechnical/README.md) | PCB | 4 |
| プリント基板と組立て | [pcb/](pcb/README.md) | PCB | 9 |
| 機械製図 | [drawing/](drawing/README.md) | CAD | 10 |
| 製品の幾何特性仕様（GPS） | [gps/](gps/README.md) | CAD | 8 |
| 製品データ（STEP） | [product-data/](product-data/README.md) | CAD | 7 |
| 解析の検証と妥当性確認 | [simulation/](simulation/README.md) | CAD | 9 |
| 人間工学 | [ergonomics/](ergonomics/README.md) | Design | 3 |
| 測色 | [color/](color/README.md) | Design | 2 |
| 図記号と安全標識 | [symbols/](symbols/README.md) | Design | 7 |
| 音響 | [audio/](audio/README.md) | Design | 2 |
| ウェブのアクセシビリティー | [web/](web/README.md) | Design | 1 |
| ソフトウェアのプロセス | [sw-process/](sw-process/README.md) | Software | 1 |
| AI のリスクマネジメントのフレームワークと法令 | [ai-frameworks/](ai-frameworks/README.md) | Neuralware | 5 |
| ソフトウェアの用語 | [sw-vocabulary/](sw-vocabulary/README.md) | 全て | 1 |
| ドキュメントの書き方 | [docs-writing/](docs-writing/README.md) | Docs | 1 |
| プロジェクトの計画とレビュー | [mg-planning/](mg-planning/README.md) | MG | 1 |
| 数値計算 | [math-numerics/](math-numerics/README.md) | Math | 3 |
| 形式仕様記述と構文の記法 | [math-formal-specification/](math-formal-specification/README.md) | Math | 2 |
| 数式の記述言語 | [math-markup/](math-markup/README.md) | Math | 1 |

最後の 6 個の群の規格の数は、購入した本文のユニットのディレクトリーを置いた規格の数である。この 6 個の群には、standards.tsv でほかの規格もある。例えば、docs-writing の群には、ISO 24495-1 もある。

{規格} は、規格の ID を英小文字とハイフンにした名前である。無料の原文のユニットは、.work/units/waiso/ の同じ名前のディレクトリーにある。

最後の 6 個の群のディレクトリーには、決定 52 で購入した 9 本の規格の、原文のユニットを置く（決定 64）。リポジトリーのルートで tools/segment/standards.py を実行すると、tools/segment/md_ref_units.py が、.work/waiso-auth/purchased/text/ のテキストから作ったユニットのファイルを書く。ユニットにした範囲は、[Docs、MG、Math の規格の原文の範囲](../../waiso/translation-docs-management-math.md)にある。和訳は、既定では作らない。和訳したユニットがあるときは、和訳の理由を、規格のディレクトリーの README.md に書く。

| 規格 | 群のディレクトリー | ユニットの数 |
|---|---|---:|
| ISO/IEC/IEEE 24765 | sw-vocabulary/ | 11 |
| ASD-STE100 | docs-writing/ | 67 |
| ISO/IEC/IEEE 24748-1 | mg-planning/ | 70 |
| ISO/IEC 10967-1、10967-2、10967-3 | math-numerics/ | 43、15、45 |
| ISO/IEC 13568、14977 | math-formal-specification/ | 28、28 |
| ISO/IEC 40314 | math-markup/ | 10 |

ISO/IEC 13568 のディレクトリーには、訂正票 Cor 1 の 6.1 のユニットも置く。ISO/IEC/IEEE 24765 のディレクトリーには、用語の一覧 term-list.md も置く。term-list.md は、24765 の箇条 3 の全ての項目について、番号と用語を並べる。

購入した本文のユニットのファイルの名前は、「{ユニットの ID}.en.md」である。訳文の qmd と同じディレクトリーに置いても、Quarto が描画した HTML の名前が重ならない。規格のディレクトリーの直下の要素が 32 個を超えるときは、目次、箇条、附属書、節ごとにディレクトリーを分ける。ASD-STE100 の節は、section-1/ から section-9/ に分ける。分けたディレクトリーにも、ユニットの一覧の README.md を置く。

各規格のディレクトリーには、ユニットの ID をファイル名にした訳文と、ファイルの一覧の README.md を置く。購入した本文の規格のディレクトリーには、原文のユニットも置く。訳文のファイルの名前は、次のとおりである。

| ファイル | ユニット |
|---|---|
| toc.qmd | 目次 |
| foreword-changes.qmd | まえがきの変更点 |
| 1.qmd、3.1.1.qmd など | 箇条の番号を持つユニット（適用範囲、用語と定義の 1 項目など） |
| catalog-abstract.qmd | IEC の販売ページの概要 |

原文が 1,500 語を超えたので複数に分けたユニットは、ID の「#」を「-」にした名前（toc-01.qmd など）にする。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-29 | 購入した本文の原文のユニットを置く 6 個の群のディレクトリーと、置き方の説明を追加した。範囲、参照するドキュメント、変更の履歴の節を追加した。表記のルールに従い、題名と節の名前の語を「内容」にした |
| 2026-11-29 | 内容の表に、対応表の版の案を置く forms/ を追加した |
