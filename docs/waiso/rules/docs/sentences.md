# Docs の規則の表（語と文と言語）

## 範囲

このファイルは、Docs（ドキュメントのプロファイル）の規則のうち、12 個を有する。12 個は、ドキュメントの地の文について、次の事柄を判定する。

- 語
- 文
- 言語

7 個はプログラムが判定し、5 個はエディターが判定する。WI-36 では、プログラムが候補の行を集め、エディターが候補を判定する。

Docs の規則を分割した 4 個のファイルと、重大を決定する意図した結果は、[README.md](README.md) にある。WASo-JP のルールに統合した候補 WI-18、WI-21、WI-34 は、README.md「既にある規則との統合」にある。対象の列の 8 個の型は、$Y_{\text{Docs}}$ の型である。分野の列は、全て Docs である。

このファイルは、docs/waiso/rules/ のサブディレクトリー docs/ にある。この深さは、organize の規則 D-2 を満たすための例外である。例外の理由は、[docs/waiso/rules/README.md](../README.md)「ファイルの一覧」の後の段落にある。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [docs/waiso/rules/README.md](../README.md) | 表の形と、記述の規則 |
| [documentation/checks.md](../../../waiso-auth/documentation/checks.md) | テスト docs-sentence、docs-terms、docs-language、docs-readability の式としきい値 |
| [formalization/review.md](../../../waiso-auth/formalization/review.md) | 成果物が記載するしきい値と、$Q^{\varnothing}$ の式 |
| [README.md](README.md) | Docs の規則のファイルの一覧、意図した結果、統合した候補 |

## 略語

| 略語 | 元の用語 |
|---|---|
| STE | ASD-STE100 が規定する Simplified Technical English |
| lid | 言語の判定（language identification）。checks.md では、fastText の言語判定のモデル lid.176 の結果である |
| YAML | YAML Ain't Markup Language。qmd（Quarto の Markdown のファイル）のヘッダーに使用するデータの形式 |

## 規格と、規則を立てた範囲

版は [src/WAISO-harness/data/standards.tsv](../../../../src/WAISO-harness/data/standards.tsv) の版である。

| 規格 | 版 | 規則を立てた範囲 |
|---|---|---|
| ASD-STE100 | Issue 9（2025-01） | 名詞の連なり（2.1）、文（4.1、4.2、4.4）、文の長さ（5.1、6.3）、セミコロン（8.1）、用語の一貫性（1.11、9.4） |
| ISO/IEC/IEEE 24765 | 2017（第 2 版） | 一通りにしか読めない記述（3.4409） |
| ISO 7200 | 2004（第 2 版） | 言語コードのデータフィールド（5.1.8） |
| ISO 24495-1 | 2023（第 1 版） | 理解できるドキュメントの原則（5.3） |

## 根拠にした原文のユニット

水準が本文の規則では、次の原文のユニットから、根拠の箇条の文をそのまま規則の列に写した。どちらも、決定 52 で取った本文である。STE の規則では、規則の列に、各ユニットの見出しの文か、本文の要求の文を写した。

- ASD-STE100：ユニット rule-1.11、rule-2.1、rule-4.1、rule-4.2、rule-4.4、rule-5.1、rule-6.3、rule-8.1、rule-9.4（.work/units/waiso/units.jsonl。docs/md-ref/WAISO-JP/docs-writing/asd-ste100/ にも同じ本文がある。）
- ISO/IEC/IEEE 24765：ユニット 3.4409（docs/md-ref/WAISO-JP/sw-vocabulary/iso-iec-ieee-24765/）

ISO 7200 の 5.1.8 を含む原文のユニットはない（[translation-docs-management-math.md](../../translation-docs-management-math.md)「ユニットにできなかった節」）。そのため、WI-36 の水準は、候補の無料から知識に変えた。ISO 24495-1 の 5.3 を含むユニットもないので、WI-38 の水準は知識である。規則の列に写した資料の文は、「水準が知識の規則の資料」の節にある。原文の和訳は、既定では作成しない（WAISO-Auth の決定 64）ので、規則の列に訳文を添えていない。

