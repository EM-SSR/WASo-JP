# ドキュメント、マネジメント、数学のプロファイルを追加するときの一般化

## 範囲

このドキュメントは、WAISO-Auth（以下 Auth）の要件の一般化に、3 個のプロファイルを追加する。分野は、次の 3 個である。

- ドキュメント（Docs）
- マネジメント（Management、略して MG）
- 数学（Math）

3 個の分野のプロファイルも、ほかの 5 個の分野（PCB から NW まで）と同じ組 $\Pi_d$ で記述する。このドキュメントは、次の事項を記述する。

- 一般化した問題（$\Pi_d$ の候補）
- 型の分離
- プロファイルの間の依存
- 工程の列
- 判定者の分類の方法
- 変数、目的、制約（ISO 以外の発行元の資料の許諾 $\pi(s)$ を含む）
- 調査で確認する点

既にある式は参照し、再記述しない。出典は「調査の名前「節の名前」」の形で示す。ユーザーが決定した点には、決定の番号を付ける。ユーザーに決定を依頼する点には、[questions-docs-management-math.md](questions-docs-management-math.md) の質問の番号を付ける。調査と決定のどちらにもない主張は、文の後に「（仮説）」を付ける。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [../requirements.md](../requirements.md) | 要件 |
| [../generalization.md](../generalization.md) | 記号と、既にある式。判定者 $\eta(q)$、所見の分類 $\chi$、提出の条件 $\mathrm{submit}$、目的と制約 |
| [../formalization/tree.md](../formalization/tree.md) | $\Pi_d$ の組、依存の木 $E$、$E_\Pi$、$\mathrm{anc}$、$Q(\delta)$、読み込みの順序 |
| [../formalization/review.md](../formalization/review.md) | $Q_{\mathrm{aes}}$、最終成果物 $\mathrm{fin}$、$\mathrm{hum}$、レビューを通る条件 $\mathrm{pass}_d$ |
| [generalization.md](generalization.md) | Design、SW、NW の一般化。$\Theta^{\varnothing}_d$、工程の列 $\Phi_d$ と $\kappa_d$、デザインの提供の繰り返し |
| [../decisions.md](../decisions.md) | ユーザーの決定。「決定 N」と記載する |
| [judgment-docs-management-math.md](judgment-docs-management-math.md) | 計画、証明、英語の用語の判定の式 |
| [questions-docs-management-math.md](questions-docs-management-math.md) | 質問 31〜42 |
| [../survey/docs-standards.md](../survey/docs-standards.md) | 材料の調査。Docs の規格、テスト、Language Confusion |
| [../survey/management-standards.md](../survey/management-standards.md) | 材料の調査。MG の規格、計画の式、検証器 |
| [../survey/math-standards.md](../survey/math-standards.md) | 材料の調査。Math の規格、テスト、正しさと美しさ |
| [../../society/formalization.md](../../society/formalization.md) | 管理システムのタスクと、エージェントの親子 |
| [../documentation/formalization.md](../documentation/formalization.md)、[../management/rules.md](../management/rules.md)、[../math/formalization.md](../math/formalization.md) | 3 個の分野で決定した値 |

## 記号と略語

| 記号 | 意味 |
|---|---|
| $\mathcal{D}_8$ | 分野の集合 $\{\text{PCB},\ \text{CAD},\ \text{Design},\ \text{SW},\ \text{NW},\ \text{Docs},\ \text{MG},\ \text{Math}\}$ |
| $Y^{15289}$ | ISO/IEC/IEEE 15289 の一般の型と記録の集合 $\{\text{記述},\ \text{計画},\ \text{方針},\ \text{手順},\ \text{報告},\ \text{要求},\ \text{仕様},\ \text{記録}\}$ |
| $g(y)$ | 分野の型 $y$ が該当する $Y^{15289}$ の型。該当する型がないときは $\bot$ |
| $\Phi_6$、$\Phi_{13}$ | ECSS の 6 回のレビューから成る列と、ECSS-M-ST-10C 4.4 が挙げる 13 回のレビューから成る列 |
| $W_{\mathrm{LC}}(\delta)$ | $\psi_{\mathrm{LC}}$ が計数する英単語の集合。docs-standards の $E(\delta)$ である。依存の辺 $E$ と区別するため、$W_{\mathrm{LC}}$ と記載する。成果物 $\delta$ の英単語のうち、次の条件を全て満たす語である。<br>・英語の辞書にある<br>・先頭の文字が小文字である<br>・用語集 $G$ にない（docs-standards「英語の用語と Language Confusion」） |
| $\mathcal{P}$ | 計画。management-standards「一般化した問題と結論」の組 $(A,\ E,\ h,\ d,\ \rho,\ b)$ |

