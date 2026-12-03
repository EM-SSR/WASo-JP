# プロファイル Software の定式化

## 範囲

このファイルは、waiso-for-software が提供するプロファイル $\Pi_{\text{SW}}$ を規定する。「決定 N」は [decisions.md](../decisions.md) の決定である。調査と決定のどちらにもない主張は、文の後に「（仮説）」を付ける。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [formalization/README.md](../formalization/README.md)、[profiles/generalization.md](../profiles/generalization.md) | 記号の表 |
| [formalization/review.md](../formalization/review.md) | 審査の式 |
| [software-standards](../survey/software-standards.md)、[software-languages](../survey/software-languages.md) | 材料の調査 |
| [languages.md](languages.md)、[process.md](process.md) | 言語のアダプターの内容と、工程と成果物の表 |
| [criticality-record.md](criticality-record.md) | 重要度の分類の記録の欄と探し方、評価の日付 |

## プロファイルの組

```math
\Pi_{\text{SW}} = (\text{SW},\ \mathrm{Fmt}_{\text{SW}},\ Y_{\text{SW}},\ K'_{\text{SW}},\ \Phi_{\text{SW}},\ \Delta_{\text{SW}},\ \Theta^{0}_{\text{SW}})
```

waiso-for-neuralware は、このプロファイルの上に作成する（決定 38）。$\mathrm{anc}(\text{NW}) = \{\text{SW}\}$ なので、$K_{\text{NW}}$ は $K'_{\text{SW}}$ を含む。

## 記号

| 記号 | 意味 |
|---|---|
| $\ell \in \Lambda$ | 言語と、言語の集合。$\ell(\delta)$ は成果物 $\delta$ の言語、$\ell(x)$ はコンポーネント $x$ の言語である。規則の根拠の水準 $\ell(q)$ とは別の記号である |
| $\omega \in \Omega$ | 量の種類。$\Omega = \{\text{test},\ \text{coverage},\ \text{lint},\ \text{type},\ \text{complexity},\ \text{proof}\}$ |
| $F_\omega$ | 量の種類 $\omega$ の共通の形式 |
| $A_\ell$ | 言語 $\ell$ のアダプター。$(\mathrm{run}_\ell,\ \mathrm{conv}_\ell,\ \mathrm{map}_\ell)$ の組 |
| $X$、$\mathrm{files}(x)$ | コンポーネントの集合と、コンポーネント $x$ のソースファイルの集合 |
| $c_0(x)$、$c(x)$ | 解析で決定した重要度の分類と、干渉するコンポーネントの分類を引き継いだ後の分類（「分類の式」の節）。値は A〜D |
| $I$ | 干渉の関係。$(x, y) \in I$ は、$x$ が $y$ の故障を起こせることを表す。成果物が分離を示した組は、$I$ に入らない |

## 略語

| 略語 | 元の用語 |
|---|---|
| SRR、PDR、CDR、QR、AR、ORR | ECSS の 6 回のレビュー。システム要求レビュー（System Requirements Review）、基本設計レビュー（Preliminary Design Review）、詳細設計レビュー（Critical Design Review）、適格性確認レビュー（Qualification Review）、受入れレビュー（Acceptance Review）、運用準備レビュー（Operational Readiness Review） |
| SWRR、DDR | PDR と CDR の一部を先に行うレビュー（Software Requirements Review、Detailed Design Review） |
| RB、TS、DDF、DJF、MGT、MF、OP | ECSS の成果物のファイル。要求のベースライン（Requirements Baseline）、技術仕様（Technical Specification）、設計定義（Design Definition File）、設計正当化（Design Justification File）、管理（Management File）、保守（Maintenance File）、運用（Operational） |
| ECSS | 欧州宇宙標準化協力機構（European Cooperation for Space Standardization） |
| FDA | 米国食品医薬品局（Food and Drug Administration） |
| OBP | ISO の規格の一部を無料で試し読みできる Web サイト（Online Browsing Platform） |
| PAF | ECSS-Q-ST-80C の品質保証のファイル（Product Assurance File） |
| SIL | 安全度水準（Safety Integrity Level）。IEC 61508 が安全機能に求める水準で、1〜4 の 4 段である |
| NIST | 米国国立標準技術研究所（National Institute of Standards and Technology） |
| CWE | ソフトウェアの弱点の一覧（Common Weakness Enumeration） |
| MC/DC | 改良条件判定網羅（Modified Condition/Decision Coverage） |
| JUnit XML、LCOV、SARIF | 試験の結果、網羅率、診断の共通の形式。内容は [languages.md](languages.md) の略語の表にある |

