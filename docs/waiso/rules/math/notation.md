# Math の規則の表（数式の記号、対数、単位、数式を含む文、記号の一貫性、美しさの評定）

## 範囲

このファイルは、Math のプロファイルの 12 個の規則を保持する。対象は、次の三つである。

- 定式化のドキュメント
- 記号表
- 不確かさの評価

規則は、次の事項を規定する。

- 数式の記号の定義
- 対数の書き方
- 変数の記号の形
- 単位
- ISO 80000-2 の記号
- 数式を含む文の書き方
- 記号の一貫性
- 証明と定式化の美しさの評定

3 個はプログラムが判定し、7 個はエディターが判定する。残りの 2 個（WT-27、WT-28）は判定者が LH（途中の成果物ではエディターと人間が判定し、最終成果物では人間だけが判定する。）である。表の形と記述の規則は [README.md](../README.md) に、Math の規則の表の一覧と意図した結果は [math/README.md](README.md) にある。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [math/README.md](README.md) | Math の規則の表の一覧、意図した結果、判定者の決定の方法、候補から変えた点 |
| [math/checks.md](../../../waiso-auth/math/checks.md) | テスト math-symbols と math-log の入力、kind、式。元にした候補 WT-1〜WT-10、WT-27、WT-28 |
| [math/formalization.md](../../../waiso-auth/math/formalization.md) | Math の型と、しきい値 $\Theta^{0}_{\text{Math}}$ |
| [docs/sentences.md](../docs/sentences.md) | WT-27 の語の部分を統合した WI-33 |
| [notation/README.md](../../../sources/standards/math/notation/README.md) | Knuth 1989 と Inglis 2015 の書誌、全文のファイル、取得した日付と URL |

## 規格と、規則を立てた範囲

| 規格 | 版 | 規則を立てた範囲 | 原文のユニット |
|---|---|---|---|
| ISO/IEC Directives Part 2 | 2021（第 9 版） | 5.6、9.3、27.5、附属書 B | 5.6、9.3、27.5、annex-b |
| ISO 80000-2 | 2019（第 2 版） | 全体 | toc、1、3 |
| Knuth 1989 | 1989（MAA Notes 14） | §1 の 1〜3 | 1 |
| Inglis 2015 | 2015 | 5.2 | 5.2 |

版は src/WAISO-harness/data/standards.tsv の版である。Directives Part 2 は、発行元が全文を無料で公開している。原文のユニットは .work/units/waiso/ にある。ISO 80000-2 のユニットは、試し読みの次の 3 個の部分だけで、記号の表を含まない。

- 目次
- 適用範囲
- 用語と定義

そのため、WT-7 の水準は知識である。Knuth 1989 と Inglis 2015 の全文は、ユーザーの 2026-11-29 の決定で、docs/sources/standards/math/notation/ に保存した（[notation/README.md](../../../sources/standards/math/notation/README.md)）。2 本の根拠の箇条のユニットがあるので、WT-8〜WT-10 と WT-28 の水準は本文である。

## 規則の表

