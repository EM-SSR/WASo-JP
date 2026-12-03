# MG の計画の式、検査、計画を修正する手順

## 範囲

このファイルは、プロファイル MG の計画の式と検査 $K'_{\text{MG}}$ を規定する。LLM が立てた計画を検査の指摘で修正する手順も規定する。式は、管理システムのタスクの計画（ミクロ）にも、プロジェクトからポートフォリオまでの計画（マクロ）にも適用する（決定 56）。規則の行と既定の値は [rules.md](rules.md) に、プロファイルのほかの要素は [formalization.md](formalization.md) にある。調査と決定のどちらにもない主張には、文の後に「（仮説）」を付ける。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [formalization.md](formalization.md) | 型、工程の列 $\Phi_{13}$、テーラリングの表の値 $x(\delta, k)$、成果物の表 |
| [rules.md](rules.md) | 規則の ID、既定の値 |
| [survey/management-standards.md](../survey/management-standards.md) | 計画の式、検証器の研究 |
| [formalization/review.md](../formalization/review.md) | 判定の値、$Q^{\varnothing}$ の欄と式、$\mathrm{pass}_d$ |
| [generalization.md](../generalization.md) | 所見の分類 $\chi$、提出の条件 $\mathrm{submit}$ |
| [Claude Code の調査の記録](../../society/log/survey/claude-code/evidence.md) | 同時に動くサブエージェントの最大値と、実行時間のイベント |
| [decisions/docs-management-math.md](../decisions/docs-management-math.md) | 決定 56 |

## 略語

survey/management-standards.md の略語の表のうち、このファイルで使用する略語は、次のとおりである。

| 略語 | 元の用語 |
|---|---|
| LLM | 大規模言語モデル |
| SEMP、WBS | システムズエンジニアリング管理計画、作業分解構成 |
| ConOps、WPD | 運用構想書、作業パッケージの記述 |
| CER、RAR | コストの見積りの報告、リスク評価の報告。formalization.md の成果物の表の記号 |
| FS、SS、FF、SF | 辺の種類。前の作業の終了から次の開始、開始から開始、終了から終了、開始から終了への依存 |
| CPM、EVM、JCL | クリティカルパス法、アーンドバリューマネジメント、コストと日程の同時信頼水準 |
| BCWS、BCWP、ACWP、BAC、EAC | 計画値、出来高、実コスト、完成時の総予算、完成時の見積り |
| CPI、SPI、TCPI | コスト効率指数、スケジュール効率指数、残作業効率指数 |
| ECSS | 欧州宇宙標準化協力機構（European Cooperation for Space Standardization） |
| NPR | NASA Procedural Requirements。米国航空宇宙局（NASA）の手続の要求 |
| RID | ECSS のレビューで問題を記録する様式（Review Item Discrepancy） |
| ES、EF、TF | 最も早い開始と終了の時刻、総余裕 |
| GUI | グラフィカルユーザーインターフェース（Graphical User Interface） |
| PRG、CMR、REVD、TPL | formalization.md の成果物の記号。日程の進捗の報告、コストと工数の報告、レビューの決定の記録、タスクの計画 |

## 計画

計画は、management-standards「一般化した問題と結論」の組 $\mathcal{P} = (A,\ E_{\mathcal{P}},\ h,\ d,\ \rho,\ b)$ である。24748-1 の A.9.3 は、同じ工程を、システムの構造の下の水準へ順に適用する形を挙げる。そこで、全ての水準で同じ $\mathcal{P}$ を使用し、水準ごとに単位を変える（仮説）。

| 水準 | $A$ | $h$ | $d$ | $\rho$ | $b$ |
|---|---|---|---|---|---|
| タスク | タスク | タスクの親、WBS の要素 | 秒 | トークン、サブエージェントの数 | トークン |
| プロジェクト | 作業パッケージ | WBS の親 | 日 | 計画が挙げる資源 | 金額 |
| プログラム、ポートフォリオ | プロジェクト | プログラム、ポートフォリオ | 月 | 計画が挙げる資源 | 金額 |

下の水準の計画は、上の水準の作業 $w$ を一つ親に有する。$\kappa$ は 1 トークンの金額である。出典に $\kappa$ の値はない。そのため、$\kappa$ を、成果物が記載する値 $\Theta^{\varnothing}_{\text{MG}}$ に追加する。SEMP は、$\kappa$ を評価の前に記載する（決定 57。[rules.md](rules.md)「成果物が書く計算の値」）。

