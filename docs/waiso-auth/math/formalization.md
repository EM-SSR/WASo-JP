# プロファイル Math の定式化

## Scope

このファイルは、waiso-for-math が提供するプロファイル $\Pi_{\text{Math}}$ を規定する。$\Pi_{\text{Math}}$ は、Software のプロファイル $\Pi_{\text{SW}}$ の上に作成する（決定 54）。次のものは Software のプロファイルが規定するので、このファイルは [software/](../software/README.md) のファイルを参照する。

- アダプターと、Lean の証明のテスト $\nu_{\text{proof}}$
- ECSS のレビューの列

依頼の言葉は「数学の美しさは芸術だが、数学そのものを芸術にしてはいけない」である。このファイルはこの言葉を、正しさの規則の式と美しさの規則の式の二つで記載する（節「正しさと美しさ」）。[checks.md](checks.md) には、次の事項がある。

- テストごとの入力
- 指摘の種類
- 判定の式
- 規則の候補

「決定 N」は [decisions.md](../decisions.md) の決定である。このファイルでは、調査と決定のどちらにもない主張の文の後に、「（仮説）」を付ける。

## References

| ドキュメント | 内容 |
|---|---|
| [formalization/tree.md](../formalization/tree.md)、[formalization/review.md](../formalization/review.md) | プロファイルの組、型の決定の方法、審査の式、成果物が記載するしきい値、成熟度で変わる判定者 |
| [software/formalization.md](../software/formalization.md)、[software/languages.md](../software/languages.md) | $\Pi_{\text{SW}}$ の式と、Lean の証明のテスト |
| [profiles/generalization-docs-management-math.md](../profiles/generalization-docs-management-math.md)、[profiles/judgment-docs-management-math.md](../profiles/judgment-docs-management-math.md) | 3 個のプロファイルの一般化と判定の式 |
| [decisions/docs-management-math.md](../decisions/docs-management-math.md) | 決定 49〜60 |
| [math-standards](../survey/math-standards.md) | 材料の調査と、出典の記録 |
| [checks.md](checks.md) | テストの規定と、規則の候補 |
| [design-branches.md](design-branches.md) | 変更 H6 の設計。ブランチの種類と、ブランチごとの文の承認 |
| [software/README.md](../software/README.md)、[software/process.md](../software/process.md) | Software のプロファイルのファイルと、SRC と SAN の行 |
| [docs/waiso/rules/README.md](../../waiso/rules/README.md) | 規則の水準の決定の方法 |

## Glossary

| 略語 | 元の用語 |
|---|---|
| ulp | unit in the last place。$F$ の値の最後の桁の 1 単位（ISO/IEC 10967-1 の 4.2.26） |
| qmd | Quarto が読み込む Markdown のファイルの形式（Quarto Markdown） |
| JSON | JavaScript Object Notation |
| MathML | Mathematical Markup Language |
| GUI | グラフィカルユーザーインターフェース（Graphical User Interface） |
| DLMF | 米国国立標準技術研究所（NIST、National Institute of Standards and Technology）の Digital Library of Mathematical Functions |
| NFC | Unicode の正規化形式 C |
| YAML | YAML Ain't Markup Language。qmd のヘッダーのデータの形式 |
| XML | Extensible Markup Language |
| EBNF | 拡張バッカス・ナウア記法（ISO/IEC 14977） |
| OBP | ISO の規格の一部を無料で試し読みできる Web サイト（Online Browsing Platform） |
| SHA-256 | Secure Hash Algorithm 2 の 256 ビットのハッシュ関数 |
| SARIF | 静的解析の結果の交換の形式（Static Analysis Results Interchange Format）。sw-proof は、証明のテストの結果をこの形式で記載する |
| ECSS | 欧州宇宙標準化協力機構（European Cooperation for Space Standardization） |
| SRC、SAN | Software の成果物の記号。ソースコードと、静的解析と証明の結果の SARIF（[software/process.md](../software/process.md)） |
| Cor. | 規格の技術的な正誤表（Technical Corrigendum） |
| P、L、H、LH | 規則の判定者。プログラム、LLM（大規模言語モデル、Large Language Model）のエディター、人間、成熟度で変わる判定者（review.md） |
| SRR、PDR、CDR、QR、AR、ORR | ECSS の 6 回のレビュー。System Requirements Review、Preliminary Design Review、Critical Design Review、Qualification Review、Acceptance Review、Operational Readiness Review |
| RB、TS、DDF、DJF、MGT、MF、OP | ECSS の成果物のファイル。Requirements Baseline、Technical Specification、Design Definition File、Design Justification File、Management File、Maintenance File、Operational |