STE は、英文の規則である。WI-17、WI-19、WI-20、WI-22 は、STE の規則を和文に適用する。規則の列は STE の原文の文で、和文で判定する値は「パラメーターの値と根拠」の節にある。

## 候補から分割した規則

1 個の候補の内容が原文の 2 個の文にわたるときは、文ごとに規則を分割した。分割した規則の ID は、[items.md](items.md) の WI-49 の後に続けた。

| 候補 | 分割した規則 | 理由 |
|---|---|---|
| WI-23 | WI-23（手順の文、5.1）、WI-50（記述の文、6.3） | STE は、手順の文の長さの最大値を 5.1 に、記述の文の長さの最大値を 6.3 に記載する |
| WI-33 | WI-33（技術の名詞、1.11）、WI-51（用語と言い回し、9.4） | 1.11 は、同じ物に違う技術の名詞を使用することを禁じる。9.4 は、用語と言い回しの一貫した書き方を求める |

## 規則の表

| ID | 規格 | 箇条 | 水準 | 範囲 | 対象 | テスト | 規則 | パラメーター | 判定者 | 分野 | 重大 | 件数 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WI-16 | ISO/IEC/IEEE 24765 | 3.4409 | 知識 | W' | 記述、計画、方針、手順、報告、要求、仕様、記録 | なし | described in terms that only allow a single interpretation, aided, if necessary, by a definition | なし | L | Docs | 0 | 3 |
| WI-17 | ASD-STE100 | 2.1 | 知識 | S | 記述、計画、方針、手順、報告、要求、仕様、記録 | docs-sentence | To help your reader, keep multi-word nouns to a maximum of three words. | {"kinds": ["noun-run"], "max": {"noun-run": 3}} | P | Docs | 0 | 3 |
| WI-19 | ASD-STE100 | 4.1 | 知識 | S | 記述、計画、方針、手順、報告、要求、仕様、記録 | docs-sentence | Write short and clear sentences that give accurate instructions and information. | {"kinds": ["length-ja", "comma", "kanji-run"], "max": {"length-ja": 100, "comma": 3, "kanji-run": 6}} | P | Docs | 0 | 3 |
| WI-20 | ASD-STE100 | 4.2 | 本文 | W' | 記述、計画、方針、手順、報告、要求、仕様、記録 | なし | Each sentence must have all its parts. | なし | L | Docs | 0 | 3 |
| WI-22 | ASD-STE100 | 4.4 | 知識 | N | 記述、計画、方針、手順、報告、要求、仕様、記録 | なし | Use connecting words and connecting phrases to connect sentences that contain related topics. | なし | L | Docs | 0 | 3 |
| WI-23 | ASD-STE100 | 5.1 | 知識 | S | 記述、計画、方針、手順、報告、要求、仕様、記録 | docs-sentence | In STE, the maximum length of a sentence for procedures is 20 words. | {"kinds": ["length-en-step"], "length-en-step": 20} | P | Docs | 0 | 3 |
| WI-50 | ASD-STE100 | 6.3 | 知識 | S | 記述、計画、方針、手順、報告、要求、仕様、記録 | docs-sentence | In descriptive writing, the maximum sentence length is 25 words. | {"kinds": ["length-en"], "length-en": 25} | P | Docs | 0 | 3 |
| WI-32 | ASD-STE100 | 8.1 | 本文 | S | 記述、計画、方針、手順、報告、要求、仕様、記録 | docs-sentence | You can use all standard English punctuation marks but not the semicolon (;). | {"kinds": ["semicolon"], "max": {"semicolon": 0}} | P | Docs | 0 | 3 |
| WI-33 | ASD-STE100 | 1.11 | 知識 | S | 記述、計画、方針、手順、報告、要求、仕様、記録 | docs-terms | Do not use different technical nouns for the same item. | {"kinds": ["inconsistent"]} | P | Docs | 0 | 3 |
| WI-51 | ASD-STE100 | 9.4 | 知識 | F | 記述、計画、方針、手順、報告、要求、仕様、記録 | なし | When you select terminology or wording, always use a consistent style. | なし | L | Docs | 0 | 3 |
| WI-36 | ISO 7200 | 5.1.8 | 知識 | N | 記述、計画、方針、手順、報告、要求、仕様、記録 | docs-language | This International Standard specifies the data fields used in the title blocks and headers of technical product documents. | なし | L | Docs | 0 | 3 |
| WI-38 | ISO 24495-1 | 5.3 | 知識 | S | 記述、計画、方針、手順、報告、要求、仕様、記録 | docs-readability | Readers can easily understand what they find | {"threshold": "artifact", "compare": ">=", "tolerance": 0.005} | P | Docs | 0 | なし |