## 規格

$\mathcal{S}'_{\text{SW}}$ は、次の規格からなる（決定 34）。版と価格は [software-standards](../survey/software-standards.md)「規格の一覧」にある。

| 群 | 全文が無料の規格 | 有料の ISO の規格 |
|---|---|---|
| 工程と設計 | ECSS-E-ST-40C Rev.1、ECSS-Q-ST-80C Rev.2 | ISO/IEC/IEEE 12207:2026、42010 |
| 試験 | ISO/IEC/IEEE 29119-1 | 29119-2〜5 |
| 品質とレビュー | ISO/IEC 5055 | ISO/IEC 25010、25023、20246 |
| ドキュメントと計画 | なし | ISO/IEC/IEEE 26514、26515、16326 |
| 語彙 | ISO/IEC/IEEE 24765 | なし |

全ての規格で $\pi(s) = \text{可}$ である（ISO は決定 1、ECSS は決定 37）。$B_{\text{SW}} = \emptyset$ である。有料の ISO の規格では、OBP の試し読み（決定 36）で参照した箇条から作成した規則が、水準「無料」になる。

## 成果物の形式と型

$\mathrm{type}(\delta)$ は、[formalization/tree.md](../formalization/tree.md)「成果物の型と、適用する規則」の方法で決定する。拡張子で決定されない型は、qmd の YAML ヘッダーにある type の値で決定する。

| 型 $y \in Y_{\text{SW}}$ | 形式 | 決定の方法 |
|---|---|---|
| ソースコード | 言語ごとの拡張子（[languages.md](languages.md)「アダプターの内容」） | 拡張子。拡張子が言語 $\ell(\delta)$ も決定する |
| 試験の結果 | JUnit XML | 拡張子が xml で、根の要素が testsuites か testsuite |
| 網羅率の記録 | LCOV | 拡張子が info か lcov |
| 診断の記録 | SARIF 2.1.0 | 拡張子が sarif |
| トレース行列 | qmd。YAML の欄 trace に、要求、設計の要素、コードの部分、試験、リンク、理由を有する（仮説） | YAML の type |
| 重要度の分類の記録 | qmd。YAML の欄 components に、「重要度の分類」の節の記録を有する | YAML の type |
| 設計ドキュメント、試験計画、試験報告、検証報告、ユーザーマニュアル、開発計画 | qmd。ECSS-E-ST-40C の附属書 B〜T のドキュメントの内容を有する | YAML の type |

## 言語のアダプター

検査は、言語 $\ell$ を引数にした、3 個の関数の合成である。ツールの呼出し $\mathrm{run}_\ell$ は、ツールの出力を作成する。変換 $\mathrm{conv}_\ell$ は、その出力を共通の形式 $F_\omega$ に変える。判定 $\mathrm{judge}_\omega$ は、所見の行を返す（[software-languages](../survey/software-languages.md)「言語を引数にした検査の形」）。

```math
A_\ell = (\mathrm{run}_\ell,\ \mathrm{conv}_\ell,\ \mathrm{map}_\ell), \qquad
\mathrm{run}_\ell(\omega) : \mathit{Src}_\ell \to f_{\ell,\omega} \cup \{\bot\}, \qquad
\mathrm{conv}_\ell(\omega) : f_{\ell,\omega} \to F_\omega, \qquad
\mathrm{map}_\ell : U_\ell \to 2^{\mathit{Src}_\ell}
```

```math
K'_{\text{SW}}(\ell, \omega) = \mathrm{judge}_\omega \circ \mathrm{conv}_\ell(\omega) \circ \mathrm{run}_\ell(\omega), \qquad
\mathrm{judge}_\omega : (F_\omega,\ \theta) \mapsto (\mathit{kind},\ \mathit{location},\ \mathit{value},\ \mathit{message})^{*}
```

