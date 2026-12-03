# Docs の規則の表（取扱説明書の種類と評価、参照、用語の定義、索引）

## 範囲

このファイルは、Docs（ドキュメントのプロファイル）の規則のうち、7 個を有する。7 個は、次の事柄を判定する。

- 取扱説明書の種類と評価
- 参照するドキュメントの書誌
- 用語の定義
- 索引

7 個とも、エディターが判定する。

Docs の規則を分割した 4 個のファイルと、重大を決定する意図した結果は、[README.md](README.md) にある。対象の列の 8 個の型は、$Y_{\text{Docs}}$ の型である。分野の列は、全て Docs である。

このファイルは、docs/waiso/rules/ のサブディレクトリー docs/ にある。この深さは、organize の規則 D-2 を満たすための例外である。例外の理由は、[docs/waiso/rules/README.md](../README.md)「ファイルの一覧」の後の段落にある。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [docs/waiso/rules/README.md](../README.md) | 表の形と、記述の規則 |
| [documentation/process.md](../../../waiso-auth/documentation/process.md) | Docs の成果物の表と、成果物の記号 |
| [README.md](README.md) | Docs の規則のファイルの一覧、意図した結果、統合した候補 |

## 略語

次の 2 個の記号は、documentation/process.md の成果物の表の記号である。USRD の型は記述で、DEVR の型は報告である。

| 略語 | 元の用語 |
|---|---|
| USRD | 取扱説明書 |
| DEVR | ドキュメントの評価の報告 |

## 規格と、規則を立てた範囲

版は [src/WAISO-harness/data/standards.tsv](../../../../src/WAISO-harness/data/standards.tsv) の版である。

| 規格 | 版 | 規則を立てた範囲 |
|---|---|---|
| Diátaxis | Web サイト | ドキュメントの 4 種類（The four kinds of documentation） |
| ISO/IEC/IEEE 26513 | 2017（第 1 版） | ドキュメントのレビューの結果の管理（7.2.3） |
| ISO 690 | 2021（第 4 版） | 書誌の参照のデータ要素（7） |
| ISO 704 | 2022（第 4 版） | 内包による定義（3.3） |
| ISO 999 | 1996（第 2 版） | 索引の項目と所在（3.6、3.9） |
| ISO 10241-1 | 2011（第 1 版） | 規格の用語の項目の構成（5） |

## 根拠にした原文のユニット

水準が本文と無料の規則では、次の原文のユニットから、根拠の箇条の文をそのまま規則の列に写した。どのユニットも、.work/units/waiso/units.jsonl にある。

- Diátaxis：ユニット the-four-kinds-of-documentation。全文が無料の原文である。
- ISO 704：ユニット 3.3。試し読みの原文である。WI-44 は、3.3 の注記 1 の文を写した。
- ISO 999：ユニット 3.6、3.9。試し読みの原文である。WI-46 と WI-54 は、定義の文を写した。

ISO/IEC/IEEE 26513 の 7.2.3、ISO 690 の 7、ISO 10241-1 の 5 を含むユニットはない。そのため、WI-42、WI-43、WI-47 の水準は知識である。箇条の番号は、目次のユニットで確認した。規則の列に写した資料の文は、「水準が知識の規則の資料」の節にある。原文の和訳は、既定では作成しない（WAISO-Auth の決定 64）ので、規則の列に訳文を添えていない。

## 候補から変えた点

- WI-44：候補の規格は ISO 704 と ISO 1087 で、水準は知識であった。ISO 704 の 3.3 は、内包による定義を規定する。内包による定義は、すぐ上の上位概念と、ほかの概念と区別する特性を述べる。3.3 の注記 1 は、できる限りこの定義を使用するとする。この定義を含むユニットがあるので、規格を ISO 704 に、箇条を 3.3 に、水準を無料にした。ISO 704 の 3.3 は、ISO 1087 の 3.3.2 をソースにする。
- WI-46：候補の水準は知識であった。ISO 999 の 3.6 は、索引の項目を、見出しと、所在か相互参照から成る記録と定義する。3.9 は、所在を、見出しが指すドキュメントの部分を示すものと定義する。この 2 個の定義を含むユニットがあるので、水準を無料にした。2 個の定義の文ごとに規則を分割し、WI-46（3.6）と WI-54（3.9）にした。WI-54 の ID は、[paragraphs.md](paragraphs.md) の WI-53 の後に続けた。

## 規則の表