| ID | 規格 | 箇条 | 水準 | 範囲 | 対象 | テスト | 規則 | パラメーター | 判定者 | 分野 | 重大 | 件数 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WT-1 | ISO/IEC Directives Part 2 | 27.5 | 本文 | S | 定式化のドキュメント | math-symbols | The meanings of the symbols shall be explained in connection with the mathematical formulae, unless they appear in a symbols and abbreviated terms clause. | {"kinds": ["undefined-symbol"], "functions": ["lg", "ln", "lb", "log", "tan", "sin", "cos", "exp"]} | P | Math | 1 | なし |
| WT-2 | ISO/IEC Directives Part 2 | 27.5 | 本文 | S | 定式化のドキュメント、記号表 | math-symbols | The same symbol should not be used to represent different quantities within the same document. | {"kinds": ["duplicate-symbol"]} | P | Math | 1 | なし |
| WT-3 | ISO/IEC Directives Part 2 | 附属書 B | 知識 | S | 定式化のドキュメント | math-log | Write "lg", "ln", "lb" or "loga" when the base is 10, e, 2 and "a", respectively. | {"kinds": ["log-base", "log-name"]} | P | Math | 0 | 3 |
| WT-4 | ISO/IEC Directives Part 2 | 27.5 | 本文 | W' | 定式化のドキュメント、記号表 | なし | Variables shall be represented by italicized single-letter symbols. | なし | L | Math | 0 | 3 |
| WT-5 | ISO/IEC Directives Part 2 | 27.5 | 本文 | W' | 定式化のドキュメント | なし | Names of quantities or multiletter abbreviated terms, for example presented in italics or with subscripts, shall not be used in the place of symbols. | なし | L | Math | 0 | 3 |
| WT-6 | ISO/IEC Directives Part 2 | 9.3 | 本文 | W' | 定式化のドキュメント、不確かさの評価 | なし | The units in which any values are expressed shall be indicated. | なし | L | Math | 1 | なし |
| WT-7 | ISO 80000-2 | 全体 | 知識 | W' | 定式化のドキュメント、記号表 | なし | This document specifies mathematical symbols, explains their meanings, and gives verbal equivalents and applications. | なし | L | Math | 0 | 3 |
| WT-8 | Knuth 1989 | §1 の 1 | 本文 | W' | 定式化のドキュメント | なし | Symbols in different formulas must be separated by words. | なし | L | Math | 0 | 3 |
| WT-9 | Knuth 1989 | §1 の 2 | 知識 | W' | 定式化のドキュメント | なし | Don’t start a sentence with a symbol. | なし | L | Math | 0 | 3 |
| WT-10 | Knuth 1989 | §1 の 3 | 知識 | W' | 定式化のドキュメント | なし | Don’t use the symbols ∴, ⇒, ∀, ∃, ∋; replace them by the corresponding words. | なし | L | Math | 0 | 3 |
| WT-27 | ISO/IEC Directives Part 2 | 5.6 | 本文 | F | 定式化のドキュメント、記号表 | なし | Consistency should be maintained within each document and within a series of associated documents. | なし | LH | Math | 0 | なし |
| WT-28 | Inglis 2015 | 5.2 | 知識 | F | 定式化のドキュメント | なし | The first factor contained adjectives which seemed to refer to the aesthetic qualities of proofs: ‘striking’, ‘ingenious’, ‘inspired’, ‘profound’, ‘creative’, ‘deep’, ‘sublime’, ‘innovative’, ‘beautiful’, ‘elegant’, and ‘charming’ all loaded strongly onto this factor. | なし | LH | Math | 0 | なし |

範囲が S（強い。プログラムで判定する）の規則のテストは、[math/checks.md](../../../waiso-auth/math/checks.md)「math-symbols」「math-log」にある。Math のテストのパッケージを作成するまでは、そのファイルがテストを規定する。WT-27 と WT-28 は LH の規則で、範囲は F である（[formalization/review.md](../../../waiso-auth/formalization/review.md)「成熟度で変わる判定者」）。

## 水準が知識の規則の資料

| 規則 | 資料 | 規則の列に写した文の場所 |
|---|---|---|
| WT-7 | ISO 80000-2:2019 の試し読みのページ（[iso-2019-80000-2-mathematics-preview-1.md](../../../sources/standards/math/quantities/iso-2019-80000-2-mathematics-preview-1.md)） | 1 Scope の最初の文 |

## 規則の列に写した文

WT-8〜WT-10 と WT-28 の規則の列には、原文のユニットの文を、ユニットの文字のとおりに写した。ユニットと、ユニットを取り出した全文のファイルは、次のとおりである。

| 規則 | ユニット | 全文のファイル | 写した文の場所 |
|---|---|---|---|
| WT-8〜WT-10 | Knuth 1989 の 1（§1 のうち、前書きの文と点 1〜3） | [knuth-1989-mathematical-writing-01.md](../../../sources/standards/math/notation/knuth-1989-mathematical-writing-01.md) の PDF の 3 ページ | §1 Minicourse on technical writing の、番号付きの点 1〜3 の最初の文 |
| WT-28 | Inglis 2015 の 5.2 | [inglis-2015-beauty-04.md](../../../sources/standards/math/notation/inglis-2015-beauty-04.md) の PDF の 13 ページと 14 ページ | 5.2 The Four Factors の 2 段落目の最初の文 |

