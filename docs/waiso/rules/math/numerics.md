# Math の規則の表（不確かさの書き方と、数値計算の値）

## 範囲

このファイルは、Math のプロファイルの 7 個の規則を持つ。対象は、不確かさの評価、数値計算の記録、定式化のドキュメントである。規則は、次の事項を規定する。

- 不確かさの桁と丸め
- 合成標準不確かさの再計算
- 浮動小数点の演算の誤差

どの規則も、プログラムが判定する。表の形と書くときの規則は [README.md](../README.md) に、Math の規則の表の一覧と意図した結果は [math/README.md](README.md) にある。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [math/README.md](README.md) | Math の規則の表の一覧、意図した結果、判定者の決定の方法、候補から変えた点 |
| [math/checks.md](../../../waiso-auth/math/checks.md) | 検査 math-uncertainty と math-recompute の入力、kind、式。元にした候補 WT-11〜WT-17 |
| [math/formalization.md](../../../waiso-auth/math/formalization.md) | 記号 $u_F$、$\kappa_{\mathrm{op}}$、しきい値 $\Theta^{0}_{\text{Math}}$ と $\Theta^{\varnothing}_{\text{Math}}$ |
| [formalization/review.md](../../../waiso-auth/formalization/review.md) | 成果物が書くしきい値の欄と、判定の式 |

## 規格と、規則を立てた範囲

| 規格 | 版 | 規則を立てた範囲 | 原文のユニット |
|---|---|---|---|
| JCGM 100 | 2008-09（第 1 版） | 5.1.2、7.2.6 | 5.1.2、7.2.6 |
| ISO/IEC 10967-1 | 2012（第 2 版） | 5.2.3、5.2.4、A.6 | 5.2.3、5.2.4、A.6 |
| ISO/IEC 10967-2 | 2001（第 1 版） | 5.3.1、5.3.6、A.1 | 5.3.1、5.3.6-01〜5.3.6-03、A.1 |
| ISO/IEC 10967-3 | 2006（第 1 版） | 5.2.1、附属書 A | 5.2.1、annex-a |

JCGM 100 は、発行元が全文を無料で公開している。原文のユニットは .work/units/waiso/jcgm-100/ にある。10967 の 3 本は、ユーザーが手続をして本文を取った規格で（決定 52）、原文のユニットは docs/md-ref/WAISO-JP/math-numerics/ にある。水準は、どの規則も本文である。

## 規則の表

| ID | 規格 | 箇条 | 水準 | 範囲 | 対象 | テスト | 規則 | パラメーター | 判定者 | 分野 | 重大 | 件数 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WT-11 | JCGM 100 | 7.2.6 | 本文 | S | 不確かさの評価 | math-uncertainty | It usually suffices to quote uc(y) and U [as well as the standard uncertainties u(xi) of the input estimates xi] to at most two significant digits, although in some cases it may be necessary to retain additional digits to avoid round-off errors in subsequent calculations. | {"kinds": ["digits"], "max_digits": 2} | P | Math | 0 | 3 |
| WT-12 | JCGM 100 | 7.2.6 | 本文 | S | 不確かさの評価 | math-uncertainty | Output and input estimates should be rounded to be consistent with their uncertainties; for example, if y = 10,057 62 Ω with uc(y) = 27 mΩ, y should be rounded to 10,058 Ω. | {"kinds": ["rounding"]} | P | Math | 0 | 3 |
| WT-13 | JCGM 100 | 5.1.2 | 知識 | S | 不確かさの評価 | math-uncertainty | Equation (10) and its counterpart for correlated input quantities, Equation (13), both of which are based on a first-order Taylor series approximation of Y = f (X1, X2, ..., XN), express what is termed in this Guide the law of propagation of uncertainty (see E.3.1 and E.3.2). | {"kinds": ["combined"]} | P | Math | 1 | なし |
| WT-14 | ISO/IEC 10967-1 | 5.2.4、A.6 | 本文 | S | 数値計算の記録 | math-recompute | rnd errorF shall be the maximum error for the addition, multiplication, and division operations. | {"kinds": ["mismatch-op"], "kappa": {"add": 0.5, "sub": 0.5, "mul": 0.5, "div": 0.5}} | P | Math | 1 | なし |
| WT-15 | ISO/IEC 10967-2 | 5.3.1、5.3.6、A.1 | 知識 | S | 数値計算の記録 | math-recompute | This part has the following maximum error requirements for conformity. | {"kinds": ["mismatch-op"], "kappa": {"hypot": 1, "exp": 0.75, "log": 0.75, "sin": 0.75, "cos": 0.75, "power": 1, "tan": 1, "sinh": 1, "tanh": 1}} | P | Math | 1 | なし |
| WT-16 | ISO/IEC 10967-3 | 5.2.1、附属書 A | 知識 | S | 数値計算の記録 | math-recompute | This part has the following maximum error requirements for conformity. | {"kinds": ["mismatch-op"], "kappa": {"complex-mul": 5, "complex-div": 13, "complex-exp": 7, "complex-power": 15, "complex-sin": 11, "complex-tan": 14}} | P | Math | 1 | なし |
| WT-17 | ISO/IEC 10967-1 | 5.2.3 | 知識 | S | 定式化のドキュメント、不確かさの評価 | math-recompute | The operations (specified below) addF , subF , mulF , divF and, upon denormalisation loss, scaleF,I are approximations of exact mathematical operations. | {"kinds": ["mismatch-composite"], "threshold": "artifact", "compare": "<=", "tolerance": 0, "metric": "relative-error"} | P | Math | 1 | なし |

