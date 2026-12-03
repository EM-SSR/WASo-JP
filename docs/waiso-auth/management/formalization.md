# プロファイル MG の定式化

## 範囲

このファイルは、waiso-for-management が提供するプロファイル $\Pi_{\text{MG}}$ を規定する。調査と決定のどちらにもない主張には、文の後に「（仮説）」を付ける。

```math
\Pi_{\text{MG}} = (\text{MG},\ \mathrm{Fmt}_{\text{MG}},\ Y_{\text{MG}},\ K'_{\text{MG}},\ \Phi_{13},\ \Delta_{\text{MG}},\ \Theta^{0}_{\text{MG}})
```

$K'_{\text{MG}}$ は checks.md に、$\Theta^{0}_{\text{MG}}$ は rules.md にある。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [formalization/tree.md](../formalization/tree.md)、[formalization/review.md](../formalization/review.md) | $\Pi_d$ の組、$E_\Pi$、型の決定の方法、$\mu^{*}$、$\mathrm{pass}_d$ |
| [profiles/generalization-docs-management-math.md](../profiles/generalization-docs-management-math.md) | 記号と略語の表、$\Pi_{\text{MG}}$ の候補、$\Phi_{13}$ と $\iota$ |
| [decisions/docs-management-math.md](../decisions/docs-management-math.md) | 決定 49〜60 |
| [survey/management-standards.md](../survey/management-standards.md)、[出典の記録](../survey/evidence/management-standards-evidence.md) | 規格の版 |
| [society/formalization.md](../../society/formalization.md) | 状態機械と記録 |
| [checks.md](checks.md)、[rules.md](rules.md) | 計画の式と検査、規則の行 |
| [design/process.md](../design/process.md) | 根拠の水準、成熟度 |
| [docs/sources/standards/process/](../../sources/standards/process/README.md) の ecss-2025-e-st-40c-rev1-software.txt | ECSS-E-ST-40C Rev.1 の全文。テーラリングの 4.4 と附属書 S.1 |
| [docs/sources/standards/management/planning/](../../sources/standards/management/planning/README.md) の ecss-2009-m-st-10c-rev1-project-planning.txt | ECSS-M-ST-10C Rev.1 の全文。顧客への要求の 5.1.2 |

## 略語

略語の元の用語は、profiles/generalization-docs-management-math.md と survey/management-standards.md の略語の表にある。このファイルで追加する略語は、次のとおりである。

| 略語 | 元の用語 |
|---|---|
| ConOps | 運用構想書（Concept of Operations） |
| WPD | 作業パッケージの記述（Work Package Description） |
| MSPDI、XER、PMXML | Microsoft Project の XML の形式、Primavera P6 の 2 形式 |

## 規格

$\mathcal{S}'_{\text{MG}}$ は、決定 50 と決定 52 の規格である。$B_{\text{MG}} = \emptyset$ である。水準は、[design/process.md](../design/process.md)「根拠の水準」と同じ 3 値で、規則の内容を確認した資料を表す。

| 群 | 規格 | 水準 | 参照した範囲 |
|---|---|---|---|
| 宇宙 | ECSS-M-ST-10C Rev.1、10-01C、60C、80C | 本文 | 10C の 4.4、5.1.2、附属書 A、C、D、F、G、H |
| 政府 | NASA NPR 7120.5F、GAO-16-89G、GAO-20-195G | 本文 | 7120.5F の 2.4、GAO の 2 本の指針 |
| 政府 | NASA NPR 7123.1D | 知識 | 版と発効の日付 |
| 技術の計画 | ISO/IEC/IEEE 24748-1:2024 | 本文 | 5.1、表 1、A.9.3。本文は .work/waiso-auth/purchased/text/ にある |
| 技術の計画 | ISO/IEC/IEEE 24748-4:2026、16326:2019 | 無料 | 試し読みの目次と序文 |
| アセット | ISO 55001:2024 | 無料 | 試し読みの目次、序文、箇条 3 |
| プロジェクト | ISO 21500、21502〜21506、21508、21511、10006 | 知識 | 書誌と要旨 |
| リスク、イノベーション、アセット | ISO 31000、IEC 31010、ISO 56001、56002、55000、55002、ISO/IEC 19770-1 | 知識 | 書誌と要旨 |

成果物の表は、Design の表と同じく、29148 と 15289 の目次も無料の根拠に使用する。

全ての規格で $\pi(s) = \text{可}$ である。根拠の決定は、次のとおりである。

- ISO、IEC：決定 1
- NASA：決定 18
- ECSS、GAO：決定 37

## 成果物の形式と型