## Notation for description

| 記号 | 意味 |
|---|---|
| $Q_{\mathrm{corr}}$、$Q^{\text{Math}}_{\mathrm{aes}}$ | Math の正しさの規則と、Math の美しさの規則の集合 |
| $\mathrm{Thm}_{\mathrm{doc}}(\delta)$ | qmd の成果物 $\delta$ が述べる定理の集合 |
| $B(t)$ | 対応の記録にある、定理 $t$ のブランチの種類の集合 |
| $\lambda_i(t)$ | 定理 $t$ をブランチ $i$ で形式化した宣言の名前 |
| $\mathrm{stmt}_i(t)$ | ブランチ $i$ の系統の方法で出力した、定理 $t$ の形式の文 |
| $h^{*}_i(t)$ | 人間が承認した $\mathrm{stmt}_i(t)$ の SHA-256 |
| $\sigma_i(t)$ | 対応の記録に記載する、ブランチ $i$ の文の承認の状態。値は案か承認である |
| $\nu_i$ | ブランチ $i$ のチェッカーの判定。ブランチ lean では $\nu_{\text{proof}}$ |
| $r_F$、$p_F$、$e_F$、$u_F$ | 浮動小数点の型 $F$ の基数、精度、指数の関数、隣り合う値の間隔（ISO/IEC 10967-1 の 5.2、5.2.4） |
| $\kappa_{\mathrm{op}}$ | 演算 op の最大誤差のパラメーター。単位は ulp である |

## 規格

$\mathcal{S}'_{\text{Math}}$ は決定 51 と決定 52 の規格である。本文を買う規格の集合 $B_{\text{Math}}$ は決定 51 で空である。価格が 0 の 6 本は、ユーザーが手続をして本文を取得した（決定 52）。全ての規格で $\pi(s) = \text{可}$ である。根拠は、ISO の規格では決定 1、ほかの発行元の資料では決定 37 である。水準は、規則の内容を確認した資料で決定される（[docs/waiso/rules/README.md](../../waiso/rules/README.md)）。

| 水準 | 規格 | 参照した範囲 |
|---|---|---|
| 本文 | ISO/IEC 10967-1:2012、10967-2:2001、10967-3:2006、13568:2002 と Cor.1:2007、14977:1996、40314:2016 | ユーザーが手続をした本文（決定 52）。テキストは .work/waiso-auth/purchased/text/ にある |
| 本文 | JCGM 100:2008 | 5.1.2 と 7.2.6 |
| 無料 | ISO 80000-2:2019 | JIS Z 8000-2 の試し読み（まえがき、0.1、箇条 1）と、OBP の箇条の題名 |
| 知識 | JCGM 200、OpenMath 2.0、DLMF、ISO 80000-1、IEC 80000-13、ISO/IEC 60559、ISO 3534-1〜-4、5725-1〜-6、16269-4、-6、-7、-8、ISO/IEC Guide 98-1、-3、-4、-6、Guide 99、ISO/IEC 13817-1 | 書誌と要旨 |

W3C（World Wide Web Consortium）の MathML 3.0 Second Edition は、ISO/IEC 40314 と同じ内容である。そのため、MathML の規則は 40314 の箇条を参照する。数式の記載の規則は、ISO/IEC Directives Part 2:2021 の次の箇所を参照する。

- 4
- 5.6
- 9.3
- 27.5
- 附属書の表

この指針は $\mathcal{S}'_{\text{Docs}}$ の規格である（決定 49）。Math の祖先には Docs がある（決定 53、54）。

## Software との関係

$(\text{Math},\ \text{SW}) \in E_\Pi$ で、Math は SW を通して Docs も使用する（決定 53、54）。