$f_{\ell,\omega}$ はツールの出力の形式である。$\mathrm{run}_\ell(\omega) = \bot$ は、量 $\omega$ を測定するツールが言語 $\ell$ にないことを表す。ツールが共通の形式を直接出力するときは、$\mathrm{conv}_\ell(\omega)$ は恒等写像である。$U_\ell$ は、言語 $\ell$ のビルドの単位の集合である（Python のパッケージ、Rust のクレートなど）。$\mathrm{judge}_\omega$ は $\ell$ を引数に有しない。$\theta$ は、コンポーネントごとのしきい値の対応 $x \mapsto \theta_q(c(x))$ である。共通の形式は、次のとおりである。

```math
F_{\text{test}} = \text{JUnit XML}, \qquad F_{\text{coverage}} = \text{LCOV}, \qquad
F_{\text{lint}} = F_{\text{type}} = F_{\text{complexity}} = F_{\text{proof}} = \text{SARIF 2.1.0}
```

網羅率については、言語 $\ell$ ごとに、アダプターとは別に、測定できる網羅の種類の集合 $\mathrm{cap}_\ell \subseteq \{\text{stmt},\ \text{dec},\ \text{mcdc}\}$ を置く。[languages.md](languages.md) には、次のものがある。

- 5 個の言語のアダプターの内容
- ツールがないときの判定の値
- Lean の証明の検査
- 言語を追加するときに記載するもの

## 検査

$K'_{\text{SW}}$ は、次の検査からなる。$\psi_q$ が真のとき違反である。全ての検査は $\eta = P$ である。ただし、sw-cov-just は $\eta = L$ である（仮説）。$\mathrm{files}(x)$ は「重要度の分類」の節で決定される。

| 検査 | 入力 | $\psi_q$ | 指摘の行 |
|---|---|---|---|
| sw-test | JUnit XML | $\exists t :\ t$ が failure か error の要素を有する | 試験ごとに 1 行。location は classname と name |
| sw-cov-stmt、sw-cov-dec、sw-cov-mcdc | LCOV | $\exists x :\ \mathrm{cov}_m(x) < \theta_m(c(x))$ | コンポーネントごとに 1 行。value は $\mathrm{cov}_m(x)$ |
| sw-cov-just | 網羅しなかった箇所の分析の記録 | 分析が、箇所の振る舞いを期待どおりと示していない | 箇所ごとに 1 行 |
| sw-lint、sw-type | SARIF | $\exists x :\ n_\omega(x) > \theta_\omega$ | result ごとに 1 行 |
| sw-complexity | SARIF | $\exists g :\ v(G_g) > \theta_{\mathrm{cx}}$ | 関数ごとに 1 行。value は $v(G_g)$ |
| sw-5055 | SARIF | $\exists x, \chi :\ n_\chi(x) > \theta_\chi$ | result ごとに 1 行 |
| sw-proof | SARIF | 未完の証明、許可にない公理、失敗した証明のハーネスがある | 定理かハーネスごとに 1 行 |
| sw-trace | トレース行列 | $n_{\mathrm{gap}} > 0$ | 欠けた要素ごとに 1 行 |
| sw-component-map | 重要度の分類の記録 | $\exists s \in \mathit{Src}(\delta) :\ \#\{x : s \in \mathrm{files}(x)\} \ne 1$ | ソースファイルごとに 1 行 |
| sw-crit | 重要度の分類の記録 | 「重要度の分類」の節の $\psi_{\mathrm{crit}}$ | コンポーネントごとに 1 行 |

### 網羅率

$m \in \{\text{stmt},\ \text{dec},\ \text{mcdc}\}$ ごとに、LCOV の集計の記録を、$\mathrm{files}(x)$ について追加する。行（DA）を命令として計数する（仮説）。$J_m(x)$ は、試験で網羅できず、次のどれかで振る舞いを確認した箇所の集合である（ECSS-E-ST-40C の 5.8.3.5d）。

- 分析
- 検査
- 設計のレビュー


