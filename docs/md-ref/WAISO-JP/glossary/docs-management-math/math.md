# Math の規則と検査の用語

## 範囲

このファイルは、[WAISO-JP の用語集](../../glossary.md)の一部である。対象は、数学（Math）のプロファイルの規則と検査が日本語の語で書く概念の用語である。語のソースは、次の規格のユニットである。ユニットは、用語と定義のユニットと、規則が根拠にする節のユニットである。

- JCGM 100、ISO/IEC Guide 98-3、ISO/IEC Guide 98-4、ISO/IEC Guide 99
- ISO/IEC 10967-1、ISO/IEC 10967-3
- ISO/IEC 14977（拡張バッカス・ナウア記法。EBNF）

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [README.md](README.md) | 3 個の表に共通する決め方。語を選んだ条件、行の水準、訳語の選び方 |
| [checks.md](../../../../waiso-auth/math/checks.md) | Math の検査と規則の候補 WT-1〜WT-28 |
| [simulation-nasa.md](../simulation-nasa.md)、[simulation.md](../simulation.md)、[neuralware/data.md](../neuralware/data.md)、[neuralware/evaluation.md](../neuralware/evaluation.md) | 既にある行と、同じ英語の別の概念の行 |

## 既にある行と英語の列の括弧

uncertainty と standard uncertainty は、[simulation-nasa.md](../simulation-nasa.md) と [simulation.md](../simulation.md) に行がある。quantity と quantity value は、[neuralware/data.md](../neuralware/data.md) に行がある。そのため、このファイルには追加していない。

英語の列に括弧を付けた行は、次の 3 行である。

- error（計算した値の誤差）：10967-1 には、例外を指す error の項（4.2.7）もある
- operation（プログラマーが直接使える関数）：[simulation.md](../simulation.md) に、operation（運用）の行がある
- precision（浮動小数点数の桁数）：[neuralware/evaluation.md](../neuralware/evaluation.md) に、precision（分類の適合率）の行がある

次の 6 行の英語にも、括弧を付けた。括弧がないと、tools/check/terms.py が、既にある訳文に外れを出すからである。外れの数は、[README.md](README.md) の「英語の列の括弧」の節に書いた。

- combined standard uncertainty（測定の不確かさ）
- expanded uncertainty（測定の不確かさ）
- coverage factor（測定の不確かさ）
- measurement unit（計量）
- probability distribution（確率論）
- rounding（数値計算）

ISO/IEC 14977 の構文の語の英語は、規格の本文のとおり、ハイフンを付けて書いた。

## 測定の不確かさ

| 英語 | 訳語 | 種類 | 概念の番号 | 根拠 | 水準 | 注記 |
|---|---|---|---|---|---|---|
| combined standard uncertainty（測定の不確かさ） | 合成標準不確かさ | 優先 | JCGM 100 2.3.4、ISO/IEC Guide 98-3 2.3.4 | 新規。checks.md の uc の語に合わせた。 | 無料 | ほかの量の値から得た測定の結果の標準不確かさを指す。ほかの量の分散と共分散に、測定の結果の変化の度合いで重みを付けた和の、正の平方根である。 |
| expanded uncertainty（測定の不確かさ） | 拡張不確かさ | 優先 | JCGM 100 2.3.5、ISO/IEC Guide 98-3 2.3.5 | 新規。checks.md の U の語に合わせた。 | 無料 | 測定の結果の周りの区間を決める量を指す。区間は、測定対象量に合理的に帰属できる値の分布の大部分を含むと期待できる。 |
| coverage factor（測定の不確かさ） | 包含係数 | 優先 | JCGM 100 2.3.6 | 新規。checks.md の k の語に合わせた。 | 無料 | 拡張不確かさを得るために、合成標準不確かさに掛ける数の係数を指す。JCGM 100 は、通常は 2 から 3 の範囲とする。 |
| measurement unit（計量）、unit of measurement | 測定単位 | 優先 | ISO/IEC Guide 99 1.9 | 新規。 | 無料 | 同じ種類のほかの量と比べて、比を数で表すために、取決めで定めて採用した実数のスカラーの量を指す。Guide 99 は unit も許容用語に挙げる。規則 WT-6 と checks.md は「単位」と書く。 |
| probability distribution（確率論） | 確率分布 | 優先 | ISO/IEC Guide 98-4 3.1.1 | 新規。 | 無料 | 確率変数が導く確率測度を指す。Guide 98-4 は distribution も許容用語に挙げる。MG の checks.md は、コストと日程の同時信頼水準（JCL）の標本を取る分布を「分布」と書く。 |