計画の $E$ は作業の間の依存の辺で、tree.md の $E$ はパッケージの依存の辺である。このドキュメントでは、二つを区別するため、計画の辺の集合を $E_{\mathcal{P}}$ と記載する。tree.md の $\mathcal{P}$ は部分の集合で、このドキュメントの $\mathcal{P}$ は計画である。このドキュメントでは、部分の集合をプロファイルの部分の集合 $\mathcal{P}_\Pi$ だけで記述する。

| 略語 | 元の用語 |
|---|---|
| MG、SW、NW | Management、Software、Neuralware の分野 |
| SRR、PDR、CDR、QR、AR、ORR | ECSS の 6 回のレビュー（システム要求、基本設計、詳細設計、認定、受入れ、運用準備） |
| MDR、PRR、FRR、LRR、CRR、ELR、MCR | ECSS-M-ST-10C のほかの 7 回のレビュー（ミッション定義、予備要求、飛行準備、打ち上げ準備、運用開始の結果、運用終了、ミッション終了）。名前は仮説である |
| SEMP、PMP、SAMP、WBS | システムズエンジニアリング管理計画、プロジェクトマネジメント計画、戦略的アセットマネジメント計画、作業分解構成 |
| CPM、EVM、JCL | クリティカルパス法、アーンドバリューマネジメント、コストと日程の同時信頼水準 |
| GUM | 測定の不確かさの表現のガイド（JCGM 100） |

ほかの略語は、3 本の調査の略語の表にある。

## 一般化した問題

分野 $d \in \mathcal{D}_8$ のプロファイルは、tree.md「プロファイルが出すデータ」の組 $\Pi_d$ である。3 個の分野は、組 $\Pi_d$ に次の値を与える。表の値は、各調査が仮説として挙げた候補である。決定の後の扱いは、次のとおりである。

- $Y_{\text{Docs}}$ は、決定 53 で $Y^{15289}$ に決定した（「型の分離」）。
- $\Phi_{\text{MG}}$ は、決定 55 で $\Phi_{13}$ に決定した（「工程の列」）。
- Docs の $\psi_{\mathrm{LC}}$ と $\lvert W_{\mathrm{LC}}(\delta) \rvert = 0$ は、決定 60 で使用しなくなった（judgment-docs-management-math.md「英語の用語と Language Confusion」）。
- 各分野で決定した値は、documentation/formalization.md、management/rules.md、math/formalization.md にある。

| 要素 | Docs | MG | Math |
|---|---|---|---|
| $\mathrm{Fmt}_d$ | qmd、markdown、TBX の用語集 | 計画書と報告は qmd。日程は management/formalization.md の 3 形式 | 数式を含む qmd、MathML、.lean、.v、.thy、数値の記録（JSON） |
| $Y_d$ | $Y^{15289}$（15289 が規定する 7 個の一般の型と、記録の型） | SEMP、PMP、WBS、作業パッケージの記述、日程（基準と現行）、日程の進捗の報告、コストの見積りの報告、リスク管理の計画、リスク評価の報告、SAMP | 定式化のドキュメント、記号表、形式の証明、数値計算の記録、不確かさの評価 |
| $K'_d$ | $\mathrm{miss}$、$\psi_{\mathrm{num}}$、文の長さと読点、リンク、用語の一貫性 $\mathrm{cons}$、$\psi_{\mathrm{LC}}$ | 論理の欠落、総余裕、クリティカルパス、資源の過負荷、EVM の指数、JCL、リスクの指標、WBS の覆う範囲と垂直のトレーサビリティー | $n_{\mathrm{undef}}$、$n_{\mathrm{dup}}$、ISO 80000-2 の記号、単位の表示、不確かさの桁、数値の再計算、証明の公理、定理の文の照合 |
| $\Phi_d$ | $\Phi_6$ | $\Phi_{13}$ | $\Phi_6$ |
| $\Delta_d$ | 15289 の箇条 10 が規定する 70 個の情報項目 | ECSS-M-ST-10C の表 F-1 が挙げる管理のドキュメント | $Y_{\text{Math}}$ の型の成果物 |
| $\Theta^{0}_d$ | 細分の段 $\le 5$、文 $\le 100$ 字、読点 $\le 3$、切れたリンク 0、$\lvert\mathrm{miss}\rvert = 0$、$\lvert W_{\mathrm{LC}}(\delta) \rvert = 0$ | $n_{\mathrm{pred}} = n_{\mathrm{succ}} = 0$、$\mathrm{JCL} \ge 0.70$、$\mathrm{TCPI} - \mathrm{CPI} \le 0.05$、SPI が 1.10 を超える作業から 0.90 を下回る作業へ資源を移す、リスクの指標 E4、E5、D5 | $n_{\mathrm{undef}} = n_{\mathrm{dup}} = 0$、不確かさの有効数字 2 桁以下、未完の証明 0 |