ユニットは PDF から取り出した文字なので、原文の組版と次の点が違う。

- WT-8 の文の ﬀ と、WT-28 の文の ﬁ は、合字である。ユニットでは、ff と fi の 2 文字に分割した。
- pdftotext は、WT-10 の文の最初の記号 ∴ を「. . .」として取り出し、最後の記号 ∋ を空の文字として取り出した。全文のファイルでは、PDF のページで確認した記号に修正した。修正した箇所は、全文のファイルの先頭に記載した。
- WT-28 の文は、PDF の 13 ページの最後の行から 14 ページの最初の行に続く。ユニットでは、ページの足の行（「Downloaded from ...」）と 14 ページの柱（「100 • Inglis and Aberdein」）を除いた。

WT-28 の文は、5.2 の 1 個目の因子に強く負荷した 11 個の形容詞を挙げる。因子に強く負荷した形容詞とは、因子分析で因子負荷量が大きい形容詞である。そのような形容詞では、数学者の評定の値が、その因子の値と強く相関する。5.2 は、2 段落目の最後の文で、この因子を美しさの次元（aesthetics dimension）と呼ぶ。そこで、評定の基準になる形容詞を挙げた文を、規則の列に写した。math/checks.md の候補は、このうちの 5 個（striking、ingenious、deep、beautiful、elegant）で評定する。

## 判定者、重大、件数の理由

判定者が L の規則は、エディターが、qmd（Quarto のマークダウン）に記述した LaTeX（数式を組版するマークアップ言語）を参照して判定できる規則である。重大の列は、[math/README.md](README.md)「Math の意図した結果」の三つの結果で決定した。

| ID | 判定者の理由 | 重大の理由 | 件数の理由 |
|---|---|---|---|
| WT-1 | テスト math-symbols が、数式の記号と定義の集合を比べて計数する。 | 意味のない記号を含む式は、読み手が式を正しいと確認できず、意図した結果の一つ目を損なう。 | 1 件の未定義の記号で式を使用できなくなるので、件数で上げる必要がない。 |
| WT-2 | テスト math-symbols が、記号ごとの意味の文字列を計数する。 | 二つの意味を有する記号は、式の解釈を二通りにし、意図した結果の一つ目を損なう。27.5 は、量とその数値に同じ記号を使用すると誤った等式になる例を示す。 | 1 件で式の読み方が二つになるので、件数で上げる必要がない。 |
| WT-3 | テスト math-log が、LaTeX の \log の添え字を参照する。 | 底のない log も、文脈から底を補えることが多い。 | 一つのドキュメントに対数が何個も出る。3 件以上の違反は、対数の書き方を決定する手順の誤りと判断する。 |
| WT-4 | 記号が斜体か、1 文字かは、LaTeX の文字を参照すれば判定できる。 | 立体（斜体でない書体）の変数や複数文字の変数も、記号の定義があれば意味は伝わる。 | 変数は一つのドキュメントに何個も出る。3 件以上の違反は、記号を決定する手順の誤りと判断する。 |
| WT-5 | 量の名前か略語かは、LaTeX の \text や添え字の文字を参照すれば判定できる。 | 名前で記述した式も、量の関係は読み手に伝わる。 | 同上。 |
| WT-6 | 値の後に単位の記号があるかは、文字を参照すれば判定できる。 | 単位のない値は、読み手が値の大きさを決定できず、意図した結果の一つ目を損なう。 | 1 件で値を使用できなくなるので、件数で上げる必要がない。 |
| WT-7 | 記号と意味を ISO 80000-2 の表に照らす判定で、エディターが記号の文字を参照して照らす。 | ISO 80000-2 と違う記号も、ドキュメントが定義すれば意味は伝わる。 | 記号は一つのドキュメントに何個も出る。3 件以上の違反は、記号を選択する手順の誤りと判断する。 |
| WT-8 | 二つの数式の記号の間に語があるかは、qmd の文の文字を参照すれば判定できる。 | 記号が並んでも、各記号の定義があれば式の意味は読み手に伝わる。 | 数式を含む文は一つのドキュメントに何個も出る。3 件以上の違反は、文を記述する手順の誤りと判断する。 |
| WT-9 | 文の最初の文字が数式かは、qmd の文の文字を参照すれば判定できる。 | 同上。 | 同上。 |
| WT-10 | 文の中の記号 ∴、⇒、∀、∃、∋ は、LaTeX の命令（\therefore、\Rightarrow、\forall、\exists、\ni）を参照すれば判定できる。 | 記号で記述した文も、各記号の意味が規定されているので、主張の内容は読み手に伝わる。 | 同上。 |
| WT-27 | 二つの記号が同じ量を表すかは、式の意味を解釈する判定で、ドキュメントの分かりやすさの判定である。最終成果物では人間が判定する（決定 41、58）。 | 同じ量の記号が二つあっても、各記号の定義があれば式は正しく解釈できる。 | ドキュメントの全体を一つの判定で確認するので、違反は 1 件までである。 |
| WT-28 | 証明と定式化が美しいかは、Inglis 2015 の美しさの因子の形容詞による評定で、プログラムでは判定できない。途中の成果物ではエディターと人間の両方が評定でき、最終成果物では人間が判定する（決定 41、58）。 | 美しさの評定が低くても、正しさの規則に全て合格した成果物は正しい（math/formalization.md「正しさと美しさ」）。 | 証明と定式化の全体を一つの評定で確認するので、違反は 1 件までである。 |