```math
\mathrm{anc}(\text{Math}) = \{\text{SW}\} \cup \mathrm{anc}(\text{SW}) = \{\text{SW},\ \text{Docs}\}, \qquad
K_{\text{Math}} = K_0 \cup K'_{\text{Docs}} \cup K'_{\text{SW}} \cup K'_{\text{Math}}, \qquad
Y^{*}_{\text{Math}} = Y_{\text{Docs}} \cup Y_{\text{SW}} \cup Y_{\text{Math}}
```

```math
\Pi_{\text{Math}} = \bigl(\text{Math},\ \mathrm{Fmt}_{\text{SW}} \cup \mathrm{Fmt}'_{\text{Math}},\ Y_{\text{Math}},\ K'_{\text{Math}},\ \Phi_{\text{SW}},\ \Delta_{\text{Math}},\ \Theta^{0}_{\text{Math}}\bigr)
```

| 要素 | 値 |
|---|---|
| $\mathrm{Fmt}'_{\text{Math}}$ | qmd、数値計算の記録（JSON）、Z 仕様（.zed）、EBNF の文法（.ebnf）、MathML（.mml） |
| $Y_{\text{Math}}$ | 節「成果物の形式と型」の 8 個の型 |
| $K'_{\text{Math}}$ | 節「テスト」の 8 個のテスト |
| $\Phi_{\text{Math}}$ | $\Phi_{\text{SW}} = \Phi_6$ |
| $\Delta_{\text{Math}}$ | 節「工程と成果物」の表 |
| $\Theta^{0}_{\text{Math}}$ | 節「しきい値」の表 |

形式の証明を記載した .lean のファイルは、Software の型「ソースコード」を有する。Math のプロファイルで審査すると、tree.md の $d(\delta)$ の式で、.lean のファイルの分野は Math になる。SW は Math の祖先なので、Software のテスト sw-proof と規則 WF-17 が、.lean のファイルに適用される。Math は証明のテストを新しく作成しない。

## 成果物の形式と型

$\mathrm{type}(\delta)$ は、tree.md「成果物の型と、適用する規則」の方法で決定する。qmd の type には、決定 53 により、15289 の型 $g(y)$ も記載する。

| 型 $y \in Y_{\text{Math}}$ | 形式 | 決定の方法 | $g(y)$ |
|---|---|---|---|
| 定式化のドキュメント | qmd。数式は LaTeX で記載し、定理は Quarto の定理の div で記載する | YAML の type | 記述 |
| 記号表 | qmd。YAML の欄 symbols に、記号と意味の対を有する | YAML の type | 記述 |
| 定理と証明の対応の記録 | qmd。YAML の欄 theorems を有する（[checks.md](checks.md)「math-theorems」） | YAML の type | 記録 |
| 不確かさの評価 | qmd。YAML の欄 uncertainty を有する | YAML の type | 報告 |
| 数値計算の記録 | JSON | 次の三つを全て満たす。<br>・拡張子が .json<br>・最上位にキー computations を有する<br>・Neuralware の評価の記録の条件を満たさない | 記録 |
| Z 仕様 | ISO/IEC 13568 の Z。LaTeX のマークアップか、ISO/IEC 10646 の文字で直接記載する（13568 の 5.2.2） | 拡張子が .zed | 仕様 |
| 文法 | EBNF | 拡張子が .ebnf | 仕様 |
| 数式の MathML | MathML 3.0 の XML | 拡張子が .mml | 記述 |

$g(y)$ の値は、節「工程と成果物」の表の「15289 の型」の列と同じである。qmd 以外の形式の成果物は YAML の type を有しないので、type に $g(y)$ を記載しない（仮説）。

Neuralware の評価の記録も JSON で、次の 4 個の共通のキーを全て有する。

- recorded
- target
- tool
- tool_version

数値計算の記録は、この 4 個のキーの少なくとも一つを有しない。この条件で、二つの型は互いに素になる（仮説）。

## テスト

$K'_{\text{Math}}$ は次の 8 個のテストから成る。$\psi_q$ が真のとき違反である。これらのテストを使用する規則の判定者は、全て $P$ である。入力、指摘の種類 kind、式は [checks.md](checks.md) にある。

