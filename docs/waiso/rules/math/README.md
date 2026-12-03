# Math の規則の表の一覧と意図した結果

## 範囲

このディレクトリーは、Math（数学のプロファイル）の規則の表を格納する。このファイルは、次の事項を記述する。

- 規則の表のファイルの一覧と、規則の数
- 重大の列を決定する、Math の意図した結果
- 判定者の決定の方法
- 元にした候補（[math/checks.md](../../../waiso-auth/math/checks.md) の WT-1〜WT-28）から変えた点
- 既にある規則との統合
- Knuth 1989 と Inglis 2015 の規則

このファイルは、規則の表を格納しない。表の形と記述の規則は [README.md](../README.md) にある。docs/waiso/rules/ は、Docs（ドキュメント）、MG（マネジメント）、Math の規則の表を、分野ごとのサブディレクトリーに分割する。Math の規則の表のファイルは、このディレクトリーに置いた。管理システムは、docs/waiso/rules/ の直下とサブディレクトリーの両方の表を読み込む（src/WAISO-harness/waiso/rules.py）。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [README.md](../README.md) | 規則の表の形と、判定者、分野、重大、件数の決定の方法 |
| [math/checks.md](../../../waiso-auth/math/checks.md) | 元にした 28 個の候補と、Math の 8 個のテスト |
| [math/formalization.md](../../../waiso-auth/math/formalization.md) | Math の型と形式、正しさと美しさ、$\mathrm{accept}(t)$、しきい値 |
| [WAISO-Auth の generalization.md](../../../waiso-auth/generalization.md) | 判定者の分類の式 |
| [profiles/generalization.md](../../../waiso-auth/profiles/generalization.md) | 3 個のプロファイル（Design、SW（ソフトウェア）、NW（ニューラルウェア））で使用した、判定者の分類の式 |
| [translation-docs-management-math.md](../../translation-docs-management-math.md) | 規則が根拠にする節と、その節を含む原文のユニット |
| [decisions/docs-management-math.md](../../../waiso-auth/decisions/docs-management-math.md) | 決定 49〜60 |
| [notation/README.md](../../../sources/standards/math/notation/README.md) | Knuth 1989 と Inglis 2015 の書誌、全文のファイル、取得した日付と URL |
| [tools/check/rules_math.py](../../../../tools/check/rules_math.py) | このディレクトリーの表が、計画のフェーズ 5 の合格基準を満たすかを確認するスクリプト |
| [tools/check/rule_quotes.py](../../../../tools/check/rule_quotes.py) | 規則の列が、原文のユニットの文の引用かを確認するスクリプト |

## 規則の表のファイル

Math の規則は、主題ごとに 3 個のファイルに分割した。表の EBNF は拡張バッカス・ナウア記法（Extended Backus-Naur Form）、MathML は数式を記述するマークアップ言語（Mathematical Markup Language）である。規則は、全部で 28 個である。識別番号は、docs/waiso/rules/ を起点にしたパスである。改訂の記号は、各ファイルにある変更の履歴の表の、行の数である（[README.md](../README.md)「ファイルの一覧」）。

| 識別番号 | 題名 | 改訂 | 種類 | 主題 | 規則 | 数 |
|---|---|---|---|---|---|---|
| [math/notation.md](notation.md) | Math の規則の表（数式の記号、対数、単位、数式を含む文、記号の一貫性、美しさの評定） | 3 | 規則の表 | 数式の記号、対数、単位、数式を含む文、記号の一貫性、美しさの評定 | WT-1〜WT-10、WT-27、WT-28 | 12 |
| [math/numerics.md](numerics.md) | Math の規則の表（不確かさの書き方と、数値計算の値） | 2 | 規則の表 | 不確かさの書き方と、数値計算の値 | WT-11〜WT-17 | 7 |
| [math/formal.md](formal.md) | Math の規則の表（Z 仕様、EBNF の文法、MathML、定理と形式の証明） | 2 | 規則の表 | Z 仕様、EBNF の文法、MathML、定理と形式の証明 | WT-18〜WT-26 | 9 |