## パラメーターの値と根拠

### kinds

kind の名前は、[math/checks.md](../../../waiso-auth/math/checks.md) の表の名前である。WT-1 と WT-2 は、同じテスト math-symbols の異なる kind を受け持つ。

### WT-1 の functions

functions は、関数の名前の集合 $F_{\mathrm{fn}}$ で、記号の数から除く名前である。値は、次の二つから取った。

- lg、ln、lb、log、tan：Directives Part 2 の附属書 B。対数の行は lg、ln、lb、$\log_a$ を、記号の行は tg でなく tan を挙げる。
- sin、cos、exp：math/checks.md の既定の値。附属書 B の原文のユニットは、この 3 個を挙げない。ISO 80000-2 の本文で確認する。

### しきい値

$n_{\mathrm{undef}}$、$n_{\mathrm{dup}}$、底のない対数の数のしきい値は、どれも 0 である（[math/formalization.md](../../../waiso-auth/math/formalization.md)「しきい値」）。テストは、kind の行が 1 行でもあれば違反にする。人間が承認した後に、テストはこの値を使用する（決定 57）。

## 本文で確認する点

| 規則 | 確認する箇所 | 確認する点 |
|---|---|---|
| WT-1 | ISO 80000-2 の表 | 関数の名前の一覧。functions の 8 個のほかに、記号の数から除く名前があるか |
| WT-7 | ISO 80000-2 の全体 | 記号の表の箇条の番号。箇条を決定したら、規則を箇条ごとに分割する |

Directives Part 2 の 9.3 と附属書 B は、数式の記号を ISO 80000-2 に従わせる。WT-7 の規格の列には、記号の表を有する ISO 80000-2 を記載した。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-29 | 最初の版 |
| 2026-11-29 | 規則の列に、根拠にした箇条から原文の文を写した。WT-2 と WT-27 の箇条を、写した文がある箇条にした。Knuth 1989 の WT-8〜WT-10 と、Inglis 2015 の WT-28 を追加した。列の見出しを「テスト」にし、値のないセルを「なし」にした |
| 2026-11-29 | Knuth 1989 と Inglis 2015 の全文を保存し、根拠の箇条をユニットにしたので、WT-8〜WT-10 と WT-28 の水準を本文にした。WT-28 の規則の列を、評定の基準になる形容詞を挙げた文にした。節「規則の列に写した文」を追加した |