## 数値計算

| 英語 | 訳語 | 種類 | 概念の番号 | 根拠 | 水準 | 注記 |
|---|---|---|---|---|---|---|
| error（計算した値の誤差） | 誤差 | 優先 | ISO/IEC 10967-1 4.2.6、ISO/IEC 10967-3 4.2.6 | 新規。checks.md の「相対誤差」の語に合わせた。 | 本文 | 計算した値と、数学的に正しい値の差を指す。10967-1 は、rounding error や error bound の句で使うとする。4.2.7 の error は、計算が失敗した例外を指し、別の概念である。 |
| operation（プログラマーが直接使える関数） | 演算 | 優先 | ISO/IEC 10967-1 4.2.16 | 新規。checks.md の語に合わせた。 | 本文 | プログラマーが直接使えることを意図した関数を指す。補助の関数と、理論上の数学の関数は含まない。 |
| precision（浮動小数点数の桁数） | 精度 | 優先 | ISO/IEC 10967-1 4.2.18、ISO/IEC 10967-3 4.2.22 | 新規。checks.md の語に合わせた。 | 本文 | 浮動小数点数の仮数部の桁の数を指す。checks.md の $p_F$ である。 |
| rounding（数値計算） | 丸め | 優先 | ISO/IEC 10967-1 4.2.19、ISO/IEC 10967-3 4.2.23 | 新規。checks.md の語に合わせた。 | 本文 | 演算の正確な結果に近く、目的のデータ型が表せる桁を超えない結果を計算することを指す。 |
| floating point datatype | 浮動小数点の型 | 優先 | ISO/IEC 10967-1 5.2 | 新規。checks.md の語に合わせた。 | 本文 | 10967-1 は、用語と定義の節でなく、5.2 で定める。基数 $r_F$、精度 $p_F$、指数の最大値と最小値などの母数で、値の集合を決める。 |

## EBNF の構文

| 英語 | 訳語 | 種類 | 概念の番号 | 根拠 | 水準 | 注記 |
|---|---|---|---|---|---|---|
| syntactic-exception | 除外 | 優先 | ISO/IEC 14977 4.7 | 新規。checks.md の math-ebnf の語に合わせた。 | 本文 | 除外の記号の後に書く構文の因子を指す。4.7 は、除外が表す記号の列を、メタ識別子を含まない構文の因子でも表せることを求める。 |
| syntactic-factor | 因子 | 優先 | ISO/IEC 14977 4.8 | 新規。checks.md の math-ebnf の語に合わせた。 | 本文 | 構文の一次子（syntactic-primary）を指す。構文の一次子の前に、整数と繰り返しの記号を付けてもよい。 |
| meta-identifier | メタ識別子 | 優先 | ISO/IEC 14977 4.14 | 新規。checks.md の math-ebnf の語に合わせた。 | 本文 | 定義する非終端の記号の名前を指す。構文の規則は、メタ識別子で始まる（4.3）。 |
| terminal-string | 終端の文字列 | 優先 | ISO/IEC 14977 4.16 | 新規。checks.md の math-ebnf の語に合わせた。 | 本文 | 引用符で囲んだ、1 個以上の終端の文字の列を指す。 |
| special-sequence | 特殊な列 | 優先 | ISO/IEC 14977 4.19 | 新規。checks.md の math-ebnf の語に合わせた。 | 本文 | 特殊な列の記号で囲んだ文字の列を指す。中の文字の列は空でもよい。 |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-29 | 最初の版。用語集のバージョン 7 の案 |