決定 53 により、qmd の成果物は、YAML のヘッダーの type に MG の型と $g(y)$ の型を記載する。$g(y) \in Y_{\text{Docs}}$ で、$\mathrm{anc}(\text{MG}) = \{\text{Docs}\}$ なので、$\mathrm{ok}(\text{MG}, \delta)$ が成り立つ。例えば、PMP の type の値は「PMP、計画」である。

| 型 $y \in Y_{\text{MG}}$ | 形式 | $g(y)$ | 出典 |
|---|---|---|---|
| ConOps | qmd | 記述 | 29148 附属書 B、15289 10.8 |
| SEMP、PMP | qmd | 計画 | 24748-4 箇条 6、16326 箇条 7、10C 附属書 A |
| 製品の木、WBS、WPD | qmd | 記述 | 10C 附属書 B、C、D |
| 日程 | MSPDI（.xml）、XER（.xer）、PMXML（.xml） | 計画 | 60C 附属書 B |
| 日程の進捗の報告、コストの見積りの報告、コストと工数の報告 | qmd | 報告 | 60C 附属書 C、G、J |
| リスク管理の方針、リスク管理の計画、リスク評価の報告 | qmd | 方針、計画、報告 | 80C 附属書 A、B、C |
| SAMP、プログラムのロードマップ | qmd | 計画 | 55001 6.2.1、21503 |
| レビューの決定の記録 | qmd | 記録 | 10-01C 5.6、24748-1 表 1 |
| タスクの計画 | JSON（.plan.json） | 計画 | 決定 56 |

日程のファイルの型は、拡張子と根の要素で決定する（仮説）。$\mathrm{root}(\delta)$ は XML の根の要素の名前空間と名前である。

```math
\mathrm{type}(\delta) = \begin{cases}
\{\text{日程}\} & \mathrm{ext}(\delta) = \texttt{.xer} \ \lor\ \bigl(\mathrm{ext}(\delta) = \texttt{.xml} \land \mathrm{root}(\delta) \in \{\text{MSPDI の Project},\ \text{APIBusinessObjects}\}\bigr) \\
\{\text{タスクの計画}\} & \text{名前が } \texttt{.plan.json} \text{ で終わる} \\
\mathrm{split}(\mathit{type}(\delta)) & \mathrm{ext}(\delta) = \texttt{.qmd}
\end{cases}
```

日程のファイルは MPXJ で参照する。基準と現行の日程は、同じファイルの別の欄に入る。

## 工程の列

### レビューの列

MG の工程の列は、ECSS-M-ST-10C が 4.4 で挙げる 13 回のレビューである（決定 55）。$\phi(k)$ は、レビュー $k$ が属する段階で、4.4.3 の本文による。

```math
\Phi_{13} = (\text{MDR},\ \text{PRR},\ \text{SRR},\ \text{PDR},\ \text{CDR},\ \text{QR},\ \text{AR},\ \text{ORR},\ \text{FRR},\ \text{LRR},\ \text{CRR},\ \text{ELR},\ \text{MCR})
```

```math
\phi(\text{MDR}) = 0,\ \ \phi(\text{PRR}) = \text{A},\ \ \phi(\{\text{SRR},\ \text{PDR}\}) = \text{B},\ \ \phi(\text{CDR}) = \text{C},\ \ \phi(\{\text{QR},\ \text{AR},\ \text{ORR}\}) = \text{D},\ \ \phi(\{\text{FRR},\ \text{LRR},\ \text{CRR},\ \text{ELR}\}) = \text{E},\ \ \phi(\text{MCR}) = \text{F}
```

ほかの分野のレビューとの対応は、$\iota : \Phi_6 \to \Phi_{13}$、$\mathrm{idx}_{13}(\iota(r)) = \mathrm{idx}_6(r) + 2$ である。ほかの分野のレビュー $r$ と、MG のレビュー $\iota(r)$ は、同じ日に開く（仮説）。

### テーラリング

MG では、成果物をレビューに提出する要求のうち、計画に該当しない要求を、ECSS のテーラリング（tailoring）で外す。テーラリングは、次の手続である（ECSS-E-ST-40C Rev.1 の附属書 S.1）。

1. 規格の要求を見直し、要求ごとに、そのプロジェクトで適用するかどうかを表に記載する。附属書 S.1 は、この表をテーラリングの表（tailoring table）と呼ぶ。
2. プロジェクトの特徴をテーラリングの理由として記載し、テーラリングの表と共に短いドキュメントにする。

附属書 S.1 は、プロジェクトを特徴付ける質問の一つに、プロジェクトで開くレビューを選択する質問を挙げる。その質問は、QR と AR のようにレビューをまとめる例と、CDR のようにレビューを省く例を示す。同じ規格の 3.4 の b の注記は、適用しないとした要求を tailored out と記載する。ECSS-M-ST-10C Rev.1 の 5.1.2 の d では、顧客が、テーラリングで、供給者が満たす最小限の要求を決定する。