| ID | 規格 | 箇条 | 水準 | 範囲 | 対象 | テスト | 規則 | パラメーター | 判定者 | 分野 | 重大 | 件数 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WI-35 | Diátaxis | The four kinds of documentation | 本文 | F | 記述、手順 | なし | Each has a different purpose, and needs to be written in a different way. | なし | L | Docs | 0 | なし |
| WI-42 | ISO/IEC/IEEE 26513 | 7.2.3 | 知識 | F | 記述 | なし | This document provides the minimum requirements for testing and reviewing user documentation (Clause 7), including both printed and online documents used in work and other environments by the users of software which includes application software, systems software, apps on mobile devices, and software that controls machinery or hardware devices. | なし | L | Docs | 0 | なし |
| WI-43 | ISO 690 | 7 | 知識 | N | 記述、計画、方針、手順、報告、要求、仕様、記録 | なし | This document describes a set of principles, guidelines, and requirements for the preparation of bibliographic references and citations in works that are not themselves primarily bibliographical. | なし | L | Docs | 0 | 3 |
| WI-44 | ISO 704 | 3.3 | 無料 | N | 記述、計画、方針、手順、報告、要求、仕様、記録 | なし | Intensional definitions are preferable to other types of definitions because they clearly reveal the delimiting characteristics of a concept within a concept system: they should be used whenever possible. | なし | L | Docs | 0 | 3 |
| WI-46 | ISO 999 | 3.6 | 無料 | F | 記述 | なし | Single record in an index; it consists of a heading; a qualifier or scope note if required; subheading(s) if required; and either locator(s) or cross-reference(s) or both. | なし | L | Docs | 0 | 3 |
| WI-54 | ISO 999 | 3.9 | 知識 | F | 記述 | なし | Indication, following a heading or subheading, of that part of a document, or that item in a collection, to which the heading or subheading refers. | なし | L | Docs | 0 | 3 |
| WI-47 | ISO 10241-1 | 5 | 知識 | N | 記述、計画、方針、手順、報告、要求、仕様、記録 | なし | This part of ISO 10241 specifies requirements for the drafting and structuring of terminological entries in standards, exemplified by terminological entries in ISO and IEC documents. | なし | L | Docs | 0 | 3 |

4 個の規則が判定する事柄は、次のとおりである。

- WI-35：取扱説明書の 1 個のファイルが、Diátaxis の 4 種類のうち、一つだけに該当するか
- WI-42：取扱説明書（USRD）の成果物の行が、traces に DEVR の行を有するか
- WI-43：参照するドキュメントの各行が、次の 4 個のデータ要素を有するか
  - 作成者
  - 題名
  - 版か日付
  - 所在
- WI-47：用語と定義の節の各項目が、次の順に並ぶか
  - 用語
  - 定義
  - 注記

## 判定者、重大、件数の理由

7 個の規則は、エディターが成果物のファイルの文字を参照して判定できる。最終の確認は、人間が行える。このファイルに、判定者が H の規則はない。

| ID | 判定者の理由 | 重大の理由 | 件数の理由 |
|---|---|---|---|
| WI-35 | ファイルの種類は、見出しと本文の書き方を参照すれば判定できる。 | 種類が混ざったファイルも、情報は読み手に伝わる。 | ファイルの種類は一つなので、違反は 1 件までである。 |
| WI-42 | traces の値は、organize が有する成果物の表を参照すれば判定できる。 | 評価の報告がなくても、取扱説明書の内容は失われない。 | 行は 1 個なので、違反は 1 件までである。 |
| WI-43 | 参照の行の要素は、表の行を参照すれば判定できる。 | 要素の欠けた行も、残りの要素から参照先を探せることが多い。 | 3 件以上の違反は、参照の書き方の誤りと見る。 |
| WI-44 | 定義が上位概念と区別する特性を述べるかは、定義の文を参照すれば判定できる。 | ほかの形の定義も、概念を読み手に伝える。 | 3 件以上の違反は、定義の書き方の誤りと見る。 |
| WI-46 | 索引の各項目が見出しと、所在か相互参照を有するかは、索引を参照すれば判定できる。 | 所在のない項目があっても、本文の情報は失われない。 | 3 件以上の違反は、索引を作成する手順の誤りと見る。 |
| WI-54 | 所在が本文の箇所を指すかは、索引の項目と本文の箇所を、文字で突き合わせて判定できる。 | 所在が誤っても、本文の情報は失われない。 | 3 件以上の違反は、索引を作成する手順の誤りと見る。 |
| WI-47 | 項目の並びは、用語と定義の節を参照すれば判定できる。 | 順の違う項目も、用語と定義は読み手に伝わる。 | 3 件以上の違反は、項目の書き方の誤りと見る。 |

## 水準が知識の規則の資料

次の 3 個の規則では、規則の列に、資料の文を写した。どの資料も、規格の発行元が無料で公開する試し読みのページで、箇条の本文を含まない。規則が判定する事柄は、表の後の段落と、判定者の理由の節で決定した。

| ID | 資料 | 写した文の箇所 | 規則の箇条を確認した目次の項目 |
|---|---|---|---|
| WI-42 | docs/sources/standards/documentation/information-for-users/iso-iec-ieee-2017-26513-testers-and-reviewers-preview-1.md | 1 Scope の、Clause 7 を挙げる文 | 7.2.3 Managing the results of documentation review |
| WI-43 | docs/sources/standards/documentation/references/iso-2021-690-references-and-citations-preview-2.md | 1 Scope の第 1 文 | 7 Data elements |
| WI-47 | docs/sources/standards/documentation/terminology/iso-2011-10241-1-terminological-entries-preview-1.md | 1 Scope の第 1 文 | 5 Organization and structure of terminological entries and their data categories in standards |

## 要求の内容と本文で確認する点

| ID | 照らす箇条 | 確認する点 |
|---|---|---|
| WI-42 | ISO/IEC/IEEE 26513 7.2.3、7.4.5.2 | レビューと使いやすさの試験の結果を、取扱説明書の版に結び付けて記録することを求めるか。規則の列に写す要求の文 |
| WI-43 | ISO 690 7 | 必須のデータ要素と、その順。リポジトリーの中のファイルを参照するときの要素。規則の列に写す要求の文 |
| WI-47 | ISO 10241-1 5、6 | 用語の項目のデータの種類の順。規則の列に写す要求の文 |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-29 | 最初の版 |
| 2026-11-29 | 規則の列を、根拠の箇条の原文の文にした。WI-46 から WI-54 を分割した。水準が知識の規則の資料の節を追加した |