| テスト | 入力 | $\psi_q$ |
|---|---|---|
| math-symbols | 定式化のドキュメント、記号表 | 定義のない記号か、意味が二つ以上の記号がある |
| math-log | 定式化のドキュメント | 底を示さない対数がある |
| math-uncertainty | 不確かさの評価 | 不確かさの桁、推定値の丸め、合成標準不確かさの再計算のどれかが合わない |
| math-recompute | 数値計算の記録 | 記載した値と再計算した値の差が許容幅を超える |
| math-z | Z 仕様 | 13568 の 4 個の段のどれかが誤りを出力するか、文字が NFC にない |
| math-ebnf | 文法 | 次のどれかに該当する。<br>・14977 の構文に合わない<br>・除外の因子を置き換えられない<br>・表 4 の文字の列が、終端の文字列と特殊な列の外にある |
| math-mathml | 数式の MathML | 次のどれかに該当する。<br>・整形式の XML の条件を満たさない<br>・根の要素の名前空間が MathML の名前空間と違う<br>・RelaxNG のスキーマに合わない<br>・merror の要素を有する |
| math-theorems | 定理と証明の対応の記録、定式化のドキュメント | $\mathrm{accept}(t)$ が偽の定理がある |

## 正しさと美しさ

Math の規則は、正しさの規則と美しさの規則に分かれる。美しさの規則は判定者を LH にした規則である。規則の表では、判定者の列に LH と記載する。

```math
Q^{\text{Math}}_{\mathrm{aes}} = \{\, q : d(q) = \text{Math},\ \eta^{\circ}(q) = \mathrm{LH} \,\}, \qquad
Q_{\mathrm{corr}} = \{\, q : d(q) = \text{Math},\ \eta^{\circ}(q) \in \{P,\ L\} \,\}, \qquad
Q_{\mathrm{corr}} \cap Q^{\text{Math}}_{\mathrm{aes}} = \emptyset
```

正しさの判定は、$Q_{\mathrm{corr}}$ の規則の判定の値だけで決定される。$q \in Q_{\mathrm{corr}}$ の判定者は $\eta^{\circ}(q)$ で、成熟度で変わらない。判定の値 $z_q(\delta)$ は、$\eta^{\circ}(q) = P$ ではテストの行 $\mathit{out}_q(\delta)$ で、$\eta^{\circ}(q) = L$ ではエディターの判定で決定される（review.md「判定の値と所見」）。どちらの場合も、$z_q(\delta)$ は、美しさの規則 $q' \in Q^{\text{Math}}_{\mathrm{aes}}$ の評定を使用しない。

```math
\mathrm{corr}(\delta) \iff \forall q \in Q_{\mathrm{corr}} \cap Q(\delta) :\ z_q(\delta) \in \{\text{合格},\ \text{対象外}\}
```

美しさの規則の判定者は、決定 41 の形のままである（決定 58）。$\eta(q, \delta)$ は review.md「成熟度で変わる判定者」の式で決定される。途中の成果物では、エディターと人間の両方が評定でき、工程は人間を待たない。最終成果物では人間だけが判定し、人間が違反と判定すると差戻しになる。差戻しになるのは、規則の水準が無料以上のときである（review.md「提出とレビューへの影響」）。

形式の証明があり、正しさの規則に全て合格しても、美しさの評定は低くなり得る。正しさの規則に違反した成果物は、美しさの評定が高くても違反のままである。依頼の言葉の前半は、$Q^{\text{Math}}_{\mathrm{aes}}$ の評定で表す。後半は、$\mathrm{corr}(\delta)$ が美しさの評定によらないことで表す。

## 定理と形式の証明

決定 59 により、全ての定理は形式の証明と、人間が承認した文 $\mathrm{stmt}^{*}$ を必要とする。1 個の定理は複数のブランチで証明できる。ブランチの種類は 10 個で、[design-branches.md](design-branches.md)「ブランチの種類」の表にある。定理 $t$ は記録にある全てのブランチ $i$ で次の 3 条件が成り立つときに受理される。

- ブランチ $i$ のチェッカーの判定が合格である。
- 人間がブランチ $i$ の文を承認した。
- 今の文の SHA-256 が、承認した文の SHA-256 と一致する。