```math
\mathrm{cov}_m(x) = \frac{\sum_{s \in \mathrm{files}(x)} h_m(s) + \lvert J_m(x) \rvert}{\sum_{s \in \mathrm{files}(x)} t_m(s)}, \qquad
(h, t) = \begin{cases} (\mathrm{LH},\ \mathrm{LF}) & m = \text{stmt} \\ (\mathrm{BRH},\ \mathrm{BRF}) & m = \text{dec} \\ (\mathrm{MCH},\ \mathrm{MCF}) & m = \text{mcdc} \end{cases}
```

LCOV の集計の記録は、次の値を有する。

- LF と LH：行の数と、実行した行の数
- BRF と BRH：分岐の数と、通った分岐の数
- MCF と MCH：MC/DC の条件の数と、独立の影響を示した条件の数

$m \notin \mathrm{cap}_{\ell}$ のとき、$z_q = \text{情報不足}$ である。分母が 0 のとき、網羅する箇所がないので、$z_q = \text{合格}$ である。網羅率は、試験の実行の結果を分析して測定する（5.8.3.5c）。$\lvert J_m(x) \rvert$ は、重要度の分類の記録の justified に記載する（[criticality-record.md](criticality-record.md)）。

### 診断と ISO/IEC 5055 の弱点

$R_\omega(x)$ は、量 $\omega$ の SARIF の result のうち、location が $\mathrm{files}(x)$ にあり、level が error か warning のものの集合である。$n_\omega(x) = \lvert R_\omega(x) \rvert$ である。ISO/IEC 5055 は、弱点を次の 4 特性ごとに計数する（software-standards「プログラムで判定できる量」）。

- 信頼性
- セキュリティー
- 性能効率
- 保守性

$W_\chi$ は、特性 $\chi$ の弱点の CWE の番号の集合で、5055 の本文から取る。

```math
n_\chi(x) = \#\{\, r \in R_{\text{lint}}(x) \cup R_{\text{type}}(x) :\ \mathrm{cwe}(r) \in W_\chi \,\}
```

$\mathrm{cwe}(r)$ は、result の taxa が指す CWE の番号である（仮説）。

### 循環的複雑度

$v(G_g) = e - n + 2$ は、関数 $g$ の制御フローグラフの辺の数 $e$ と節点の数 $n$ から求める。$\theta_{\mathrm{cx}} = 10$ である（NIST SP 500-235 の 2.5）。NIST は、条件を満たすプロジェクトに 15 を認める。成果物が、条件を満たす理由を記録の欄 complexity_reason に記載したとき（[criticality-record.md](criticality-record.md)）、$\theta_{\mathrm{cx}} = 15$ にする（仮説）。

### トレースの欠け

トレース行列の欄は、次の集合を有する。

- $\mathit{Req}$：要求
- $\mathit{Des}$：設計の要素
- $\mathit{Code}$：コードの部分
- $\mathit{Tst}$：試験
- $L_{\mathrm{tr}}$：リンク
- $\mathit{Just}$：理由を付けたコードの部分

コードの部分は、ソースファイルとする（仮説）。

```math
\mathrm{gap}(P \to Q) = \{\, p \in P : \nexists\, q \in Q,\ (p, q) \in L_{\mathrm{tr}} \cup L_{\mathrm{tr}}^{-1} \,\}, \qquad
n_{\mathrm{gap}} = \lvert \mathrm{gap}(\mathit{Req} \to \mathit{Des}) \rvert + \lvert \mathrm{gap}(\mathit{Des} \to \mathit{Code}) \rvert + \lvert \mathrm{gap}(\mathit{Code} \to \mathit{Des}) \setminus \mathit{Just} \rvert + \lvert \mathrm{gap}(\mathit{Req} \to \mathit{Tst}) \rvert
```

ECSS-E-ST-40C は、PDR で要求と基本設計の行列を、CDR でコードと単体試験の行列を求める（5.8.3.2〜5.8.3.6）。設計の単位にトレースできないコードには、理由を付ける（5.8.3.5a）。

### しきい値

$\Theta^{0}_{\text{SW}}$ は、しきい値の既定の値である。出典の列が「仮説」の行は、出典に値がなく、このファイルで置いた値である。

