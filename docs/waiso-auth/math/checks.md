# Math のテストと規則の候補

## Scope

このファイルは、[formalization.md](formalization.md)「テスト」の 8 個のテストについて、次の事項を規定する。

- 入力
- 指摘の種類 kind
- 判定の式

節「規則の候補」に、Math の規則の候補を列挙する。証明のテストは Software の sw-proof を使用し、このファイルでは規定しない。このファイルでは、調査と決定のどちらにもない主張の文の後に、「（仮説）」を付ける。

## References

| ドキュメント | 内容 |
|---|---|
| [formalization.md](formalization.md) | $\Pi_{\text{Math}}$、型、しきい値、$\mathrm{accept}(t)$ |
| [formalization/review.md](../formalization/review.md) | 判定の値、成果物が記載するしきい値 $Q^{\varnothing}$ |
| [software/languages.md](../software/languages.md) | Lean の証明のテストと comparator.json |
| [docs/waiso/rules/README.md](../../waiso/rules/README.md) | 規則の表の列 |
| [formalization/tree.md](../formalization/tree.md) | 指摘の行の形 |
| [software/criticality-record.md](../software/criticality-record.md) | 承認の状態を記録に記載する形 |
| [decisions.md](../decisions.md)、[decisions/docs-management-math.md](../decisions/docs-management-math.md) | 決定 42、57〜59 |
| [design-branches.md](design-branches.md) | 変更 H6 の設計。定理と証明の対応の記録の行と、行ごとの判定 |

## Glossary

このドキュメントの略語は [formalization.md](formalization.md)「Glossary」にある。

## ツール

| ツール | バージョンとライセンス | 使用するテスト |
|---|---|---|
| LaTeXML | 0.8.8、パブリックドメイン | math-symbols。qmd の数式を MathML にする |
| SymPy | 1.14.0、BSD | math-uncertainty。偏微分を計算する |
| mpmath | 1.3.0、BSD-3-Clause | math-recompute。真の値を計算する |
| Python の unicodedata | Python の標準ライブラリー | math-z。NFC を計算する |
| lxml | 6.2.0、BSD-3-Clause | math-mathml。RelaxNG のスキーマで検証する |
| Z の型チェッカー fuzz | data/tools.json の roots の下の fuzz/src/fuzz.exe。バージョンは formalization.md「確認する点」 | math-z |
| EBNF のパーサー | waiso_for_math の grammar.py。14977 の 8.1 の構文規則で、再帰下降の構文解析をする | math-ebnf |

## 指摘の形と判定の値

指摘の行は、[tree.md](../formalization/tree.md) の $(\mathit{kind},\ \mathit{location},\ \mathit{value},\ \mathit{message})$ である。判定の値は review.md「判定の値と所見」の式で決定される。ツールが値を出力できないときは、Software と同じく情報不足である。

```math
\mathrm{run}(\delta) = \bot \ \lor\ \text{入力の欄を読み込めない} \ \Rightarrow\ z_q(\delta) = \text{情報不足}
```

## math-symbols

入力は、定式化のドキュメント $\delta$ と、$\delta$ の欄 symbol_tables が挙げる記号表である。テストは、$\delta$ の数式を LaTeXML で MathML にする。記号 $s$ は、mi の要素の文字列か、msub の底と添え字の対「底_添え字」である。$\mathrm{base}(s)$ は $s$ の底である。関数の名前の集合 $F_{\mathrm{fn}}$ は規則のパラメーターの functions に記載する。既定の値は、checks/symbols.py の定数 FUNCTIONS の 26 個の名前で、Directives Part 2 が附属書の表に挙げる名前である。

```math
S(\delta) = \{\, s : s \text{ は } \delta \text{ の数式の記号} \,\} \setminus F_{\mathrm{fn}}, \qquad
D(\delta) = \mathrm{dom}\,\mathrm{symbols}(\delta) \cup \bigcup_{p \in \mathrm{symbol\_tables}(\delta)} \mathrm{dom}\,\mathrm{symbols}(p)
```