```math
\mathrm{accept}(t) \iff B(t) \ne \emptyset \ \land\ \bigwedge_{i \in B(t)} \Bigl[\nu_i\bigl(\lambda_i(t)\bigr) = \text{合格} \ \land\ \sigma_i(t) = \text{承認} \ \land\ H\bigl(\mathrm{stmt}_i(t)\bigr) = h^{*}_i(t)\Bigr]
```

$\nu_i(n) = \text{合格}$ は、次の三つが全て成り立つことを表す（[software/languages.md](../software/languages.md) の Lean の証明の節と、ブランチごとの languages-*.md）。

- 名前 $n$ が、ブランチのプロジェクトの comparator.json の theorem_names にある。
- ブランチの証明の SARIF に、$n$ の result がない。
- ブランチの SARIF に、プロジェクト全体の失敗を表す result がない。Lean ではこれは $e_{\mathrm{build}} = 0$ である。

承認の手順はブランチごとに次のとおりである。

1. ライターは、定理を定式化のドキュメントに記載し、ラベルを付ける。
2. ライターは、ブランチの言語で定理の文と証明を記載する。対応の記録にブランチの行を追加し、$\sigma_i(t) = \text{案}$ にする。
3. テストは、ブランチの系統の方法で $\mathrm{stmt}_i(t)$ を出力させ、SHA-256 の $H(\mathrm{stmt}_i(t))$ を計算する。
4. 人間は管理 GUI で、自然言語の定理と $\mathrm{stmt}_i(t)$ を比較する。両者が合うと判断したら、人間は承認する。承認すると、$\sigma_i(t) = \text{承認}$、$h^{*}_i(t) = H(\mathrm{stmt}_i(t))$ になる。
5. 後の審査で、テストは $H(\mathrm{stmt}_i(t))$ を $h^{*}_i(t)$ と比べる。ブランチの文が変わると二つの値は一致しなくなり、ライターと人間は手順 4 から繰り返す。

人間が承認するのは、Lean のカーネルが合格と判定した形式化の 3 割以上が、意図と一致しなかったからである（math-standards「LLM の証明と計算の誤り」）。

## しきい値

$\Theta^{0}_{\text{Math}}$ は次のとおりである。人間がこれらの値を承認した後に、テストはその値を使用する。

| しきい値 | 値 | 出典 |
|---|---|---|
| $n_{\mathrm{undef}}$、$n_{\mathrm{dup}}$、底のない対数の数 | 0 | Directives Part 2 の 27.5 と附属書の表 |
| 不確かさの有効数字の桁数 | 2 以下 | JCGM 100 の 7.2.6 |
| 単一の演算の $\kappa_{\mathrm{op}}$ | [checks.md](checks.md)「math-recompute」の表 | ISO/IEC 10967-1 の A.6、10967-2 の A.1、10967-3 の附属書 A |
| Z、EBNF、MathML の誤り、$\mathrm{accept}(t)$ が偽の定理 | 0 | 13568 の 5.2.1、14977 の 4、40314 の 2.3.1、決定 59 |

$\kappa_{\mathrm{op}}$ は条件が付く値である。この値を適用するのは、計算が 10967 の 1 個の演算で、型が ISO/IEC 60559 に適合するときである。決定 57 で、この値は $\Theta^{0}_{\text{Math}}$ の既定の値になる。

$\Theta^{\varnothing}_{\text{Math}}$ は、複数の演算を合成した計算の相対の許容幅 $\epsilon_{\mathrm{rel}}$ である。10967 は、演算ごとの最大誤差を規定し、合成した計算の誤差を規定しない。$\epsilon_{\mathrm{rel}}$ は、成果物が評価の前に YAML の欄 thresholds に記載する（決定 42、57）。

## 工程と成果物

$\Phi_{\text{Math}} = \Phi_{\text{SW}}$ で、$\mathrm{appr}(k)$ も Software と同じである。$\Delta_{\text{Math}}$ は次の 3 個の和である。

- 共通の 11 行 $\Delta_{\mathrm{com}}$
- Software の 2 行（SRC、SAN）
- Math の 8 行 $\Delta'_{\text{Math}}$

SRC と SAN の値は、[software/process.md](../software/process.md) の行と同じである。