範囲が S の規則の検査は、[math/checks.md](../../../waiso-auth/math/checks.md)「math-uncertainty」「math-recompute」にある。Math の検査のパッケージを作るまでは、そのファイルが検査を規定する。

## 規則の列に写した文

規則の列には、原文のユニットの文を、ユニットの文字のとおりに写した。ユニットは、PDF から取り出した文字なので、添え字と記号が次のように変わる。

- WT-11、WT-12 の uc(y)、u(xi)、xi：$u_c(y)$、$u(x_i)$、$x_i$ である。
- WT-13 の f (X1, X2, ..., XN)：$f(X_1, X_2, \ldots, X_N)$ である。
- WT-14 の rnd errorF：$\mathit{rnd\_error}_F$ である。
- WT-17 の addF、subF、mulF、divF、scaleF,I：$\mathit{add}_F$、$\mathit{sub}_F$、$\mathit{mul}_F$、$\mathit{div}_F$、$\mathit{scale}_{F,I}$ である。

WT-15 と WT-16 の文は、A.1 と附属書 A の A.1 で、最大誤差のパラメーターの区間の表の前にある文である。区間の値は、節「パラメーターの値と根拠」の kappa に書いた。

## 判定者、重大、件数の理由

どの規則も、範囲が S で、[WAISO-Auth の generalization.md](../../../waiso-auth/generalization.md)「判定者の分類の方法」の P の条件を満たす。値は YAML の欄 uncertainty か、数値計算の記録の欄 computations にあり、検査が再計算する。重大の列は、[math/README.md](README.md)「Math の意図した結果」の三つの結果で決定した。

| ID | 判定者の理由 | 重大の理由 | 件数の理由 |
|---|---|---|---|
| WT-11 | 検査 math-uncertainty が、10 進の文字列の有効数字を計数する。 | 7.2.6 は、桁の多すぎる値を避けるとする。桁が多くても、不確かさの値そのものは正しい。 | 不確かさの行は一つの評価に何行もある。3 件以上の違反は、値を書く手順の誤りと見る。 |
| WT-12 | 検査 math-uncertainty が、推定値と不確かさの最後の桁の位を比べる。 | 桁を多く保持した推定値も、不確かさと共に読めば、値の範囲は正しく伝わる。 | 同上。 |
| WT-13 | 検査 math-uncertainty が、SymPy で偏微分を計算し、式（10）で $u_c$ を再計算する。 | 合わない $u_c$ は、測定の結果のばらつきを誤って伝え、意図した結果の一つ目を損なう。 | 1 件の誤った $u_c$ で結果が使えなくなるので、件数で上げる必要がない。 |
| WT-14 | 検査 math-recompute が、mpmath で真の値を計算する。 | 最大誤差の許容値を超える値は、計算の結果として使えず、意図した結果の一つ目を損なう。 | 1 件の誤った値で結果が使えなくなるので、件数で上げる必要がない。 |
| WT-15 | 同上。 | 同上。 | 同上。 |
| WT-16 | 同上。 | 同上。 | 同上。 |
| WT-17 | 検査 math-recompute が、合成した計算の行ごとに相対誤差を計算し、最大値を返す。 | 成果物が決定した精度を達成できない計算は、成果物の数値の結論を支えず、意図した結果の一つ目を損なう。 | 検査は、成果物ごとに 1 個の値を返すので、件数で上げる必要がない。 |