```math
n_{\mathrm{undef}}(\delta) = \bigl\lvert \{\, s \in S(\delta) : s \notin D(\delta) \land \mathrm{base}(s) \notin D(\delta) \,\} \bigr\rvert, \qquad
n_{\mathrm{dup}}(\delta) = \bigl\lvert \{\, s \in D(\delta) : \lvert m(s) \rvert > 1 \,\} \bigr\rvert
```

$m(s)$ は $\delta$ と記号表が $s$ に記載した意味の文字列の集合である。テストは空白を一つにまとめてから比べる（仮説）。

| kind | location | value |
|---|---|---|
| undefined-symbol | 数式がある qmd の行 | $s$ |
| duplicate-symbol | symbols の欄のパスと記号 | $s$ と $m(s)$ |

## math-log

入力は定式化のドキュメントの数式の LaTeX である。Directives Part 2 の附属書の表は、底が 10、e、2、$a$ の対数を lg、ln、lb、$\log_a$ で記載するとする。

| kind | 条件 | value |
|---|---|---|
| log-base | `\log` の後に添え字がない | `\log` |
| log-name | `\log` の添え字が 10、e、2 のどれか | 記載した LaTeX と、lg、ln、lb のどれか |

## math-uncertainty

入力は、不確かさの評価の欄 uncertainty の各行である。行は次の欄を有する。数は全て 10 進の文字列で記載する。

- quantity と unit：量の名前と単位
- y、uc、U、k：推定値、合成標準不確かさ、拡張不確かさ、包含係数。U と k はなくてよい
- model：SymPy の式で記載した $y = f(x_1, \dots, x_N)$
- inputs：各入力の name、x、u
- correlated：入力に相関があるか

10 進の文字列 $a$ について、$\mathrm{sig}(a)$ は、0 でない最初の数字から最後に記載した数字までの桁数である。$\mathrm{pos}(a)$ は最後に記載した数字の位を $10^{k}$ と記載したときの $k$ である。例えば「0.0123」では、$\mathrm{sig} = 3$、$\mathrm{pos} = -4$ である。$w$ は、U があれば U で、なければ uc である。

```math
\psi_{\mathrm{digits}} = \mathrm{sig}(u_c) > 2 \ \lor\ \mathrm{sig}(U) > 2, \qquad
\psi_{\mathrm{round}} = \mathrm{pos}(y) \ne \mathrm{pos}(w), \qquad
\psi_{\mathrm{comb}} = \lvert u_c - \hat u_c \rvert > \tfrac{1}{2} \cdot 10^{\mathrm{pos}(u_c)}
```

```math
\hat u_c = \Biggl( \sum_{i=1}^{N} \left( \frac{\partial f}{\partial x_i} \bigg|_{x} \right)^{2} u^{2}(x_i) \Biggr)^{1/2}
```

桁の最大値 2 は JCGM 100 の 7.2.6 による。$\psi_{\mathrm{round}}$ は、7.2.6 の「推定値を不確かさに合わせて丸める」を、最後の位を同じにする条件で記載した（仮説）。

$\hat u_c$ は JCGM 100 の 5.1.2 の式（10）である。許容幅の半単位は、$u_c$ を記載した桁で丸めたときの差である（仮説）。

JCGM 100 で参照した範囲（5.1.2 と 7.2.6）の式は、相関のない入力の式だけである。そのため、このテストは相関のある入力を計算しない。$\mathit{correlated}$ が真の行では、テストは $\psi_{\mathrm{comb}}$ を計算せず、規則 WT-13 の判定の値を情報不足にする。

| kind | location | value |
|---|---|---|
| digits | 行の id | uc か U の文字列と、$\mathrm{sig}$ |
| rounding | 行の id | $\mathrm{pos}(y)$ と $\mathrm{pos}(w)$ |
| combined | 行の id | $u_c$ と $\hat u_c$ |

## math-recompute

入力は、数値計算の記録の computations の各行 $c$ である。行は、次の欄を有する。

- id
- expr：mpmath の式
- inputs：入力の名前と値
- value：記載した値 $v_c$
- datatype：浮動小数点の型
- op：1 個の演算の計算だけが有する演算の名前