WI-36 の範囲は N で、判定者は L である。テストの列には、候補の行を集めるテスト docs-language を記載した。docs/waiso/rules/README.md の「表の形」は、テストの列に記載するテストの名前を規定する（ユーザーの決定、2026-11-29）。範囲が W'、N、F の規則では、エディターが参照する候補の行を集めるテストの名前を記載する。documentation/checks.md「Language Confusion」は、docs-language が WI-36 の候補の行を集め、エディターが候補を判定するとする。WI-36 には値がないので、パラメーターの列は「なし」にした。

## 判定者、重大、件数の理由

判定者が L の規則は、エディターが成果物のファイルの文字を参照して判定できる規則である。最終の確認は、人間が行える。このファイルに、判定者が H の規則はない。

| ID | 判定者の理由 | 重大の理由 | 件数の理由 |
|---|---|---|---|
| WI-16 | 語が二通りに読めるかは、文脈を参照して判定する。 | 1 個の語が二通りに読めても、ほかの文で意味が一つになることが多い。 | 3 件以上の違反は、定義を添える手順の誤りと見る。 |
| WI-17 | テスト docs-sentence が名詞の形態素を計数する。 | 名詞の長い連なりは読みにくいが、情報は失われない。 | 長い連なりの違反が 3 件以上あれば、書き手の書き方の癖と見る。 |
| WI-19 | テスト docs-sentence が字数、読点、漢字を計数する。 | 長い文は読みにくいが、情報は失われない。 | 長い文の違反が 3 件以上あれば、文を分割する手順の誤りと見る。 |
| WI-20 | 助詞と名詞が省かれたかは、文を参照すれば判定できる。 | 語を省いた文も、前後の文から意味を補える。 | 3 件以上の違反は、書き手の書き方の癖と見る。 |
| WI-22 | 二つの文の話題の関係と接続の語は、文を参照すれば判定できる。 | 接続の語がなくても、文の情報は失われない。 | 同上。 |
| WI-23 | テスト docs-sentence が、手順の段にある文の語数を、STE の 8.5〜8.7 の方法で計数する。 | 長い文は読みにくいが、情報は失われない。 | 長い文の違反が 3 件以上あれば、文を分割する手順の誤りと見る。 |
| WI-50 | テスト docs-sentence が、手順の段にない文の語数を、STE の 8.5〜8.7 の方法で計数する。 | 同上。 | 同上。 |
| WI-32 | テスト docs-sentence が記号を計数する。 | セミコロンで長くなった文も、情報は失われない。 | 3 件以上の違反は、書き手の書き方の癖と見る。 |
| WI-33 | テスト docs-terms が用語の書き方を計数する。 | 書き方の違う用語も、文脈から同じ物と分かることが多い。 | 3 個以上の用語の違反は、用語を決定する手順の誤りと見る。 |
| WI-51 | 同じ内容の段や文が同じ言い回しかは、ドキュメントの全体を比較して判定する。 | 言い回しが違っても、各文の情報は読み手に伝わる。 | 3 件以上の違反は、言い回しを決定する手順の誤りと見る。 |
| WI-36 | lid は短い行で誤りやすいので、プログラムが集めた候補を、エディターが行を参照して判定する（checks.md「Language Confusion」）。 | 一部の行の言語が違っても、ほかの行の情報は読み手に伝わる。 | 3 件以上の違反は、指定と違う言語が混ざる現象（Language Confusion）が、生成で起きたと見る。 |
| WI-38 | テスト docs-readability が jReadability の記録から $X$ を計算する。 | $X$ は読みやすさの目安で、低くても情報は失われない。 | 値は 1 個のドキュメントに 1 個なので、違反は 1 件までである。 |

## パラメーターの値と根拠