出典は、次の 3 本の調査の「プロファイルの要素への対応」の節である。

- docs-standards
- management-standards
- math-standards

表のテストの式は、次の節にある。

- $\mathrm{miss}$、$\psi_{\mathrm{num}}$、$\mathrm{cons}$、$\psi_{\mathrm{LC}}$：docs-standards
- CPM と EVM：management-standards「プログラムで判定できる計画の量」
- $n_{\mathrm{undef}}$ と $n_{\mathrm{dup}}$：math-standards「数式の書き方の規則」

3 個の分野の審査の流れは、ほかの分野と同じである。違いは、次の四つに集まる。

- Docs の型は、ほかの分野のドキュメントの型と重なる（「型の分離」）。
- MG の工程の列は、ほかの分野の列より長い（「工程の列」）。
- MG の成果物は、計画である（judgment-docs-management-math.md「計画の式と、LLM（大規模言語モデル）が立てた計画の修正」）。
- Math の成果物には、美しさの評定が付く（judgment-docs-management-math.md「正しさと美しさ」）。

## 型の分離

tree.md「プロファイルの祖先と型の制約」は、分野の型が互いに素であることを求める。$Y_0 = \{\text{ドキュメント},\ \text{要求仕様}\}$ は、全ての分野の型である。Docs の型は、次の 2 か所で、ほかの型と意味が重なる（docs-standards「プロファイルの要素への対応」）。

- $Y^{15289}$ の要求と仕様は、$Y_0$ の要求仕様に対応する。
- $Y_{\text{SW}}$ の試験計画や試験報告は、15289 の型の個別の項目である。

型の名前の集合は互いに素で、重なりは意味の上にある。この重なりを、関数 $g$ で記述する（仮説）。

```math
g(\text{試験計画}) = g(\text{開発計画}) = \text{計画}, \qquad
g(\text{試験報告}) = g(\text{検証報告}) = \text{報告}, \qquad
O = \{\, y \in \textstyle\bigcup_{d \ne \text{Docs}} Y_d \cup Y_0 : g(y) \ne \bot \,\}
```

$O$ は、Docs の規則も適用する型の集合である。依頼は、メモ書きの水準のドキュメントを成果物にさせないことを求める（[requirements.md](../requirements.md)「作るもの」）。$O$ の型の成果物に Docs の規則を適用する形は、次の三つである（質問 35）。決定 53 で、C を選択した。

**A：Docs の共通の規則を分野 0 に置く。** Docs の規則を、全てのドキュメントに適用する規則 $Q^{\mathrm{all}}_{\text{Docs}}$ と、Docs の成果物だけに適用する規則 $Q^{\mathrm{own}}_{\text{Docs}}$ に分割する。$Q^{\mathrm{all}}_{\text{Docs}}$ のテストは、auth の $K_0$ に置く。

```math
q \in Q^{\mathrm{all}}_{\text{Docs}} \Rightarrow d(q) = 0,\ y(q) = \{\text{ドキュメント}\}, \qquad
K_0 \leftarrow K_0 \cup K'^{\,\mathrm{all}}_{\text{Docs}}, \qquad
Y_{\text{Docs}} = Y^{15289} \setminus \{\text{要求},\ \text{仕様}\}
```

**B：$Y_0$ を Docs に移す。** 次のものを、Docs に移す。

- $Y_0$
- $K_0$ の表題欄のテスト
- $K_0$ のドキュメントの種類のテスト
- $K_0$ の要求の文のテスト

$R$ は、パッケージの親が auth である分野の集合である。