datatype は binary32 か binary64 で、$r_F = 2$ である。$p_F$ は 24 か 53、$\mathit{emin}_F$ は $-125$ か $-1021$ である。10967-1 の $\mathit{emin}_F$ は、60559 の emin より 1 大きい（10967-1 の 5.2 の注記 2）。

```math
e_F(x) = \begin{cases} \lfloor \log_{r_F} \lvert x \rvert \rfloor + 1 & \lvert x \rvert \ge r_F^{\,\mathit{emin}_F - 1} \\ \mathit{emin}_F & \text{それ以外} \end{cases}, \qquad
u_F(x) = r_F^{\,e_F(x) - p_F}
```

この式は、10967-1 の 5.2.2 と 5.2.4 である。$f_c$ は真の値で、mpmath が $4 p_F$ ビットの精度で計算する（仮説）。$\rho_c = \tfrac{1}{2} \cdot 10^{\mathrm{pos}(v_c)}$ は、記載した 10 進の値 $v_c$ の丸めの幅である（仮説）。

1 個の演算の行は、次の不等式で判定する。不等式の出典は、演算で次のように分かれる。

- 四則演算：10967-1 の 5.2.1 と A.6
- 初等関数：10967-2 の 5.3.1
- 複素数の演算：10967-3 の 5.2.1。実部と虚部のそれぞれで同じ式を使用する


```math
\psi_{\mathrm{op}}(c) = \lvert v_c - f_c \rvert > \kappa_{\mathrm{op}(c)} \cdot u_F(f_c) + \rho_c
```

$\kappa_{\mathrm{op}}$ の既定の値は、適合する値の区間の最大値である。型が 60559 に適合するときは、10967-1 の A.6 の $\mathit{rnd\_error}_F$ を 0.5 にする（仮説）。

| op | $\kappa_{\mathrm{op}}$ | 出典 |
|---|---|---|
| add、sub、mul、div | 0.5 | 10967-1 の 5.2.1、A.6 |
| hypot | 1 | 10967-2 の A.1 |
| exp と対数、sin と cos | $1.5 \cdot \mathit{rnd\_error}_F = 0.75$ | 10967-2 の 5.3.6、A.1 |
| power、tan、sinh、tanh | $2 \cdot \mathit{rnd\_error}_F = 1$ | 10967-2 の A.1 |
| 複素数の mul、div、exp、power、sin、tan | 5、13、7、15、11、14 | 10967-3 の附属書 A |

op のない行は、複数の演算を合成した計算である。この行の値は、[review.md](../formalization/review.md)「成果物が記載するしきい値」の $Q^{\varnothing}$ の規則で判定する。記録を欄 results.ID.records に挙げた qmd が、$\theta_q(\delta) = \epsilon_{\mathrm{rel}}$ を記載する。$f_c = 0$ の行では、$\lvert v_c \rvert \le \rho_c$ を求める（仮説）。

```math
\hat v_q(\delta) = \max_{c :\ \mathrm{op}(c) \text{ がない},\ f_c \ne 0} \frac{\max\bigl(0,\ \lvert v_c - f_c \rvert - \rho_c\bigr)}{\lvert f_c \rvert}, \qquad
\bowtie_q\ =\ \le
```

| kind | location | value |
|---|---|---|
| mismatch-op | 行の id | $v_c$、$f_c$、$\kappa_{\mathrm{op}} \cdot u_F(f_c) + \rho_c$ |
| mismatch-composite | 記録のパス | $\hat v_q(\delta)$ |

## math-z

入力は Z 仕様である。13568 の 5.2.1 は、Z 仕様が適合する条件を、図 1 の全ての段で誤りがないこととする。段は、次の 4 個である。

- マークアップ
- 字句
- 構文
- 型の推論

13568 の Cor.1 は、6.1 に、文字が NFC であることを追加した。

```math
\psi_{\mathrm{Z}}(\delta) = \bigl(\exists \text{段} :\ \text{誤りがある}\bigr) \ \lor\ \mathrm{NFC}(\delta) \ne \delta
```

5.2.5 で、弱く適合するツールは、適合を決定できないと述べてよい。そのときの判定の値は情報不足である。

| kind | 段 | location |
|---|---|---|
| mark-up-error、lexical-error、syntax-error、type-error | マークアップ、字句、構文、型の推論 | 行と列 |
| not-nfc | Cor.1 の 6.1 | NFC で変わる最初の文字の行と列 |