documentation/checks.md は、テストのパラメーターの形を規定しない。このファイルの形は、checks.md の kind の値ごとに最大値を記載する形にした（仮説）。

| 規則 | 値 | 根拠 | 水準 |
|---|---|---|---|
| WI-17 | noun-run 3 | STE の 2.1 は、名詞の連なりを 3 語までとする。和文の名詞の形態素に適用したのは仮説である（checks.md「文の量」） | 知識 |
| WI-19 | length-ja 100、comma 3、kanji-run 6 | 値は、textlint の preset-ja-technical-writing 12.1.0 の既定の値である（checks.md「しきい値」）。STE の 4.1 は、短い文を求め、文の長さの数を規定しない。値のソースは規格の外のツールなので、水準は「なし」にした | なし |
| WI-23 | length-en 20（手順の段） | STE の 5.1 は、手順の文を 20 語までとする | 知識 |
| WI-50 | length-en 25（手順の段でない文） | STE の 6.3 は、記述の文を 25 語までとする | 知識 |
| WI-32 | semicolon 0 | STE の 8.1 は、セミコロンを使用させない | 本文 |
| WI-33 | なし | $\mathrm{cons}(\delta) = 1$（checks.md「用語の一貫性」）。kind の inconsistent の行が 1 個もないことと同じである | 知識 |

WI-23 の max_step は、手順の段の文が有する語の数の最大値である。WI-50 の max は、手順の段でない文が有する語の数の最大値である。手順の段は、$y(\delta) = \text{手順}$ のドキュメントで、番号付きの列の項目である。WI-23 と WI-50 は、同じ kind の length-en を、文が手順の段かどうかで分担する。

WI-38 の threshold は artifact である。$X$ には、規格に記載されたしきい値がないので、成果物が評価の前にしきい値を記載する（決定 42、57）。$X$ は大きいほど易しいので、compare は >= にした（checks.md「しきい値」。仮説）。tolerance の 0.005 は、丸めの誤差の最大値にした（仮説）。この値は、成果物が $X$ を小数第 2 位まで記載すると仮定した値である。WI-38 は $Q^{\varnothing}$ の規則で、判定者は P である。対象の 8 個の型の形式は qmd と markdown である。そのため、WI-38 は [formalization/review.md](../../../waiso-auth/formalization/review.md)「成果物が書くしきい値」の $Q^{\varnothing}$ の式を満たす。

## 水準が知識の規則の資料

次の 2 個の規則では、規則の列に、資料の文を写した。どちらの資料も、規格の発行元が無料で公開する試し読みのページで、箇条の本文を含まない。規則が判定する事柄は、目次の項目の名前と、判定者の理由の節で決定した。

| ID | 資料 | 写した文の箇所 | 規則の箇条を確認した目次の項目 |
|---|---|---|---|
| WI-36 | docs/sources/standards/document-structure/iso-2004-7200-title-blocks-preview.md | 1 Scope の第 1 文 | 5.1.8 Language code |
| WI-38 | docs/sources/standards/documentation/writing/iso-2023-24495-1-plain-language-preview.md | 目次の 5.3 の項目の名前の文 | 5.3 Guidelines for Principle 3: Readers can easily understand what they find (understandable) |

## 要求の内容と本文で確認する点

| ID | 照らす箇条 | 確認する点 |
|---|---|---|
| WI-36 | ISO 7200 5.1.8 | 言語コードのデータフィールドが、ドキュメントの本文の言語を表すか。規則の列に写す要求の文 |
| WI-38 | ISO 24495-1 5.3 | 理解できるドキュメントの原則が、読みやすさの量を測定することを求めるか。全ての型に $X$ の記録を求めてよいか。規則の列に写す要求の文 |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-29 | 最初の版 |
| 2026-11-29 | 規則の列を、根拠の箇条の原文の文にした。WI-23 から WI-50 を、WI-33 から WI-51 を分割した。水準が知識の規則の資料の節を追加した。値のないセルを「なし」にした |
| 2026-11-30 | WI-23 と WI-50 のパラメーターを、テスト docs-sentence の読み込むキーにした。手順の段の英文の kind を length-en-step にして、2 個の規則が同じ所見を受けないようにした |