```math
\mathrm{ES}_w \le \min_{c \in \mathrm{ch}(w)} \mathrm{ES}_c, \qquad
\max_{c \in \mathrm{ch}(w)} \mathrm{EF}_c \le \mathrm{EF}_w, \qquad
\kappa^{[w]} \sum_{c \in \mathrm{ch}(w)} b_c \le b_w
```

$\kappa^{[w]}$ は、金額とトークンの単位を統一する係数である。

```math
\kappa^{[w]} = \begin{cases}
\kappa & w \text{ がプロジェクトの水準の作業} \ \land\ \mathrm{ch}(w) \text{ がタスク} \\
1 & \text{それ以外}
\end{cases}
```

### 管理システムのタスクの計画

$\mathcal{P}_{\mathrm{micro}}$ は、formalization.md「ほかのファイルへの変更」の 4 個の記録から作成する。

```math
\mathcal{P}_{\mathrm{micro}} = (T,\ E_{\mathcal{P}},\ h,\ d,\ \rho,\ b), \qquad
h(t) = \begin{cases}
t' & t \text{ を起動したエージェントが } t' \text{ を持つ} \\
\mathit{account}(t) \text{ の WBS の要素} & \text{それ以外}
\end{cases}
```

実績は、既にある記録から、agent_id ごとに合計して取る。所要時間は subagent_completed のイベントの duration_ms である（Claude Code の調査の記録）。トークンの実績 $c_t$ は、API（Application Programming Interface）の要求ごとに記録した入力と出力のトークンの合計である（仮説）。タスクの計画 TPL は、管理システムがこの組を JSON に出力したファイルである。

## 計画の量

### 非巡回と CPM

$E_{\mathcal{P}}$ が非巡回であることは、位相の順序 $\pi$ があることと同じである。前進の計算では、$\mathrm{ES}_j$ を、辺の種類ごとの不等式を満たす最も早い時刻にする。後退の計算と総余裕は、management-standards「プログラムで判定できる計画の量」の式による。

```math
\mathrm{acyc}(\mathcal{P}) \iff \exists \pi : A \to \mathbb{N} \text{ が単射} :\ (i, j) \in E_{\mathcal{P}} \Rightarrow \pi(i) < \pi(j)
```

```math
\mathrm{FS} : \mathrm{ES}_j \ge \mathrm{EF}_i + l_{ij}, \quad
\mathrm{SS} : \mathrm{ES}_j \ge \mathrm{ES}_i + l_{ij}, \quad
\mathrm{FF} : \mathrm{EF}_j \ge \mathrm{EF}_i + l_{ij}, \quad
\mathrm{SF} : \mathrm{EF}_j \ge \mathrm{ES}_i + l_{ij}, \quad
\mathrm{EF} = \mathrm{ES} + \hat d
```

### 資源

資源 $r$ の使用量 $u_r(\tau)$ は、management-standards の式である。最大値 $R_r$ は、プロジェクトでは計画が記載する。タスクでは、サブエージェントの数の最大値を $R_{\mathrm{agents}} = 20$ にする。Claude Code は、セッションで 20 体が動いているとき、21 体目の起動を失敗させる（Claude Code の調査の記録）。

### EVM

時刻 $\tau$ の値は、次の式で決定する。タスクの水準では、完了したタスクだけに出来高を計上する（仮説）。プロジェクトの水準では、CMR が値を記載する。

```math
\mathrm{BAC} = \sum_{a} b_a, \quad
\mathrm{BCWS}(\tau) = \sum_{a : \mathrm{EF}_a \le \tau} b_a, \quad
\mathrm{BCWP}(\tau) = \sum_{a \text{ が } \tau \text{ までに完了}} b_a, \quad
\mathrm{ACWP}(\tau) = \sum_{a} c_a(\tau)
```

CPI、SPI、TCPI は、GAO-20-195G の表 23 の式である。TCPI は EAC を使用する。調査した範囲（management-standards「プログラムで判定できる計画の量」）には、EAC を計算する式がない。そのため、EAC の式は $\Theta^{\varnothing}_{\text{MG}}$ に追加する。CMR と TPL は、EAC の式を評価の前に記載する（決定 57）。式の変数は、次の 5 個である。

- ACWP
- BAC
- BCWP
- CPI
- SPI


### JCL