## math-ebnf

入力は文法のファイルである。パーサーは、14977 の 8.1 が EBNF で記載した EBNF の構文で、文法のファイルを構文解析する。

- syntax-error：4.2〜4.21 の構文に合わない。
- exception：4.7 は、除外の因子が、メタ識別子を含まない因子でも記載できることを求める。$R(e)$ を、除外 $e$ から定義をたどって現れるメタ識別子の集合とする。$R(e)$ の依存のグラフに閉路がなく、全てに定義があれば、$e$ は置き換えでメタ識別子を含まない因子になる。テストはこの条件を満たさない $e$ を指摘する。この条件は十分条件である。そのためテストは、閉路を有する除外を、その除外が正規の文法であっても指摘する（仮説）。
- invalid-sequence：7.8 の表 4 の文字の列 $T_4$ が、終端の文字列と特殊な列の外にある。$T_4$ は「(*)」を含む（7.8 の注記）。ほかの要素は、formalization.md「確認する点」で確認する。

## math-mathml

入力は数式の MathML である。

| kind | 条件 | 出典 |
|---|---|---|
| not-well-formed | 整形式の XML でない | 40314 の A.1 |
| namespace | 根の要素の名前空間が http://www.w3.org/1998/Math/MathML でない | 40314 の A.1 |
| schema | RelaxNG のスキーマ mathml3.rng に合わない | 40314 の 2.3.1、A.2 |
| merror | merror の要素がある | 40314 の 2.3.2 |

2.3.2 は入力の誤りを merror で示すことを認める。merror が残る成果物は、変換に失敗している。そこで、テストは merror の要素を違反にする（仮説）。

## math-theorems

入力は次の三つである。

- 定理と証明の対応の記録 $\delta_{\mathrm{rec}}$
- 記録が挙げる定式化のドキュメント
- ブランチごとの証明の SARIF

記録の欄 theorems の行 $r$ は 1 個の定理に対する 1 本のブランチである。行の欄は [design-branches.md](design-branches.md)「THM の行の欄」の表にある。欄 lean を有し欄 branch を有しない既存の行は、ブランチ lean の行として解釈する。

$\mathrm{Thm}_{\mathrm{doc}}$ は、記録が挙げる qmd の div のうち、ラベルの先頭が thm-、lem-、cor-、prp- のどれかである div の集合である。$R(t)$ はラベルが $t$ である行の集合である。

```math
\psi_{\mathrm{thm}}(\delta_{\mathrm{rec}}) = \exists t \in \mathrm{Thm}_{\mathrm{doc}} :\ R(t) = \emptyset \ \lor\ \exists r \in R(t) :\ k(r) \ne \bot
```

行 $r$ には、次の表の no-formal-proof から statement-changed までの 4 個の条件をこの順に適用する。$k(r)$ は最初に成り立つ条件の kind で、どの条件も成り立たないときは $k(r) = \bot$ である。テストは、$R(t) = \emptyset$ の定理に no-record の行を返し、$k(r) \ne \bot$ の行 $r$ に kind $k(r)$ の行を返す。

| kind | 条件 |
|---|---|
| no-record | $R(t) = \emptyset$ |
| no-formal-proof | $\lambda(r) \notin \mathrm{Thm}\bigl(P(r)\bigr)$ |
| proof-rejected | $\mathrm{rej}(r)$ |
| not-approved | $\sigma(r) \ne \text{承認}$ |
| statement-changed | $H\bigl(\mathrm{stmt}_{b(r)}(P(r), \lambda(r))\bigr) \ne h^{*}(r)$ |

```math
\mathrm{rej}(r) \iff \exists \rho \in \mathrm{SARIF}\bigl(S(r)\bigr) :\ \mathrm{file}(\rho) = \lambda(r) \ \lor\ \bigl(\mathrm{rule}(\rho) = \mathit{KERNEL} \land \mathrm{file}(\rho) \notin \mathrm{Thm}(P(r))\bigr)
```