| しきい値 | 値 | 出典 |
|---|---|---|
| $\theta_{\text{stmt}}(c)$、$\theta_{\text{dec}}(c)$、$c \in \{A, B\}$ | 1 | ECSS-E-ST-40C の 5.8.3.5b |
| $\theta_{\text{mcdc}}(A)$ | 1 | 同上 |
| $\theta_{\mathrm{cx}}$ | 10 | NIST SP 500-235 の 2.5 |
| sw-test の失敗の数、$n_{\mathrm{gap}}$ | 0 | 仮説 |

次のしきい値は、出典に値がない。

- $\theta_{\text{mcdc}}(B)$ と、分類 C と D の網羅率。ECSS は顧客との合意で決定するとする（5.8.3.5b）
- $\theta_{\text{lint}}$、$\theta_{\text{type}}$、$\theta_\chi$

これらのしきい値は、成果物が、評価の前に、重要度の分類の記録の thresholds に記載する（決定 42）。評価の日付と、記録の値を使用する条件は、[criticality-record.md](criticality-record.md)「評価の日付と、記録のしきい値」にある。値がないとき、規則の判定の値は情報不足である。判定の値の式は、[profiles/generalization.md](../profiles/generalization.md)「出典にしきい値がない量」の $z_q(\delta)$ である。

## 重要度の分類

分類は、機能を有する最小のコンポーネントごとに付ける（決定 45）。次の 3 本の規格も、分類をコンポーネントに付ける（software-languages「重要度の分類の単位」）。

- ECSS-Q-ST-80C
- IEC 61508-3
- DO-178C

### コンポーネント

コンポーネント $x \in X$ は、言語 $\ell(x)$ と、ビルドの単位の集合 $u(x) \subseteq U_{\ell(x)}$ を有する。ソースファイルの集合は、アダプターの $\mathrm{map}_\ell$ で決定される。

```math
\mathrm{files}(x) = \bigcup_{u \in u(x)} \mathrm{map}_{\ell(x)}(u)
```

成果物の全てのソースファイルは、ちょうど 1 個のコンポーネントに属する（検査 sw-component-map）。

### 分類の式

$c_0(x)$ は、供給者が安全性と信頼性の解析で決定する（ECSS-Q-ST-80C の 6.2.2.2）。製品の分類は、機能の重大度 I〜IV と、補償の手段の有無から決定される（附属書 D.1）。分類の順序を $A \succ B \succ C \succ D$ とする。$I^{*}$ は、$I$ の反射推移閉包である。

```math
c(x) = \max_{\succ}\, \{\, c_0(y) : (x, y) \in I^{*} \,\}
```

この式は、6.2.2.10 の規則である。低い分類のコンポーネントが、故障の伝搬か共有の資源を通じて、高い分類のコンポーネントの故障を起こせるとき、関わる全てのコンポーネントを、その中で最も高い分類にする。分離を示した組は、$I$ に入らない。6.2.2.10 の注記は、分離の手段として次の三つを挙げる。

- 別のハードウェア
- プロセスの隔離
- 共有メモリーの禁止

### しきい値と、適用する要求

規則 $q$ のしきい値は、コンポーネントの分類で決定される。

```math
\theta_q(x) = \theta_q\bigl(c(x)\bigr), \qquad
\theta_{\text{stmt}}(c) = \theta_{\text{dec}}(c) = 1 \ (c \in \{A, B\}), \qquad \theta_{\text{mcdc}}(A) = 1
```

ECSS-E-ST-40C の表 R-1（附属書 R）は、要求と分類の組ごとに、Y、N、Ytba のどれかを示す。Ytba は、正当化して顧客と合意すれば、ドキュメントの情報の一部を欠いてよいことを表す。$\mathrm{req}(q)$ は、規則 $q$ の元になった ECSS の要求である。$\mathrm{app}(r, c) \in \{\text{Y},\ \text{N},\ \text{Ytba}\}$ は、表 R-1 が要求 $r$ と分類 $c$ に示す値である。コンポーネント $x$ に適用する規則は、次の集合である（仮説）。

```math
Q(\delta, x) = \{\, q \in Q(\delta) :\ \mathrm{app}\bigl(\mathrm{req}(q),\ c(x)\bigr) \ne \text{N} \,\}
```

### 案と承認の記録

ライターが分類の案を記載し、人間が承認する（決定 45）。重要度の分類の記録は qmd で、YAML のヘッダーにコンポーネントの列を有する。記録の形式は、[criticality-record.md](criticality-record.md) にある。