テストごとの規則の数は、次のとおりである。8 個のテストの各々に、規則が 1 件以上ある。

| テスト | 規則 | 数 |
|---|---|---|
| math-symbols | WT-1、WT-2 | 2 |
| math-log | WT-3 | 1 |
| math-uncertainty | WT-11〜WT-13 | 3 |
| math-recompute | WT-14〜WT-17 | 4 |
| math-z | WT-18、WT-19 | 2 |
| math-ebnf | WT-20〜WT-22 | 3 |
| math-mathml | WT-23〜WT-25 | 3 |
| math-theorems | WT-26 | 1 |

水準ごとの数は、本文が 27 個、知識が 1 個（WT-7）である。

## 規則の列の書き方

規則の列には、根拠にした箇条から、原文の文をそのまま写した（ユーザーの指示、2026-11-29）。水準が本文の規則の文は、原文のユニット（.work/units/waiso/units.jsonl と、docs/md-ref/WAISO-JP/ の購入した本文のユニット）の文字のとおりである。ユニットは PDF から取り出した文字なので、添え字が行の文字に並び、行の終わりで分割した語にハイフンと空白が入る。各ファイルの節「規則の列に写した文」に、その箇所を記載した。水準が知識の規則は、根拠にした資料の文を写し、資料を notation.md の節「水準が知識の規則の資料」に記載した。

tools/check/rule_quotes.py で確認した結果、引用でない規則は 0 件である。WT-3 の根拠は、附属書 B の表 B.1 である。前のユニットでは、表の左の列の語（「expressing」「logarithm」）が、右の列の文の途中にあった。2026-11-29 の修正で、tools/segment/ の切り分けは、表の左の列の語を、行ごとに右の列の文の前に置く（text_spans.table_lines）。

## Math の意図した結果

3 個のファイルの重大の列は、どれも次の三つの意図した結果で決定した。違反が意図した結果を損なう規則に、重大の 1 を付ける（[README.md](../README.md)）。

- 読み手が、数式と数値の結果を正しいと確認して使用できること
- Z 仕様、文法、MathML を、規格に適合する処理系が受理すること
- 認証官が審査できること

一つ目は、ISO/IEC Directives Part 2 の 27.5 による。この節は、数式を数学的に正しい形で記述することを求める。二つ目は、次の節による。

- ISO/IEC 13568 の 5.2.1
- ISO/IEC 14977 の 4.2
- ISO/IEC 40314 の 2.3.1 と A.1

どの節も、規格の構文とスキーマに合う文を、その言語の文とする。三つ目の意図した結果は、[README.md](../README.md) が PCB（プリント基板）と CAD（コンピューターによる設計）の意図した結果に挙げた「認証官が審査できること」と同じである。

## 判定者の決定の方法

判定者は、[WAISO-Auth の generalization.md](../../../waiso-auth/generalization.md)「判定者の分類の方法」の式と、[README.md](../README.md) で決定した。範囲が S でない規則の判定者は、原則としてエディター（L）にする。最終の確認は人間が行える。人間（H）にするのは、エディターでは判定できない十分な理由がある規則だけで、その理由を各ファイルの「判定者、重大、件数の理由」の節に記載する（ユーザーの決定、2026-11-29）。

- P：判定に必要なデータの複雑さがクラス 2 以下で、そのデータを成果物が有し、しきい値を理由と共に記録した規則である。範囲は S である。
- L：範囲が W'（弱い）、N（近い）、F（遠い）の規則で、エディターが、成果物の qmd（Quarto のマークダウン）に記述した LaTeX（数式を組版するマークアップ言語）を参照して判定できる規則である。
- H：Math の表には、この規則はない。定理の正しさは、WT-26 で形式の証明に置き換えた（決定 59）。
- LH：美しさと分かりやすさの規則である（決定 41、58）。