$x(\delta, k) \in \{0, 1\}$ は、成果物の表の行 $\delta$ とレビューの列 $k$ の組の、テーラリングの表の値である。成果物 $\delta$ がレビュー $k$ に該当しないとき、$\delta$ をレビュー $k$ に提出する要求をテーラリングで外し、$x(\delta, k) = 1$ にする。このとき、その列で $\delta$ を除外にする（決定 55）。$x(\delta, k) = 0$ は、その要求を適用することを表す。

### 打ち上げのないとき

FRR と LRR は、打ち上げの前のレビューである（4.4.3.7.3、4.4.3.7.4）。$\lambda \in \{0, 1\}$ は、計画の対象に打ち上げがあるかを表す。$\lambda$ は計画ごとに決定される値なので、$\Theta^{\varnothing}_{\text{MG}}$ に追加し、SEMP が記載する（決定 57。[rules.md](rules.md)「成果物が書く計算の値」）。人間は、SEMP を承認するときに $\lambda$ も承認する。$\lambda = 0$ の計画では、打ち上げがないので、FRR と LRR を開かない。そのため、どの成果物も FRR と LRR に該当しない。決定 55 により、FRR と LRR の列の全ての行で $x(\delta, k) = 1$ である。人間は、管理 GUI の「テーラリングの表」の画面で $x$ を変える。レビューの合否と決定の式は、rules.md「レビューの合格基準と決定」にある。

## 成果物と成熟度

### 表 F-1 から成熟度を決定する式

ECSS-M-ST-10C の表 F-1 は、管理のドキュメントを出力するレビューに印を付ける。行の印は、成熟度が順に進むことを表し、最後の印のレビューでドキュメントは完成する（附属書 F）。行 $\delta$ の印のレビューのうち、$x(\delta, k) = 0$ の列 $k$ を順に $k_1, \dots, k_m$ と記載する。

```math
\mu^{*}(\delta, k_i) = \begin{cases}
\text{Final} & i = m \\
\text{Preliminary} & i = 1 < m - 1 \\
\text{Baseline} & i = 1 = m - 1 \ \lor\ i = 2 < m \\
\text{Updated} & 2 < i < m
\end{cases}
```

1 行目は附属書 F の本文による。2〜4 行目は仮説である。成熟度の値は、design/process.md「成熟度」と同じである。

### 成果物の表

PMP から RAR までの 9 行は、10C の表 F-1（本文）の印から、上の式で値を決定した。表の記号は、次の成熟度を表す。

- P：Preliminary
- B：Baseline
- U：Updated
- F：Final

「なし」は、そのレビューで新しい成熟度を求めないことを表す。CRR、ELR、MCR は、1 列にまとめた。

| 記号 | 成果物 | MDR | PRR | SRR | PDR | CDR | QR | AR | ORR | FRR | LRR | CRR〜MCR | 根拠 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| CONOPS | ConOps | P | B | U | F | なし | なし | なし | なし | なし | なし | なし | 29148 附属書 B（無料）、15289 10.8（無料）、値（知識） |
| SEMP | SEMP | なし | P | B | F | なし | なし | なし | なし | なし | なし | なし | 24748-4 6（無料）、値は PMP と同じ（知識） |
| PMP | PMP | なし | P | B | F | なし | なし | なし | なし | なし | なし | なし | 10C 附属書 A（本文）、16326 7（無料）、15289 10.42（無料） |
| PT | 製品の木 | なし | P | B | U | U | U | F | なし | なし | なし | なし | 10C 附属書 B（本文） |
| WBS | WBS | なし | P | B | F | なし | なし | なし | なし | なし | なし | なし | 10C 附属書 C（本文） |
| WPD | WPD | なし | P | B | F | なし | なし | なし | なし | なし | なし | なし | 10C 附属書 D（本文） |
| SCH | 日程 | P | B | U | U | U | U | U | U | F | なし | なし | 60C 附属書 B（本文） |
| CER | コストの見積りの報告 | なし | P | B | F | なし | なし | なし | なし | なし | なし | なし | 60C 附属書 G（本文） |
| RPOL | リスク管理の方針 | P | B | U | F | なし | なし | なし | なし | なし | なし | なし | 80C 附属書 A（本文） |
| RMP | リスク管理の計画 | P | B | U | F | なし | なし | なし | なし | なし | なし | なし | 80C 附属書 B（本文）、15289 10.52（無料） |
| RAR | リスク評価の報告 | なし | P | B | U | U | U | U | U | F | なし | なし | 80C 附属書 C（本文） |
| SAMP | SAMP | なし | P | B | なし | なし | なし | なし | U | なし | なし | ELR で F | 55001 6.2.1（無料）、値（知識） |
| REVD | レビューの決定の記録 | B | B | B | B | B | B | B | B | B | B | 各列で B | 10-01C 5.6（本文）、24748-1 表 1（本文）、NPR 7120.5F 2.4.4.3（本文） |