```math
Y'_{\text{Docs}} = Y^{15289} \cup Y_0, \qquad Y'_0 = \emptyset, \qquad
E_\Pi \leftarrow E_\Pi \cup \{\, (d,\ \text{Docs}) : d \in R \,\}
```

**C：$E_\Pi$ の辺で表す。** $Y_0$ と $K_0$ は auth に保持し、$E_\Pi$ に Docs への辺を追加する。ドキュメントの成果物は、YAML のヘッダーの type に、分野の型と $g$ の型の両方を記載する。

```math
E_\Pi \leftarrow E_\Pi \cup \{\, (d,\ \text{Docs}) : d \in R \,\}, \qquad
Y_{\text{Docs}} = Y^{15289}, \qquad
y \in \mathrm{type}(\delta) \cap O \Rightarrow g(y) \in \mathrm{type}(\delta)
```

C では、ドキュメントの type に 15289 の型を記載するので、$Y_{\text{Docs}}$ は 15289 の 7 個の一般の型と、記録の型を全て含む。$Y_0$ の型の名前は、$Y_{\text{Docs}}$ の型の名前と違う。そのため、$Y_{\text{Docs}} \cap Y_0 = \emptyset$ で、tree.md の型が互いに素である条件は成り立つ（[../documentation/formalization.md](../documentation/formalization.md)「形式と型」）。

C では、tree.md の $\mathrm{anc}$ と $Q(\delta)$ の式をそのまま使用する。この 2 個の式によって、Docs の規則は $O$ の型の成果物に適用される。$\mathrm{anc}^{*}(d) \ni \text{Docs}$ なので、$Y^{*}_d \supseteq Y_{\text{Docs}}$ になる。したがって、tree.md の $\mathrm{ok}(d, \delta)$ も成り立つ。tree.md の制約 $d(q) \ne 0 \Rightarrow y(q) \subseteq Y^{*}_{d(q)}$ によって、Docs の規則の対象は $Y_{\text{Docs}}$ の型になる。そのため、C では type に $g$ の型を記載する条件が必要である。

3 個の形の違いは、次のとおりである。

| 形 | パッケージの辺 | auth の内容（決定 13） | 既にある成果物の type |
|---|---|---|---|
| A | 変わらない | $K'^{\,\mathrm{all}}_{\text{Docs}}$ が増える | 変わらない |
| B | $R$ の分野の辺が docs に向く | 表題欄、ドキュメントの種類、要求の文のテストが docs に移る | 変わらない |
| C | $R$ の分野の辺が docs に向く | 変わらない | $g$ の型を追加する |

## プロファイルの間の依存

パッケージの依存は木である（決定 13）。この木では、根の waiso を除く全ての部分が、親をちょうど一つ有する（仮説）。

```math
\forall a \in \mathcal{P}_\Pi \setminus \{\text{waiso}\} :\ \bigl\lvert \{\, b : (a, b) \in E \,\} \bigr\rvert = 1
```

この条件のため、一つのプロファイルから出る辺は 1 本である。祖先は $E_\Pi^{+}$ でたどるので、親の祖先のテストと規則も使用できる（tree.md「プロファイルの祖先と型の制約」）。辺の候補と、$\mathrm{anc}$ への帰結は、次のとおりである。

| 辺 | 根拠 | $\mathrm{anc}$ への帰結 |
|---|---|---|
| $(\text{Math},\ \text{SW})$ | SW は Lean の証明のテスト $\nu_{\text{proof}}$ を有する（math-standards「プロファイルの要素への対応」） | $\mathrm{anc}(\text{Math}) = \{\text{SW}\} \cup \mathrm{anc}(\text{SW})$ |
| $(\text{Math},\ \text{Docs})$ | 定式化のドキュメントは、15289 の記述の型である（仮説） | $\mathrm{anc}(\text{Math}) = \{\text{Docs}\}$ |
| $(\text{MG},\ \text{Docs})$ | SEMP、PMP は 15289 の計画の型である（仮説） | $\mathrm{anc}(\text{MG}) = \{\text{Docs}\}$ |
| $(d,\ \text{Docs})$、$d \in R$ | 「型の分離」の B と C | $\mathrm{anc}(d) \ni \text{Docs}$ |

