# Math の規則の表（Z 仕様、EBNF の文法、MathML、定理と形式の証明）

## 範囲

このファイルは、Math のプロファイルの 9 個の規則を持つ。対象は、次の 5 個の型である。

- Z 仕様
- 文法
- 数式の MathML
- 定理と証明の対応の記録
- 定式化のドキュメント

規則は、3 個の形式の言語の構文と、定理の形式の証明を規定する。題名の EBNF は拡張バッカス・ナウア記法（Extended Backus-Naur Form）、MathML は数式を記述するマークアップ言語（Mathematical Markup Language）である。どの規則も、プログラムが判定する。表の形と書くときの規則は [README.md](../README.md) に、Math の規則の表の一覧と意図した結果は [math/README.md](README.md) にある。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [math/README.md](README.md) | Math の規則の表の一覧、意図した結果、判定者の決定の方法、候補から変えた点 |
| [math/checks.md](../../../waiso-auth/math/checks.md) | 検査 math-z、math-ebnf、math-mathml、math-theorems の入力、kind、式。元にした候補 WT-18〜WT-26 |
| [math/formalization.md](../../../waiso-auth/math/formalization.md) | $\mathrm{accept}(t)$ の式と、$\mathrm{stmt}^{*}$ を承認する手順 |
| [software-static-analysis.md](../software/software-static-analysis.md) | 証明の検査の規則 WF-17 |

## 規格と、規則を立てた範囲

| 規格 | 版 | 規則を立てた範囲 | 原文のユニット |
|---|---|---|---|
| ISO/IEC 13568 | 2002（第 1 版）と Cor.1:2007 | 5.2.1、5.2.5、Cor.1 の 6.1 | 5.2.1、5.2.5、6.1、cor1-6.1 |
| ISO/IEC 14977 | 1996（第 1 版） | 4.2〜4.21、4.7、7.8、8.1 | 4.2〜4.21、7.8、8.1 |
| ISO/IEC 40314 | 2016（第 1 版） | 2.3.1、2.3.2、A.1、A.2 | 2.3.1、2.3.2、A.1、A.2 |
| ISO/IEC Directives Part 2 | 2021（第 9 版） | 27.5 | 27.5 |

13568、14977、40314 は、ユーザーが手続をして本文を取った規格で（決定 52）、原文のユニットは docs/md-ref/WAISO-JP/ の math-formal-specification/ と math-markup/ にある。Directives Part 2 の原文のユニットは .work/units/waiso/ にある。水準は、どの規則も本文である。

## 規則の表