## パラメーターの値と根拠

### WT-11 の max_digits

2 は、JCGM 100 の 7.2.6 の値である。7.2.6 は、$u_c$ と $U$ を、多くの場合、有効数字 2 桁までで示せば十分であるとする。人間が承認した後に、検査はこの値を使う（決定 57）。

### kappa

kappa は、演算の名前 op ごとの最大誤差のパラメーター $\kappa_{\mathrm{op}}$ である。単位は ulp（unit in the last place。浮動小数点の値の最後の桁の 1 単位）である。値は、[math/checks.md](../../../waiso-auth/math/checks.md)「math-recompute」の表と同じである。

- WT-14：10967-1 の A.6 は、$\mathit{rnd\_error}_F$ を 0.5 以上 1 以下とする。型が ISO/IEC 60559 に適合するときは、区間の最小値の 0.5 にした（math/checks.md の仮説）。
- WT-15：10967-2 の A.1 の区間の最大値に、$\mathit{rnd\_error}_F = 0.5$ を入れた値である。hypot は 1 である。exp、対数、sin、cos は $1.5 \cdot \mathit{rnd\_error}_F = 0.75$ である。power、tan、sinh、tanh は $2 \cdot \mathit{rnd\_error}_F = 1$ である。5.3.6 は、自然対数と、底が 2 と 10 の対数の誤差を、exp の最大誤差のパラメーターで規定する。底が引数の対数の誤差は、power の最大誤差のパラメーターで規定する。そのため、log の値は底が e、2、10 の対数に使い、底が引数の対数には power の値を使う。
- WT-16：10967-3 の附属書 A の A.1 の区間の最大値である。

kappa の値は、条件が付く値である。検査がこの値を使うのは、計算が 1 個の演算で、型が ISO/IEC 60559 に適合するときである。決定 57 で、この値は既定の値 $\Theta^{0}_{\text{Math}}$ になる。人間が承認した後に、検査はこの値を使う。

WT-16 の演算の名前には、末尾に _complex を付けた。10967-3 は、複素数の演算を $\mathit{mul}_{c(F)}$ の形で書き、実数の演算と区別する。math/checks.md は、記録の欄 op で複素数の演算を区別する名前を規定していない。そのため、この名前は仮説である。

### WT-17 の threshold、compare、tolerance、metric

- threshold：artifact。10967 は、演算ごとの最大誤差を規定し、合成した計算の誤差を規定しない（math/formalization.md の $\Theta^{\varnothing}_{\text{Math}}$）。そのため、成果物が評価の前に書く（決定 42、57）。
- compare：相対誤差は小さいほど良いので、<= にした。
- tolerance：0。相対誤差の値は、計算によって $10^{-16}$ から $10^{-3}$ の程度まで変わる。差の許容値を一つの数で決定すると、小さい値では大きすぎ、大きい値では小さすぎる。そこで、成果物は、検査が出力した $\hat v_q(\delta)$ の 10 進の文字列（有効数字 17 桁）を、そのまま欄 results.WT-17.value に書く。binary64 の値は、17 桁の 10 進の文字列から同じ値に戻る。
- metric：relative-error は、math/checks.md の $\hat v_q(\delta)$ である。

対象の型は、qmd の定式化のドキュメントと不確かさの評価にした。数値計算の記録は JSON で、YAML のヘッダーを持たない。review.md の $Q^{\varnothing}$ の式は、対象の形式を、qmd（Quarto のマークダウン）、markdown、TPL（管理システムが出力するタスクの計画）の JSON に限る。成果物は、記録のパスを欄 results.WT-17.records に書く。

## 本文で確認する点

このファイルの規則は、どれも水準が本文である。本文で再び確認する点はない。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-29 | 最初の版 |
| 2026-11-29 | 規則の列を、根拠の箇条の原文の文にした。節「規則の列に写した文」を追加した。列の見出しを「テスト」にし、値のないセルを「なし」にした |
| 2026-11-30 | WT-16 の kappa のキーを、テストの実装の演算の名前（complex-mul など）に合わせた。WT-24 の読み込まれないパラメーター schema を削除した。テストの実装は、WT-11 の max_digits、WT-14〜WT-16 の kappa を読み込み、WT-1 の functions を既定の関数の名前に追加する |