$(\text{Math},\ \text{SW})$ と $(\text{Math},\ \text{Docs})$ を両方を加算すると、Math は親を二つ有する。そのため、この 2 本の辺は、同時には選択できない。決定 53 で C を、決定 54 で $(\text{Math},\ \text{SW})$ を選択したので、Math は SW を通して Docs を使用する。このとき、辺と祖先は次のようになる。

```math
E_\Pi = \{(\text{NW},\ \text{SW}),\ (\text{Math},\ \text{SW})\} \cup \{\, (d,\ \text{Docs}) : d \in \{\text{PCB},\ \text{CAD},\ \text{Design},\ \text{SW},\ \text{MG}\} \,\}
```

```math
\mathrm{anc}(\text{NW}) = \mathrm{anc}(\text{Math}) = \{\text{SW},\ \text{Docs}\}, \qquad
\mathrm{anc}(\text{Docs}) = \emptyset, \qquad
\mathrm{anc}(d) = \{\text{Docs}\} \ \ (d \in \{\text{PCB},\ \text{CAD},\ \text{Design},\ \text{SW},\ \text{MG}\})
```

この $E_\Pi$ で、tree.md の $Q(\delta)$ は、Math の .lean のファイルに、次の分野の規則を適用する。

- 分野 0
- Math
- SW
- Docs

SW の規則のうち適用されるのは、対象の型が .lean のファイルの型と重なる規則である。例えば、ソースコードの型を対象に有する規則が適用される。読み込みの順序は、tree.md「読み込みの順序」の式を満たす次の列になる。

1. organize
2. waiso
3. auth
4. docs
5. pcb
6. cad
7. design
8. software
9. neuralware
10. management
11. math

## 工程の列

決定 55 で、MG の工程の列は $\Phi_{13}$ になった。Docs と Math の工程の列は、ほかの分野と同じ $\Phi_6$ である。Math には、数学に固有の工程の出典がない（math-standards「プロファイルの要素への対応」）。MG では、ECSS-M-ST-10C の 4.4 が 13 回のレビューを挙げる（management-standards「プロファイルの要素への対応」）。13 回の列は、$\Phi_6$ を連続した部分列に有する。7 回のレビューの名前は、ECSS-M-ST-10C の 4.4 による（仮説。調査は名前を挙げていない。）。

```math
\Phi_{13} = (\text{MDR},\ \text{PRR}) \frown \Phi_6 \frown (\text{FRR},\ \text{LRR},\ \text{CRR},\ \text{ELR},\ \text{MCR}), \qquad
\iota : \Phi_6 \to \Phi_{13}, \quad \mathrm{idx}_{13}(\iota(r)) = \mathrm{idx}_6(r) + 2
```

ECSS-M-ST-10C の表 F-1 は、日程に 9 個のレビューの印を付ける（management-standards「計画のドキュメントの項目とゲート」）。$\lvert \Phi_6 \rvert = 6$ なので、印のうち少なくとも 3 個は、$\Phi_6$ の外のレビューに付く。MG の列を $\Phi_6$ にすると、この 3 個以上のレビューで求める日程の成熟度 $\mu^{*}$ は、規則の表に入らない。MG の列を $\Phi_{13}$ にすると、ほかの分野のレビューとの対応は $\iota$ で決定される。review.md の $k^{*}_d$ と $\mathrm{pass}_d(k)$ の式は、列の長さによらず使用できる（質問 37）。

ゲートの合格基準は、ECSS-M-ST-10-01C の重大な RID と、NPR 7120.5F の JCL の 2 個の式で記述できる（management-standards「計画のドキュメントの項目とゲート」）。重大な RID の式は、../generalization.md「所見の分類と扱い」の重大な不適合と同じ形である（仮説）。

## 判定者の分類の方法

3 個の分野の規則の判定者も、../generalization.md「判定者の分類の方法」の $\eta(q)$ の式で決定する（決定 75）。プログラムで判定しない規則の判定者は、原則としてエディター（$L$）である。エディターでは判定できない十分な理由 $\mathrm{why}_H(q)$ を記録した規則の判定者は、人間（$H$）である。

```math
d(q) \in \{\text{Docs},\ \text{MG},\ \text{Math}\} :\quad
\eta(q) = \begin{cases}
P & \mathrm{prog}(q) \\
H & \lnot\,\mathrm{prog}(q) \ \land\ \mathrm{why}_H(q) \\
L & \text{それ以外}
\end{cases}
```