SCH と RAR に付けた FRR の印は、PDF から取り出したテキストで、印の位置から参照した（仮説）。REVD は記録なので、design/process.md「成熟度」と同じく、Baseline と「なし」だけで記載する。

### レビューに出さない成果物

次の表の 4 行は、成果物の表に入れず、どのレビューでも成熟度を求めない。PRG と CMR は、10C の表 G-1 にある。表 G-1 は、定期に提出するか、出来事が起きたときに提出するドキュメントの表である。ROAD はプログラムの計画、TPL はタスクの計画である。$K'_{\text{MG}}$ の検査は、ファイルが変わるごとに適用される。

| 記号 | 成果物 | 根拠 |
|---|---|---|
| PRG | 日程の進捗の報告 | 10C 表 G-1（本文）、60C 附属書 C（本文）、15289 10.41（無料） |
| CMR | コストと工数の報告。EVM の値を記載する（仮説） | 10C 表 G-1（本文）、60C 附属書 J（本文） |
| ROAD | プログラムのロードマップ | 21503（知識） |
| TPL | タスクの計画（管理システムが出力する） | 決定 56、24748-1 A.9.3（本文） |

## ほかのファイルへの変更

決定 53〜55 による [formalization/tree.md](../formalization/tree.md) と [formalization/review.md](../formalization/review.md) への変更は、それぞれのファイルに追加した。tree.md には、management の部分と、MG から Docs への辺を追加した。review.md では、レビューを通る条件にテーラリングの表の値 $x(\delta, k)$ の前提を追加し、$Q^{\varnothing}$ の形式の条件に TPL の JSON を追加した。このファイルに記載するのは、まだ society/formalization.md に追加していない変更である。society/formalization.md は、このファイルを記載した時点では変えていない。

「記録」の節に、タスクの 4 個の記録を追加する（決定 56）。$t, u \in T$ はタスクである。lo と hi は楽観と悲観の値、ml は最頻の値である（仮説）。

| 表 | 列 | 記号 |
|---|---|---|
| task_edges | pred、succ、kind（辺の種類。checks.md「略語」）、lag（秒） | $(t, u) \in E_{\mathcal{P}}$、$\mathrm{lag}_{tu}$ |
| task_estimates | task、d_lo、d_ml、d_hi（秒）、written | $d_t = (d^{-}_t,\ \hat d_t,\ d^{+}_t)$ |
| task_resources | task、resource（tokens、agents）、lo、ml、hi | $\rho_{t,r}$ |
| task_budgets | task、amount（トークン）、account（WBS のコード） | $b_t$、$h(t)$ |

この 4 個の記録から作成する計画 $\mathcal{P}_{\mathrm{micro}}$ と実績の値は、checks.md「管理システムのタスクの計画」の式で決定される。

「状態機械」の節のタスクの行に、作業中に移る条件を追加する。$\mathrm{accept}(\mathcal{P})$ は、checks.md「計画を修正する手順」の受理の条件である。

```math
\text{未着手} \to \text{作業中} \iff \mathrm{accept}(\mathcal{P}_{\mathrm{micro}}) \ \land\ \forall (t', t) \in E_{\mathcal{P}} :\ \mathrm{state}(t') = \text{完了}
```

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-28 | 最初の版 |
| 2026-11-28 | tree.md と review.md への変更を、それぞれのファイルに追加し、この節から除いた。$\lambda$ を、SEMP が記載する値 $\Theta^{\varnothing}_{\text{MG}}$ にした |
| 2026-11-28 | 決定 69 に従い、$x(\delta, k)$ の呼び名を、ECSS の用語テーラリング（tailoring）を使用した「テーラリングの表の値」にした。工程の列の節を「レビューの列」「テーラリング」「打ち上げのないとき」の 3 個の小節に分け、ECSS-E-ST-40C Rev.1 の附属書 S.1 と 3.4 の b の注記、ECSS-M-ST-10C Rev.1 の 5.1.2 の d を引いて、テーラリングと $x(\delta, k)$ を定義した。規格の表の 10C の参照した範囲に 5.1.2 を、参照するドキュメントの表に 2 本の原文を追加した。レビューの指摘に従い、rules.md の節の名前を「レビューの合格基準と決定」に修正した。ほかのファイルへの変更の節で、このファイルに記載する変更の文を一つにした |