判定者ごとの数は、P が 19 個、L が 7 個（WT-4〜WT-10）、LH が 2 個（WT-27、WT-28）である。

MG の規則の表の版 1 は、[profiles/generalization.md](../../../waiso-auth/profiles/generalization.md)「判定者の分類の方法」の、決定 75 の前の式で判定者を決定した。その式は、LLM（大規模言語モデル）と人の判定の一致を測定した規則だけを L にした。MG の版 2 は、決定 75 に従い、9 個の規則の判定者を H から L にした（[management/README.md](../management/README.md)「判定者の決定の方法」）。Math のドキュメントで一致を測定した結果はない。Math の表は、ユーザーの 2026-11-29 の決定と、[math/formalization.md](../../../waiso-auth/math/formalization.md)「正しさと美しさ」の $Q_{\mathrm{corr}}$ の式に合わせ、WT-4〜WT-10 を L にした。$Q_{\mathrm{corr}}$ の式は、正しさの規則の判定者を P か L とする。

### 美しさの規則

WT-27 は、ドキュメントの全体で一つの量を一つの記号で表す規則である。同じ量の記号が二つあるかは、式の意味を解釈する判定で、ドキュメントの分かりやすさの判定である。WT-28 は、証明と定式化を、Inglis 2015 の美しさの因子の形容詞で評定する規則である。そのため、2 個の規則の判定者を LH にした。途中の成果物では、エディターと人間の両方が判定でき、工程は人間を待たない。最終成果物では人間だけが判定し、人間が違反と判定すると差戻しになる（決定 58）。LH の規則の範囲は、W'、N、F のどれかである。

WT-27 と WT-28 は、math/formalization.md の $Q^{\text{Math}}_{\mathrm{aes}}$ の規則で、正しさの判定 $\mathrm{corr}(\delta)$ に使用しない。WT-28 の水準は本文で、重大は 0 である。そのため、違反の所見は軽微な不適合になる（[WAISO-Auth の generalization.md](../../../waiso-auth/generalization.md)「所見の分類と扱い」）。

## 元にした候補から変えた点

| 候補 | 変えた点 | 理由 |
|---|---|---|
| 全ての候補 | 規則の列に、根拠にした箇条から原文の文を写した | 規則は規格の要求そのもので、言い換えと要約をしない（ユーザーの指示、2026-11-29） |
| WT-2、WT-27 | WT-2 の箇条を 27.5 に、WT-27 の箇条を 5.6 にした | 規則の列に写した文がある箇条である |
| WT-3 | 箇条を「附属書の表」から「附属書 B」にした | 対数の書き方は、Directives Part 2 の附属書 B の表 B.1 にある。原文のユニットは annex-b である |
| WT-15 | 箇条に 5.3.6 を追加した | 対数の最大誤差は、5.3.6 が exp の最大誤差のパラメーターで規定する。kappa の対数の値の根拠である |
| WT-17 | 対象を、数値計算の記録から、定式化のドキュメントと不確かさの評価にした | review.md の $Q^{\varnothing}$ の式は、対象の形式を qmd、markdown、TPL（管理システムが出力するタスクの計画）の JSON に限る。数値計算の記録は、TPL でない JSON なので、式の対象の形式に含まれない |
| WT-24 | 箇条を A.2 にした | 2.3.1 の文は、ユニットの中で、行の終わりで分割した語にハイフンと空白が入る（「to- gether」）。そこで、同じスキーマによる検証を求める A.2 の文を、規則の列に写した（formal.md「規則の列に写した文」） |
| WT-27 | 語の一貫性の部分を WI-33 に統合し、規則を記号の一貫性に限った。範囲を N から F にした | 節「既にある規則との統合」。ドキュメントの全体を参照する判定なので、範囲は F である |
| WT-8〜WT-10、WT-28 | 規格を Knuth 1989 と Inglis 2015 にした | 節「Knuth 1989 と Inglis 2015 の規則」 |
| WT-28 | 規則の列を、5.2 の美しさの因子の形容詞を挙げた文にした | 評定の基準を規定する文である（決定 58、[notation.md](notation.md)「規則の列に写した文」） |
| WT-3〜WT-5、WT-7〜WT-12、WT-22、WT-25 | 件数を 3 にした | どれも重大が 0 で、一つの成果物に同じ違反が何件も出る規則である（[README.md](../README.md)） |