```math
\Delta_{\text{Math}} = \Delta_{\mathrm{com}} \cup \{\text{SRC},\ \text{SAN}\} \cup \Delta'_{\text{Math}}, \qquad
\delta \in \Delta'_{\text{Math}},\ \mu^{*}(\delta, k) \text{ がある} \ \Rightarrow\ \mathrm{file}(\delta) \in \mathrm{appr}(k)
```

Math の成果物は ECSS-E-ST-40C の表 A-1 にない。そこで、$\mathrm{file}(\delta)$ を次の表で決定した（仮説）。15289 の型が記録の行は、Baseline と「なし」だけで記載する（software/process.md「成熟度」）。

| 記号 | 成果物 | 15289 の型 | $\mathrm{file}(\delta)$ | SRR | PDR | CDR | QR | AR | ORR |
|---|---|---|---|---|---|---|---|---|---|
| FRM | 定式化のドキュメント | 記述 | DDF | なし | Preliminary | Baseline | Updated | Final | なし |
| SYM | 記号表 | 記述 | DDF | なし | Preliminary | Baseline | Updated | Final | なし |
| ZSP | Z 仕様 | 仕様 | TS | なし | Baseline | なし | Updated | Final | なし |
| GRM | 文法 | 仕様 | TS | なし | Baseline | なし | Updated | Final | なし |
| MML | 数式の MathML | 記述 | DDF | なし | なし | Baseline | Updated | Final | なし |
| THM | 定理と証明の対応の記録 | 記録 | DJF | なし | Baseline | Baseline | Baseline | Baseline | なし |
| NUM | 数値計算の記録 | 記録 | DJF | なし | なし | Baseline | Baseline | Baseline | なし |
| UNC | 不確かさの評価 | 報告 | DJF | なし | なし | Baseline | Updated | Final | なし |

値は、ECSS-E-ST-40C の 5.3.4 が各レビューで承認するファイルから選択した。PDR は TS と DDF の予備の設計を、CDR は詳細設計を承認する。そこで、Z 仕様と文法は PDR で、定式化は CDR で Baseline にした。THM は PDR で定理の文を固定し、CDR から後で証明の結果を記録する。根拠の水準は、次のとおりである。

- ECSS-E-ST-40C の 5.3.4：本文
- 15289 の型（7.2、7.6、7.8、9.2）：無料
- ファイルの割当て：知識

Math の成果物は解析の報告書を含まないので、$\nu(\delta, k) = 0$ である。

## 確認する点

- ISO/IEC 14977 の表 4 の文字の列。テキストにすると表が崩れた
- Z の型チェッカー fuzz のバージョン
- 美しさの規則の出典の論文と講義録を、規格の表（standards.tsv）に置くか

## Change history

| 日付 | 変更 |
|---|---|
| 2026-11-28 | 最初のバージョン |
| 2026-11-28 | tree.md への変更を tree.md に追加し、「ほかのファイルへの変更」の節を除いた。規則の ID の接頭辞 WT を決定したので、確認する点から除いた |
| 2026-11-28 | 承認の手順の 5 の「繰り返す」と、変更の履歴の「接頭辞」の語を修正した。型の表の $g(y)$ を、工程と成果物の表の 15289 の型に合わせた。参照するドキュメントの表に、本文が参照するファイルを追加した |
| 2026-12-01 | 変更 H6 の実装に合わせて、$\mathrm{accept}(t)$ と承認の手順を、記録にある全てのブランチの条件にした。確認する点から、決定された次の 4 点を除いた。<br>・Z の型チェッカー：fuzz<br>・MathML 3 の RelaxNG のスキーマ：data/tools.json の roots の下の mathml3.rng<br>・形式の文の出力と正規化：design.md「math-theorems」<br>・Rocq と Isabelle の証明のアダプター：software/languages-rocq.md と languages-isabelle.md<br>また、テストの表の math-ebnf と math-mathml の $\psi_q$ に、全ての kind の条件を記載した。型の表の Z 仕様の形式を、fuzz が参照する LaTeX のマークアップを含めて記載し、実装した拡張子の「（仮説）」を除いた |
| 2026-12-02 | 節「定理と形式の証明」の文を修正し、ブランチの種類の数を 10 にした |
| 2026-12-03 | 見出しを 15289 の 7.2 にある項目名にし、GUM と VIM の行を除いた |