記号は design-branches.md のものである。$\mathit{KERNEL}$ は checks/theorems.py の定数 KERNEL の値で、$\mathrm{rej}(r)$ の 2 個目の項はプロジェクト全体の失敗を表す。値を計算できない kind の行は、判定の値 z を情報不足にする（design-branches.md「計算できない値」）。

## 規則の候補

規則の ID の群の記号は WT である。WT は、[docs/waiso/rules/README.md](../../waiso/rules/README.md)「表の形」の ID の列に記載されている。規則の表の列「分野」の値は全て Math で、列「件数」の値は全て「なし」である。判定者を LH とする 2 個の規則は $Q^{\text{Math}}_{\mathrm{aes}}$ に属し、ほかの 26 個は $Q_{\mathrm{corr}}$ に属する。しきい値の出典の列の「成果物」は、決定 42 の値を表す。

| ID | 規格 | 箇条 | 水準 | 範囲 | 判定者 | テストと kind | 規則 | しきい値の出典 | 重大 |
|---|---|---|---|---|---|---|---|---|---|
| WT-1 | Directives Part 2 | 27.5 | 本文 | S | P | math-symbols、undefined-symbol | 数式の記号は、全て意味を定義する。 | 27.5 | 1 |
| WT-2 | Directives Part 2 | 27.5、5.6 | 本文 | S | P | math-symbols、duplicate-symbol | 一つの記号は、一つの意味だけを有する。 | 27.5 | 1 |
| WT-3 | Directives Part 2 | 附属書の表 | 本文 | S | P | math-log | 対数は、lg、ln、lb、$\log_a$ で底を示す。 | 附属書の表 | 0 |
| WT-4 | Directives Part 2 | 27.5 | 本文 | W' | L | なし | 変数は、斜体の 1 文字の記号で記載する。 | なし | 0 |
| WT-5 | Directives Part 2 | 27.5 | 本文 | W' | L | なし | 数式は、量を記号で表す。 | なし | 0 |
| WT-6 | Directives Part 2 | 9.3 | 本文 | W' | L | なし | 値には単位を示す。 | なし | 1 |
| WT-7 | ISO 80000-2 | 全体 | 知識 | W' | L | なし | 数式の記号は、ISO 80000-2 の表の記号と意味に従う。 | なし | 0 |
| WT-8 | Knuth ら | §1 の 1 | 本文 | W' | L | なし | 別の数式の記号の間に、語を置く。 | なし | 0 |
| WT-9 | Knuth ら | §1 の 2 | 本文 | W' | L | なし | 文は、語で開始する。 | なし | 0 |
| WT-10 | Knuth ら | §1 の 3 | 本文 | W' | L | なし | 文の中では、⇒、∀、∃ を語で記載する。 | なし | 0 |
| WT-11 | JCGM 100 | 7.2.6 | 本文 | S | P | math-uncertainty、digits | $u_c$ と $U$ は、有効数字 2 桁以下で示す。 | 7.2.6 | 0 |
| WT-12 | JCGM 100 | 7.2.6 | 本文 | S | P | math-uncertainty、rounding | 推定値は、不確かさと同じ位で丸める。 | なし | 0 |
| WT-13 | JCGM 100 | 5.1.2 | 本文 | S | P | math-uncertainty、combined | 相関のない入力の $u_c$ は、式（10）で再計算した値と合う。 | 丸めの半単位（仮説） | 1 |
| WT-14 | ISO/IEC 10967-1 | 5.2.4、A.6 | 本文 | S | P | math-recompute、mismatch-op | 1 個の四則演算の値は、真の値から $\kappa_{\mathrm{op}} \cdot u_F$ 以内にある。 | A.6 | 1 |
| WT-15 | ISO/IEC 10967-2 | 5.3.1、A.1 | 本文 | S | P | math-recompute、mismatch-op | 1 個の初等関数の値は、真の値から $\kappa_{\mathrm{op}} \cdot u_F$ 以内にある。 | A.1 | 1 |
| WT-16 | ISO/IEC 10967-3 | 5.2.1、附属書 A | 本文 | S | P | math-recompute、mismatch-op | 1 個の複素数の演算の値は、実部と虚部のそれぞれで、真の値から $\kappa_{\mathrm{op}} \cdot u_F$ 以内にある。 | 附属書 A | 1 |
| WT-17 | ISO/IEC 10967-1 | 5.2.3 | 本文 | S | P | math-recompute、mismatch-composite | 複数の演算を合成した計算の値は、真の値との相対誤差が、成果物が記載した $\epsilon_{\mathrm{rel}}$ 以下である。 | 成果物（10967 は合成した計算の誤差を規定しない。） | 1 |
| WT-18 | ISO/IEC 13568 | 5.2.1 | 本文 | S | P | math-z、4 個の段の kind | Z 仕様は、マークアップ、字句、構文、型の推論の全ての段で、誤りの数が 0 である。 | 5.2.1 | 1 |
| WT-19 | ISO/IEC 13568 | Cor.1 の 6.1 | 本文 | S | P | math-z、not-nfc | Z 仕様の文字は NFC である。 | なし | 0 |
| WT-20 | ISO/IEC 14977 | 4.2〜4.21、8.1 | 本文 | S | P | math-ebnf、syntax-error | 文法は、EBNF の構文に従う。 | なし | 1 |
| WT-21 | ISO/IEC 14977 | 4.7 | 本文 | S | P | math-ebnf、exception | 除外は、メタ識別子を含まない因子でも記載できる。 | なし | 1 |
| WT-22 | ISO/IEC 14977 | 7.8 | 本文 | S | P | math-ebnf、invalid-sequence | 表 4 の文字の列は、終端の文字列か特殊な列の中だけに記載する。 | なし | 0 |
| WT-23 | ISO/IEC 40314 | A.1 | 本文 | S | P | math-mathml、not-well-formed と namespace | MathML は、MathML の名前空間を使用する整形式の XML である。 | なし | 1 |
| WT-24 | ISO/IEC 40314 | 2.3.1、A.2 | 本文 | S | P | math-mathml、schema | MathML は、RelaxNG のスキーマに合う。 | なし | 1 |
| WT-25 | ISO/IEC 40314 | 2.3.2 | 本文 | S | P | math-mathml、merror | MathML の merror の要素の数は、0 である。 | なし | 0 |
| WT-26 | Directives Part 2 | 27.5 | 本文 | S | P | math-theorems | 全ての定理は、受理された形式の証明と、人間が承認した文を有する（決定 59）。 | 決定 59 | 1 |
| WT-27 | Directives Part 2 | 4、5.6 | 本文 | N | LH | なし | 定式化は、ドキュメントの全体で、一つの概念を一つの記号と一つの語で表す。 | なし | 0 |
| WT-28 | Inglis・Aberdein | 5.2 | 本文 | F | LH | なし | 評定者は、証明と定式化を、美しさの因子の 5 個の形容詞（striking、ingenious、deep、beautiful、elegant）で評定する。評定者が美しくないと判定すると、違反である。 | なし | 0 |