## 既にある規則との統合

次の 3 種類の規則と、同じ内容の行があるかを調査した。

- WASo-JP のルール（docs/md-ref/Official-Docs-JP/）：単位の符号の用法をドキュメントの中で統一する Ⅰ-5-(2)-エ がある。WT-6 は、値に単位を示すことを求める。二つは事柄が違うので、統合しなかった。
- organize の規則（docs/organize/rules.md）：工程、ディレクトリー、ファイル、コメント、識別子の規則で、数式と数値の規則はない。
- 既にある WAISO の規則：Math の祖先は SW と Docs である（[formalization/tree.md](../../../waiso-auth/formalization/tree.md)「プロファイルの祖先と型の制約」）。決定 53 で、Math の qmd は 15289 の型も type に有するので、Docs の規則も Math の qmd に適用される。

統合した候補と、統合先の規則は、次のとおりである。

| 候補 | 統合した内容 | 統合先 | 理由 |
|---|---|---|---|
| WT-27 | ドキュメントの全体で、一つの概念を一つの語で表すこと | WI-33（[docs/sentences.md](../docs/sentences.md)） | WI-33 は、1 個のドキュメントの中で、同じ用語を一つの書き方で記述することを求める。根拠の Directives Part 2 の 5.6 も、用語を全体で同じにすることを求める |

内容の近い規則で、統合しなかったものは、次のとおりである。

| 候補 | 近い規則 | 統合しなかった理由 |
|---|---|---|
| WT-1 | WI-2 | WI-2 は、記号と略語の節があることを求める。WT-1 は、数式の記号ごとに、意味の定義があることを求める |
| WT-6 | WE-10、WM-9 | 2 個の規則は、PCB と CAD の規則で、Math の成果物に適用されない |
| WT-26 | WF-17 | [formal.md](formal.md)「WT-26 と WF-17 の関係」 |

## Knuth 1989 と Inglis 2015 の規則

ユーザーの 2026-11-29 の決定で、standards.tsv に Knuth 1989 と Inglis 2015 が追加された。そこで、候補 WT-8〜WT-10 と WT-28 を規則の表に追加した。

ユーザーは、同じ日に、2 本の全文を保存して規則の列に引用することを決定した。ライターは、2 本の PDF を取得し、pdftotext で抜き出した全文を docs/sources/standards/math/notation/ に Markdown で保存した（[notation/README.md](../../../sources/standards/math/notation/README.md)）。PDF は .work/sources/math-notation/ に置いた。

tools/segment/ の切り分けは、2 本の根拠の箇条を、次のユニットにする。

| 規格 | ユニット | 規則 |
|---|---|---|
| Knuth 1989 | 1（§1 のうち、前書きの文と点 1〜3） | WT-8〜WT-10 |
| Inglis 2015 | 5.2（5.2 The Four Factors） | WT-28 |

4 個の規則の水準は、本文である。tools/check/rule_quotes.py で、4 個の規則の列がユニットの文の引用であることを確認した。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-29 | 最初の版 |
| 2026-11-29 | 規則の列を原文の文にした。Knuth 1989 と Inglis 2015 の 4 個の規則を追加し、規則の数を 28 個にした。判定者の決定の方法に、ユーザーの 2026-11-29 の決定を記載した。表の外の候補を記載した前の版の節を、節「Knuth 1989 と Inglis 2015 の規則」にした |
| 2026-11-29 | Knuth 1989 と Inglis 2015 の全文を保存し、WT-8〜WT-10 と WT-28 の水準を本文にした。notation.md の改訂を 3 にした。WT-28 の規則の列の変更を、候補から変えた点に追加した |