| ID | 規格 | 箇条 | 水準 | 範囲 | 対象 | テスト | 規則 | パラメーター | 判定者 | 分野 | 重大 | 件数 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WT-18 | ISO/IEC 13568 | 5.2.1 | 本文 | S | Z 仕様 | math-z | For a Z specification to conform to this International Standard, no errors shall be detected by any of the phases shown in Figure 1. | {"kinds": ["mark-up-error", "lexical-error", "syntax-error", "type-error"]} | P | Math | 1 | なし |
| WT-19 | ISO/IEC 13568 | Cor.1 の 6.1 | 知識 | S | Z 仕様 | math-z | The characters are assumed to be in Normalization Form C[19]. | {"kinds": ["not-nfc"]} | P | Math | 0 | なし |
| WT-20 | ISO/IEC 14977 | 4.2〜4.21、8.1 | 本文 | S | 文法 | math-ebnf | The syntax of Extended BNF can be defined using itself. | {"kinds": ["syntax-error"]} | P | Math | 1 | なし |
| WT-21 | ISO/IEC 14977 | 4.7 | 知識 | S | 文法 | math-ebnf | A syntactic-exception consists of a syntactic-factor subject to the restriction that the sequences of symbols represented by the syntactic-exception could equally be represented by a syntactic-factor containing no meta-identifiers. | {"kinds": ["exception"]} | P | Math | 1 | なし |
| WT-22 | ISO/IEC 14977 | 7.8 | 知識 | S | 文法 | math-ebnf | Each line of table 4 specifies a character sequence that does not appear in a syntax-rule outside a terminal-string or special-sequence. | {"kinds": ["invalid-sequence"]} | P | Math | 0 | 3 |
| WT-23 | ISO/IEC 40314 | A.1 | 本文 | S | 数式の MathML | math-mathml | A MathML document must be a well-formed XML document using elements in the MathML names- pace as defined by this specification, however it is not required that the document refer to any specific Document Type Definition (DTD) or schema that specifies MathML. | {"kinds": ["not-well-formed", "namespace"]} | P | Math | 1 | なし |
| WT-24 | ISO/IEC 40314 | A.2 | 本文 | S | 数式の MathML | math-mathml | MathML documents should be validated using the RelaxNG Schema for MathML, either in the XML encoding (http://www.w3.org/Math/RelaxNG/mathml3/mathml3.rng) or in compact notation (http://www.w3.org/Math/RelaxNG/mathml3/mathml3.rnc) which is also shown below. | {"kinds": ["schema"]} | P | Math | 1 | なし |
| WT-25 | ISO/IEC 40314 | 2.3.2 | 本文 | S | 数式の MathML | math-mathml | MathML-output-conformant applications such as editors and translators may choose to generate merror expressions to signal errors in their input. | {"kinds": ["merror"]} | P | Math | 0 | 3 |
| WT-26 | ISO/IEC Directives Part 2 | 27.5 | 本文 | S | 定理と証明の対応の記録、定式化のドキュメント | math-theorems | Mathematical formulae shall be expressed in mathematically correct form. | {"kinds": ["no-record", "no-formal-proof", "proof-rejected", "not-approved", "statement-changed"]} | P | Math | 1 | なし |

範囲が S の規則の検査は、[math/checks.md](../../../waiso-auth/math/checks.md) にある。Math の検査のパッケージを作るまでは、そのファイルが検査を規定する。

## 規則の列に写した文

規則の列には、原文のユニットの文を、ユニットの文字のとおりに写した。WT-23 の「names- pace」は、PDF の行の終わりで語を分割した「namespace」である。WT-19 の「[19]」は、13568 の参考文献の番号で、Unicode の正規化形式の文献を指す。

WT-24 の文の 2.3.1 の部分は、妥当な MathML の式をスキーマで規定する文である。この文は、ユニットで行の終わりの語の分割（「to- gether」）を含むので、規則の列には A.2 の文を写した。

## 判定者、重大、件数の理由

どの規則も、範囲が S で、[WAISO-Auth の generalization.md](../../../waiso-auth/generalization.md)「判定者の分類の方法」の P の条件を満たす。判定は、パーサー、型検査器、スキーマの検査、Lean の出力のハッシュ値の比較で決定する。重大の列は、[math/README.md](README.md)「Math の意図した結果」の三つの結果で決定した。

| ID | 判定者の理由 | 重大の理由 | 件数の理由 |
|---|---|---|---|
| WT-18 | 検査 math-z が、Z の型検査器の 4 個の段の誤りを読む。 | 5.2.1 は、4 個の段で誤りのない仕様だけを適合とする。誤りのある仕様は、適合する処理系が受理せず、意図した結果の二つ目を損なう。 | 1 件の誤りで仕様が不適合になるので、件数で上げる必要がない。 |
| WT-19 | 検査 math-z が、Python の unicodedata で NFC を計算して比べる。 | NFC でない文字も、正規化すれば同じ文字に戻せる。仕様の意味は失われない。 | 検査は、NFC で変わる最初の文字だけを 1 行で返すので、違反は 1 件までである。 |
| WT-20 | 検査 math-ebnf が、8.1 の文法で文法のファイルを読む。 | 構文に合わない文法は、処理系が読めず、意図した結果の二つ目を損なう。 | 1 件の誤りで文法が読めなくなるので、件数で上げる必要がない。 |
| WT-21 | 検査 math-ebnf が、除外から定義をたどったメタ識別子の依存のグラフを調査する。 | 4.7 の注記は、制限のない除外が文脈自由文法より広い言語を規定し、矛盾を生むことがあるとする。そのような文法は、言語を一つに決定しない。 | 1 件の除外で文法の言語が決定できなくなるので、件数で上げる必要がない。 |
| WT-22 | 検査 math-ebnf が、表 4 の文字の列を探す。 | 7.8 の注記は、空白で区切れば列の意味が一つになるとする。違反は、書き手が区切りを置けば修正でき、文法の内容は失われない。 | 文法のファイルに同じ列が何回も出る。3 件以上の違反は、区切りを置く手順の誤りと見る。 |
| WT-23 | 検査 math-mathml が、lxml で XML を読み、根の要素の名前空間を比べる。 | 整形式でない XML は、MathML の処理系が読めず、意図した結果の二つ目を損なう。 | 1 件で数式が読めなくなるので、件数で上げる必要がない。 |
| WT-24 | 検査 math-mathml が、lxml の RelaxNG でスキーマに照らす。 | 2.3.1 は、妥当な MathML の式をスキーマで規定し、妥当な式を全て受理することを、入力に適合する処理系に求める。妥当でない式を処理系が受理する保証はなく、意図した結果の二つ目を損なう。 | 同上。 |
| WT-25 | 検査 math-mathml が、merror の要素を計数する。 | merror は、変換に失敗した箇所を読み手に示す。失敗した箇所は特定でき、ほかの数式は読める。 | 一つのファイルに merror が何個も出る。3 件以上の違反は、変換の手順の誤りと見る。 |
| WT-26 | 検査 math-theorems が、次の 4 個を読む。sw-proof の SARIF（静的解析の結果の交換の形式）、Lean の定理の名前を挙げた comparator.json、対応の記録、Lean の出力のハッシュ値である。 | 27.5 は、数式を数学的に正しい形で書くことを求める。決定 59 で、定理が形式の証明を持たないか、人間が承認した文を持たないとき、その定理は違反である。受理されない定理は、正しいと確認されておらず、意図した結果の一つ目を損なう。 | 1 個の定理で定式化の結論が支えられなくなるので、件数で上げる必要がない。 |

## パラメーターの値と根拠

### kinds

kind の名前は、[math/checks.md](../../../waiso-auth/math/checks.md) の表の名前である。WT-26 の 5 個の kind は、$\mathrm{accept}(t)$ の 3 個の条件と、記録の行の有無を区別して示す（[math/formalization.md](../../../waiso-auth/math/formalization.md)「定理と形式の証明」）。

- no-record、no-formal-proof、proof-rejected：$\nu_{\text{proof}}(\lambda(t)) = \text{合格}$ の条件
- not-approved：$\sigma_{\mathrm{stmt}}(t) = \text{承認}$ の条件
- statement-changed：$H(\mathrm{stmt}(t)) = h^{*}(t)$ の条件

### WT-24 の schema

schema は、40314 の A.2 が示す RelaxNG のスキーマのファイルの名前である。A.2 は、XML の形式（mathml3.rng）と、コンパクトな形式（mathml3.rnc）の二つを示す。lxml の RelaxNG は XML の形式を読むので、mathml3.rng にした。

### 判定の値が情報不足になる場合

13568 の 5.2.5 で、弱く適合するツールは、仕様が適合するかを決定できないと述べてよい。math-z がそう述べたときと、ツールが値を出せないときは、WT-18 と WT-19 の判定の値は情報不足である（math/checks.md「指摘の形と判定の値」）。

### しきい値

Z、EBNF、MathML の誤りの数と、$\mathrm{accept}(t)$ が偽の定理の数のしきい値は、どれも 0 である（[math/formalization.md](../../../waiso-auth/math/formalization.md)「しきい値」）。検査は、kind の行が 1 行でもあれば違反にする。人間が承認した後に、検査はこの値を使う（決定 57）。

## WT-26 と WF-17 の関係

Software の規則 WF-17 は、証明の検査の記録（SARIF）が、level が error の指摘を持たないことを求める。WF-17 の対象は診断の記録で、WT-26 の対象は、定理と証明の対応の記録と定式化のドキュメントである。WT-26 は、sw-proof の SARIF を入力の一つにして、定理ごとに、証明と承認の両方を求める。二つの規則は対象と事柄が違うので、統合しなかった。SW は Math の祖先なので、Math の .lean のファイルには WF-17 も適用される（math/formalization.md「Software との関係」）。

## 本文で確認する点

このファイルの規則は、どれも水準が本文である。原文のユニットから決定できない点は、次のとおりである。

| 規則 | 確認する点 |
|---|---|
| WT-22 | 14977 の 7.8 にある表 4 が挙げる文字の列。PDF のテキストにすると、表が崩れた。math/checks.md は「(*)」だけを挙げる |
| WT-18 | Z を検査するツールの版と、そのツールが 4 個の段を検査する範囲 |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-29 | 最初の版 |
| 2026-11-29 | 規則の列を、根拠の箇条の原文の文にした。WT-24 の箇条を、写した文がある A.2 にした。節「規則の列に写した文」を追加した。列の見出しを「テスト」にし、値のないセルを「なし」にした |
| 2026-11-30 | WT-16 の kappa のキーを、テストの実装の演算の名前（complex-mul など）に合わせた。WT-24 の読み込まれないパラメーター schema を削除した。テストの実装は、WT-11 の max_digits、WT-14〜WT-16 の kappa を読み込み、WT-1 の functions を既定の関数の名前に追加する |