WT-26 は、27.5 の「数式は数学的に正しい形で書く」を、決定 59 の形式の証明で確認する規則である。水準が本文なので、違反は不適合になり、扱いは差戻しである。

水準ごとの数は、本文が 27 個、無料が 0 個、知識が 1 個である。ISO 80000-2 の試し読みは、表の目的（JIS Z 8000-2 の 0.1）だけを示し、記号の表を示さない。そのため、WT-7 は知識である。WT-8〜WT-10 と WT-28 の出典は、講義録と論文である。どちらも standards.tsv にないので、規格の表に置くかを人間が決定する。

## Change history

| 日付 | 変更 |
|---|---|
| 2026-11-28 | 最初のバージョン |
| 2026-11-28 | ID の群の記号 WT を、決定された記号として規則の表の一覧に追加した |
| 2026-12-01 | 変更 H6 の実装に合わせて、節「math-theorems」をブランチごとの行の判定にした。ツールの表を、design.md のバージョンとモジュールに合わせた。WT-2、WT-5、WT-9、WT-18、WT-22、WT-25 の規則の文を、満たす条件の形で記載した |
| 2026-12-03 | 見出しを、ISO/IEC/IEEE 15289:2019 の 7.2 にある項目名にした。略語の表を formalization.md「Glossary」への参照にした。ツールの表にライセンスを追加した |