$\mathrm{prog}(q)$ は、../generalization.md の、プログラムで判定する条件である。[generalization.md](generalization.md) の $L$ の条件 $a(L, H) \ge a(H, H)$ は、3 個の分野の規則に適用しない。美しさの規則 $Q_{\mathrm{aes}}$ の判定者は、決定 41 と 58 による。

## 変数、目的、制約

../generalization.md「変数、目的、制約」の変数 $\Theta$ に、次の変数を追加する。

| 変数 | 内容 | 質問 |
|---|---|---|
| $\mathcal{S}'_{\text{Docs}}$、$B_{\text{Docs}}$ | Docs の規格と、本文を買う規格 | 31 |
| $\mathcal{S}'_{\text{MG}}$、$B_{\text{MG}}$ | MG の規格と、本文を買う規格 | 32 |
| $\mathcal{S}'_{\text{Math}}$、$B_{\text{Math}}$ | Math の規格と、本文を買う規格 | 33 |
| 価格が 0 の規格の手続 | 本文を取る規格と、手続をする人 | 34 |
| $Y_{\text{Docs}}$、$Y_0$、$E_\Pi$ | 型の分離の形 | 35 |
| $E_\Pi$ の Math の辺 | Math の親 | 36 |
| $\Phi_{\text{MG}}$ | MG の工程の列 | 37 |
| $\mathcal{P}_{\mathrm{micro}}$ の記録 | 管理システムのタスクに追加する記録 | 38 |
| $\theta_q \in \Theta^{\varnothing}_d$ | 3 個の分野で、出典にしきい値がない量と、条件付きの値 | 39 |
| $\chi$、$\mathrm{hum}$ の $Q_{\mathrm{aes}} \cap Q_{\text{Math}}$ | Math で美しさを評定した結果の扱い | 40 |
| 形式の証明がない定理の $z_q$ | 証明の判定 | 41 |
| $G$ | 英語のまま使用する用語 | 42 |

変数 $\pi(s)$ は、../generalization.md の変数で、規格の内容を LLM に使用する許諾の状態である。3 個の分野の、ISO 以外の発行元の資料の値は、節「ISO 以外の発行元の資料の許諾」にある。

目的は、../generalization.md の式のままである。この式は、見逃しと誤った指摘の重み付きの和である。制約には、次の四つを追加する。

- 型の分離：「型の分離」で選択した形のもとで、tree.md の $d \ne d' \Rightarrow Y_d \cap Y_{d'} = \emptyset$ が $\mathcal{D}_8 \cup \{0\}$ で成り立つ。
- 依存：「プロファイルの間の依存」の、親が一つの条件
- 読み込みの順序：tree.md の $\mathrm{idx}(b) < \mathrm{idx}(a)$ が、11 個の部分の列で成り立つ。
- 計画の受理：全ての硬い検証器の判定が合格である（judgment-docs-management-math.md「計画の式と、LLM が立てた計画の修正」）。

### ISO 以外の発行元の資料の許諾

決定 37 で、ISO 以外の全ての発行元の資料は $\pi(s) = \text{可}$ である。3 個の分野では、次の発行元の資料がこれに該当する。

- Docs：ASD、OASIS
- MG：ECSS、NASA、GAO
- Math：BIPM、W3C、OpenMath、NIST

BIPM は、GUM の複製と翻訳に、所長の書面の許可を求める（math-standards「規格の一覧」）。ITU も、書面の許可を求める。決定 37 で、GUM と ITU の資料は、許可を求めずに使用する。

## 調査で確認する点

調査を続けて確認する点は、3 本の調査の「これから確認する点」の節にある。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-28 | 最初の版 |
| 2026-11-28 | 用語を分野の標準の用語に修正した。形 C の $Y_{\text{Docs}}$ を $Y^{15289}$ にした。許諾の節を judgment-docs-management-math.md から移した。決定 53〜55、60 で決定した点を記載した。親が一つの条件の式から根を除いた |
| 2026-11-28 | 決定 60 で、確認する点から $W_{\mathrm{LC}}(\delta)$ の誤りの割合を除いた。調査の用語に合わせた。古い文を除き、許諾の段落を短くした |
| 2026-11-29 | 決定 75 に従い、節「判定者の分類の方法」を追加した。禁止の語と使用を避ける語を規定の語にした。調査で確認する点の一覧を、3 本の調査の節への参照にした（規則 F-1） |