JCL は、NPR 7120.5F の 2.4.3.1 の確率 $\Pr(C \le B \land T \le T^{*})$ である。$C$ は残りの作業のコスト、$B$ は予算、$T$ は終了の時刻、$T^{*}$ は計画した終了の時刻である。タスクの水準では、管理システムが標本で推定する。次の 3 個には、出典の値がない。

- 標本を取る分布 $\mathrm{Dist}$
- 標本の数 $N$
- 乱数の種 $s_{\mathrm{JCL}}$

そのため、この 3 個は $\Theta^{\varnothing}_{\text{MG}}$ に追加し、計画が評価の前に記載する（決定 57）。$\mathrm{Dist}$ は、三点の見積り（楽観、最頻、悲観の値）を母数に有する分布である。計画が種を記載するので、第三者が同じ値を計算できる。$\widehat{\mathrm{JCL}}$ は $N$ 個の 0 と 1 の平均なので、推定の標準誤差は $1 / (2\sqrt{N})$ 以下である。$\mathrm{EF}^{(i)}_{\mathrm{end}}$ は、標本 $i$ の所要時間で CPM を再計算した終了の時刻である。

```math
\tilde d_t \sim \mathrm{Dist}(d^{-}_t,\ \hat d_t,\ d^{+}_t), \quad
\tilde c_t \sim \mathrm{Dist}(\rho^{-}_{t,\mathrm{tok}},\ \hat\rho_{t,\mathrm{tok}},\ \rho^{+}_{t,\mathrm{tok}}), \quad
\widehat{\mathrm{JCL}} = \frac{1}{N} \sum_{i=1}^{N} \mathbf{1}\Bigl[\sum_t \tilde c^{(i)}_t \le \mathrm{BAC} \ \land\ \mathrm{EF}^{(i)}_{\mathrm{end}} \le T^{*}\Bigr]
```

プロジェクトの水準では、成果物が YAML の results に JCL の値と計算の記録を記載する。検査は、review.md の $Q^{\varnothing}$ の式で、$\theta_q(\delta)$ を $\Theta^{0}_{\text{MG}}$ の値に置き換えて判定する。

## 検査

$K'_{\text{MG}}$ は、次の 13 個の検査から成る。検査の名前には、接頭辞 mg- を付ける。接頭辞がないと、MG の検査 items と Docs の検査 items の名前が重なるためである。$\psi_q$ が真のとき違反である。指摘の location は、作業の ID か、ドキュメントの項目である。

| 検査 | 対象の型 | $\psi_q$ |
|---|---|---|
| mg-acyclic | 日程、タスクの計画 | $\lnot\mathrm{acyc}(\mathcal{P})$ |
| mg-logic | 日程、タスクの計画 | 次のどれかの作業がある。<br>・開始以外で先行がない<br>・終了以外で後続がない<br>・開始日を決定する先行がないか、終了日が後続の日付を決定しない（宙に浮いた論理） |
| mg-critical-path | 日程、タスクの計画 | 基準日から終了のマイルストーンまで、$\mathrm{TF} = 0$ の作業がつながらない |
| mg-float | 日程、タスクの計画 | $\mathrm{TF}_a > \theta_q$、制約の数 $> \theta_q$、ラグの数 $> \theta_q$ のどれか |
| mg-resource-load | 日程、タスクの計画 | $\exists r, \tau :\ u_r(\tau) > R_r$ |
| mg-vertical-trace | 日程、タスクの計画、WBS | 「計画」の節の 3 個の不等式のどれかが偽 |
| mg-wbs-cover | WBS、WPD、日程 | 作業パッケージに該当しない作業があるか、作業がない作業パッケージがある |
| mg-evm | CMR、タスクの計画 | 次のどれかが成り立つ。<br>・$\mathrm{TCPI} - \mathrm{CPI} > 0.05$<br>・$\mathrm{CPI} < \theta_q$<br>・SPI が $[0.90,\ 1.10]$ の外にある作業について、資源を移す処置を PRG が記載していない |
| mg-jcl | SEMP、CER、タスクの計画 | $\mathrm{JCL} < 0.50$、又は $0.50 \le \mathrm{JCL} < 0.70$ で REVD に理由がない |
| mg-risk-index | RAR | 受け入れたリスクの指標が E4、E5、D5 のどれか |
| mg-split | WBS、WPD | $\mathrm{split}(w) = \text{分解する}$ の葉 $w$ がある |
| mg-items | 型ごとの必須の項目の表を有する型 | YAML の欄か、見出しの項目がない。PRG では、記載した遅延と前倒しの別が、記録から計算した傾き $\beta$ の符号に合わない |
| mg-gate | REVD | 重大な RID が閉じていないか、$\mathrm{dec}(k)$ がない |