検査 sw-crit の述語は、記録の $c$ の値と、式で再計算した値を比べる。

```math
\psi_{\mathrm{crit}} = \exists x \in X :\ c_{\mathrm{rec}}(x) \ne \max_{\succ}\, \{\, c_0(y) : (x, y) \in I^{*} \,\}
```

$\sigma \in \{\text{案},\ \text{承認}\}$ は、記録の承認の状態である。$\sigma \ne \text{承認}$ のコンポーネントでは、しきい値が分類で変わる規則の $z_q$ は情報不足である。製品の分類は SRR と PDR で、コンポーネントの分類は PDR で決め、各マイルストーンで確認する（ECSS-Q-ST-80C の 6.2.2.1、6.2.2.2、6.2.2.6）。

## 工程と成果物

$\Phi_{\text{SW}}$ は、ECSS-E-ST-40C の 5.3.4 のレビューの列である。ORR は、5.9 の運用の工程が規定する。

```math
\Phi_{\text{SW}} = (\text{SRR},\ \text{PDR},\ \text{CDR},\ \text{QR},\ \text{AR},\ \text{ORR})
```

PDR の前に SWRR を、CDR の前に DDR を置ける。SWRR と DDR は、PDR と CDR の一部を先に行うレビューである（5.3.4.2b、5.3.4.3b）。各レビューで承認するファイルは、次の $\mathrm{appr}(k)$ である。

| レビュー $k$ | $\mathrm{appr}(k)$ | 出典 |
|---|---|---|
| SRR | RB | 5.3.4.1 |
| PDR | TS、DDF、DJF、MGT | 5.3.4.2 |
| CDR | DDF、DJF | 5.3.4.3 |
| QR | RB、TS、DDF、DJF、MGT、MF | 5.3.4.4 |
| AR | RB、TS、DDF、DJF、MGT、MF | 5.3.4.5 |
| ORR | OP | 5.9 |

全てのレビューは、ECSS-Q-ST-80C の品質保証のファイル（PAF）も承認する（仮説）。つまり、PAF は全ての $\mathrm{appr}(k)$ に入る。理由は、ECSS-Q-ST-80C が、分類の記録を SRR と PDR で出力し、各マイルストーンで分類を確認すると規定することである（6.2.2.1、6.2.2.6）。

成果物 $\delta$ のファイルを $\mathrm{file}(\delta)$ とする。ECSS の表 A-1 が、各ドキュメントのファイルを決定する。

$\Delta_{\text{SW}}$ の表は、[process.md](process.md) に置く。表の行は、次の 2 種である。

- 共通の行：CAD の表にもある行
- Software の行：Software の表だけにある行

$\Delta_{\text{com}}$ は共通の行の成果物の集合である。Software の行は、成果物のファイルを承認するレビューにだけ、成熟度の値を有する。

```math
\delta \in \Delta_{\text{SW}} \setminus \Delta_{\text{com}},\ \mu^{*}(\delta, k) \text{ がある} \ \Rightarrow\ \mathrm{file}(\delta) \in \mathrm{appr}(k)
```

値を選択した理由は、process.md「レビューと成熟度を選択した理由」にある。$\nu(\delta, k)$ は、解析の報告書がレビュー $k$ までに完了する FDA 2023 の手順の番号である。Software の成果物は解析の報告書を含まないので、$\nu(\delta, k) = 0$ である。レビューを通る条件は、[formalization/review.md](../formalization/review.md)「レビューを通る条件」の $\mathrm{pass}_{\text{SW}}(k)$ である。

## 確認する点

- DO-178C の 2.3 と 2.4、IEC 61508-3 の 7.4.2.8 と 7.4.2.9 の原文
- 干渉の関係 $I$ を、ソースコードの依存の解析から作成できる範囲
- DO-178C の水準 A〜E と IEC 61508 の SIL を、ECSS の A〜D に対応させるか（ユーザーが決定する。）

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-24 | 最初の版 |
| 2026-11-25 | 重要度の分類の記録の欄の表を criticality-record.md に移した。記録の欄を参照する文を、次の節に追加した。<br>・網羅率<br>・循環的複雑度<br>・しきい値 |