$\mathrm{split}(w)$ は、management-standards の式で、10C の附属書 H の 11 個の質問による。

## 計画を修正する手順

LLM が立てた計画は、LLM-Modulo の形で修正する。LLM-Modulo は、LLM が案を出力し、検証器の群が合否を判定する計画の方式である（Kambhampati ら 2024。management-standards「LLM が立てた計画の誤りと検証器」）。ライター $W$ が案を出力し、審査が合否を決定する。提出を阻止する規則が、硬い検証器に該当する。硬い検証器は、水準が無料か本文の規則で、判定者は $\eta = P$ か $\eta = L$ である。水準が知識の規則は、判定者によらず、柔らかい検証器に該当する。水準が知識の規則の違反は懸念事項なので、提出を阻止しない（[generalization.md](../generalization.md)「所見の分類と扱い」）。

```math
\mathrm{accept}(\mathcal{P}) \iff \mathrm{submit}(\mathcal{P}), \qquad
x_0 = \bigl(0,\ W(\mathit{spec})\bigr)
```

```math
(i,\ \mathcal{P}) \to \begin{cases}
\text{受理} & \mathrm{accept}(\mathcal{P}) \\
\bigl(i + 1,\ W(\mathcal{P},\ \mathcal{F}(\mathcal{P}))\bigr) & \lnot\mathrm{accept}(\mathcal{P}),\ i < i_{\max} \\
\text{人間に出す}\ \bigl(\mathcal{P},\ \mathcal{F}(\mathcal{P})\bigr) & \lnot\mathrm{accept}(\mathcal{P}),\ i = i_{\max}
\end{cases}
```

$\mathit{spec}$ は、マクロでは ConOps と SEMP、ミクロでは人間のタスクの指示である。所見は、違反した作業の ID と値を有する。Valmeekam ら 2023 の検証器 VAL（計画の妥当性を判定するツール）も、失敗した操作を指摘した。修正する回数の最大値 $i_{\max}$ には、出典の値がない。そのため、$i_{\max}$ は $\Theta^{\varnothing}_{\text{MG}}$ に追加する。マクロでは SEMP が、ミクロでは TPL が、$i_{\max}$ を記載する（決定 57）。参考の値は、Valmeekam ら 2023 の Blocksworld の結果である。Blocksworld は、積み木の並べ替えの計画の課題である。GPT-4 が VAL の指摘で計画を修正した回数の平均は、3.68 回であった（management-standards「LLM が立てた計画の誤りと検証器」）。

計画を受理した後も、実績が入るごとに計画を検査する。次の条件が真になると、計画は「要更新」になり、$i = 0$ から繰り返す。完了した作業の実績の時刻は、次の案でも変えない（仮説）。

```math
\mathrm{replan}(\tau) \iff \exists f \in \mathcal{F}(\mathcal{P},\ \tau) :\ q(f) \in \{\text{WR-8},\ \text{WR-11},\ \text{WR-12},\ \text{WR-14}\} \ \lor\ \exists t :\ \mathrm{state}(t) = \text{作業中} \land \tau - \mathrm{ES}_t > d^{+}_t
```

ミクロでは、管理システムが記録の変わるごとに検査し、所見を管理 GUI に表示する。人間は、管理 GUI で計画と所見を確認して、タスクを取り下げられる。マクロでは、日程と計画のドキュメントの審査で同じ式を使用し、受理した計画を人間がレビューで承認する。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-28 | 最初の版 |
| 2026-11-28 | 決定 57 に従い、$\kappa$、EAC の式、JCL の分布と標本の数と乱数の種、$i_{\max}$ を、成果物が記載する値 $\Theta^{\varnothing}_{\text{MG}}$ にした。規則の ID を、MG の群から WR の群に変えた |
| 2026-11-28 | 検査の名前に、接頭辞 mg- を付けた。決定 69 に従い、参照するドキュメントの表で、$x(\delta, k)$ の呼び名を ECSS の用語テーラリング（tailoring）を使用した「テーラリングの表の値」にした。レビューの指摘に従い、略語の表に GUI を追加した。略語の表に ECSS と NPR を追加し、接頭辞の理由の文を修正した。表記のルールに従い、「からなる」を「から成る」にした |
