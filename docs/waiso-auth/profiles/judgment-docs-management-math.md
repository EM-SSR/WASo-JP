# ドキュメント、マネジメント、数学のプロファイルの判定の定式化

## 範囲

このドキュメントは、3 個のプロファイル（Docs、MG、Math）の審査で使用する判定の式を記載する。対象は、次の五つである。

- メモ書きと成果物を区別する条件
- 計画の式と、LLM（大規模言語モデル）が立てた計画の修正
- 出典にしきい値がない量
- Math の成果物の正しさと美しさ
- 英語の用語と Language Confusion

ISO 以外の発行元の資料の許諾は、[generalization-docs-management-math.md](generalization-docs-management-math.md)「ISO 以外の発行元の資料の許諾」にある。記号と略語の表と、$\Pi_d$ の候補は、[generalization-docs-management-math.md](generalization-docs-management-math.md) にある。既にある式は参照し、再び記述しない。調査と決定のどちらにもない主張は、文の後に「（仮説）」を付ける。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [generalization-docs-management-math.md](generalization-docs-management-math.md) | 3 個のプロファイルの一般化。記号と略語の表 |
| [questions-docs-management-math.md](questions-docs-management-math.md) | 質問 31〜42 |
| [../generalization.md](../generalization.md) | 判定者 $\eta(q)$、所見の分類 $\chi$、提出の条件 $\mathrm{submit}$、コンテクストの組立て $C_a$ |
| [../formalization/review.md](../formalization/review.md) | $Q_{\mathrm{aes}}$、最終成果物 $\mathrm{fin}$、$\mathrm{hum}$、レビューを通る条件 $\mathrm{pass}_d$ |
| [generalization.md](generalization.md) | $\Theta^{\varnothing}_d$ の判定の値 $z_q$、デザインの提供の繰り返し |
| [../decisions.md](../decisions.md) | ユーザーの決定。「決定 N」と記載する |
| [../survey/docs-standards.md](../survey/docs-standards.md) | 材料の調査。Docs の規格、検査、Language Confusion |
| [../survey/management-standards.md](../survey/management-standards.md) | 材料の調査。MG の規格、計画の式、検証器 |
| [../survey/math-standards.md](../survey/math-standards.md) | 材料の調査。Math の規格、検査、正しさと美しさ |
| [../../society/formalization.md](../../society/formalization.md) | 管理システムのタスクと、エージェントの親子 |
| [../requirements.md](../requirements.md) | 要件と、3 個目の依頼で変わった方針 |
| [../management/rules.md](../management/rules.md)、[../management/formalization.md](../management/formalization.md) | MG の規則と、成果物が記載する計算の値。成果物の記号 |
| [../documentation/checks.md](../documentation/checks.md) | Docs の検査。行の単位で言語を判定する検査 |

## 記号と略語

このドキュメントで追加する記号と略語は、次のとおりである。

| 記号と略語 | 意味 |
|---|---|
| LCB | Language Confusion Benchmark。指定と違う言語が混ざる現象を測定するデータセット |
| LPR | Line-level Pass Rate。全ての行が正しい言語である応答の割合 |
| KDP | NASA の主要な決定の時点（Key Decision Point） |
| $G$ | 英語のまま使用する用語の集合（用語集） |
| $\mathcal{P}_{\mathrm{micro}}$ | 管理システムのタスクから作成する計画 |
| $Q_{\mathrm{corr}}$ | Math の正しさの規則の集合 |
| TPL | タスクの計画。管理システムが出力する成果物の記号である（[../management/formalization.md](../management/formalization.md)「レビューに出さない成果物」） |

## メモ書きと成果物を区別する条件

docs-standards「メモ書きと成果物を区別する条件」は、成果物の条件 $\mathrm{deliv}(\delta)$ を 3 個の項で記載する。成熟度の項とレビューの記録の項は、review.md「レビューを通る条件」の $\sigma(\delta) = \text{承認} \land \hat\mu(\delta) \ge \mu^{*}(\delta, k)$ に対応する（仮説）。したがって、Docs が追加する項は $\mathrm{miss}(\delta) = \emptyset$ である。この項を $K'_{\text{Docs}}$ の検査にし、$\Theta^{0}_{\text{Docs}}$ の $\lvert\mathrm{miss}\rvert = 0$ で判定する。必須の項目の集合 $R(y)$ は、Directives Part 2 の表 2 と、15289 の試し読みの範囲から作成する。15289 の 7.2〜7.8 は、試し読みの範囲の外にある（質問 31）。決定 49 で 15289 の本文は買わないので、7.2〜7.8 の内容は $R(y)$ に追加しない。

## 計画の式と、LLM が立てた計画の修正

management-standards「ミクロの計画とマクロの計画を同じ式で扱う」は、計画 $\mathcal{P}$ を全ての水準で使用する仮説を立てる。次の表のとおり、水準ごとに、作業の単位と量の単位が変わる。この表を、管理システムのタスクに適用する（仮説）。

| 水準 | 作業 $a \in A$ | $h$ | $d$ の単位 | $\rho$、$b$ の単位 |
|---|---|---|---|---|
| 管理システム | タスクと、エージェントの 1 回の作業 | エージェントの親子 | 秒、分 | トークン、費用 |
| プロジェクト | 作業パッケージ | WBS の親 | 日 | 金額 |
| プログラム、ポートフォリオ | プロジェクト | プログラムとポートフォリオの親 | 月、年 | 金額 |

管理システムは、タスクの状態を記録する。エージェントの親子は、Agent の呼出しの記録から作成する（society/formalization.md「状態機械」）。そのため、管理システムは $A$ と $h$ を有する。今の記録にないのは、次の 4 個である。

- 作業の間の辺 $E_{\mathcal{P}}$
- 所要時間 $d$ の見積り
- 資源の量 $\rho$
- 予算 $b$

この 4 個を記録に追加するかで、ミクロの水準に適用する検査が変わる（質問 38）。決定 56 で、4 個を記録に追加し、$K'_{\text{MG}}$ を全て適用することにした。

```math
K'_{\text{MG}}(\mathcal{P}_{\mathrm{micro}}) = \begin{cases}
K'_{\text{MG}} & E_{\mathcal{P}},\ d,\ \rho,\ b \text{ を記録する} \\
\{\text{非巡回},\ \text{垂直のトレーサビリティー}\} & A \text{ と } h \text{ だけを記録する}
\end{cases}
```

垂直のトレーサビリティーと出来高の集計の式は、management-standards「ミクロの計画とマクロの計画を同じ式で扱う」にある。分解するかを決定する規則 $\mathrm{split}(w)$ も、同じ節にある。$\mathrm{split}(w)$ では、計画を立てる者が、作業 $w$ ごとに 11 個の質問に答える。大半が「はい」なら、$w$ を分解する。質問は、ECSS-M-ST-10C の附属書 H にある。附属書 H は、「大半」の数を規定しない。この数は、決定 57 により、WBS が記載する値 $y^{+}$ と $y^{-}$ である（[../management/rules.md](../management/rules.md)「成果物が書く計算の値」）。

LLM が立てる計画は、LLM-Modulo の形で修正する（management-standards「LLM が立てた計画の誤りと検証器」）。LLM が案を出力し、検証器が合否を決定する。この繰り返しは、generalization.md「デザインを提供すること」の $\delta^{(i)}$ の式で、$\delta$ を $\mathcal{P}$ に置き換えた形である（仮説）。検証器は、判定者 $\eta(q)$ で次のように分かれる。

- 硬い検証器：$K'_{\text{MG}}$ の検査。$\eta(q) = P$ である。
- 柔らかい検証器：好みを確認する規則。../generalization.md「判定者の分類の方法」の式で、$\eta(q) = L$ か $H$ になる。

$\mathcal{P}^{(i)}$ を受理する条件は、全ての硬い検証器が合格を返すことである。繰り返しの最大回数 $i_{\max}$ は、決定 57 により、SEMP と TPL が記載する値である（[../management/rules.md](../management/rules.md)「成果物が書く計算の値」）。Valmeekam ら 2023 では、最大回数を 15 回にした。Blocksworld（積み木の並べ替えの計画の課題）で修正した計画では、1 件当たりの修正の回数の平均が 3.68 回であった。

## 出典にしきい値がない量

3 個の分野の $\Theta^{\varnothing}_d$ と、適用に条件が付く値は、次のとおりである。

| 分野 | $\Theta^{\varnothing}_d$ | 条件が付く値 | 出典 |
|---|---|---|---|
| Docs | 和文の読みやすさ $X$ のしきい値。英文の Flesch–Kincaid の 8 は、Vale のドキュメントの例である | なし | docs-standards「プログラムで測定できる量とツール」 |
| MG | 総余裕の最大値、制約とラグの数 | $\mathrm{JCL} \ge 0.70$ は、ライフサイクルのコストが 2.5 億ドルを超えるプロジェクトの KDP C の値である。リスクの指標 E4、E5、D5 は、ECSS-M-ST-80C の図の例である | management-standards「計画のドキュメントの項目とゲート」「プロファイルの要素への対応」 |
| Math | 数値の再計算の許容幅 $\epsilon_q$ | なし | math-standards「プログラムで判定できる量とツール」 |

決定 42 で、Design、SW、NW の $\Theta^{\varnothing}_d$ の値は、成果物が評価の前に記載する。判定の値 $z_q$ の式は、generalization.md「出典にしきい値がない量」にある。決定 57 で、この式を 3 個の分野に広げた。条件が付く値は、決定 57 により、$\Theta^{0}_d$ の既定の値にした（質問 39）。

## 正しさと美しさ

数学者 255 人の評定では、美しさ（aesthetics）と厳密さ（precision）は直交する別の因子に分かれた（math-standards「正しさと美しさを区別する」）。依頼の言葉は「数学の美しさは芸術だが、数学そのものを芸術にしてはいけない」である。Math の規則を、正しさの規則 $Q_{\mathrm{corr}}$ と美しさの規則 $Q_{\mathrm{aes}} \cap Q_{\text{Math}}$ に分割する。

$Q_{\mathrm{aes}}$ の判定者は、review.md「成熟度で変わる判定者」の式で決定される（決定 41）。この式では、最終成果物で人間が違反と判定すると、所見は不適合になり、$\mathrm{submit}(\delta)$ は偽になる。決定 58 で、Math の美しさの評定は、決定 41 の形のままにした。質問 40 の選択肢 A と B は、次の二つの形である。選択肢 C は、Math に美しさの規則を置かない。

```math
\text{決定 41 の形：}\ \ \eta(q, \delta) \text{ は review.md の式}, \qquad
\text{所見の形：}\ \ q \in Q_{\mathrm{aes}} \cap Q_{\text{Math}} \Rightarrow \chi(f_q) = \text{懸念事項}
```



正しさの規則の判定者は、次のとおりである。

- 形式の証明：math-standards「LLM の証明と計算の誤り」の $\mathrm{accept}(t)$ の式で、$\eta = P$ である。$\mathrm{stmt}^{*}$ は人間が承認する。
- 自然言語の証明：LLM の採点者は、得点を人の採点の最大 22 倍にした（同上）。この測定の結果は、エディターでは判定できない十分な理由 $\mathrm{why}_H(q)$ の候補である（決定 75）。ただし、決定 59 で、全ての定理に形式の証明が必要になった。そのため、Math の規則の表（[docs/waiso/rules/math/](../../waiso/rules/math/README.md)）は、自然言語の証明の正しさを判定する規則を有しない。

形式の証明がない定理の判定の値は、決定 59 で違反になった（質問 41）。そのため、全ての定理に、形式の証明と、人間が承認した $\mathrm{stmt}^{*}$ が必要である。

## 英語の用語と Language Confusion

3 個目の依頼は、ISO の規格が使用する英語の用語を、無理に和訳しなくてよいとした（[requirements.md](../requirements.md)「3 個目の依頼で変わった方針」）。英語を使用するときは、Language Confusion を起こさないようにする。docs-standards「英語の用語と Language Confusion」の検査 $\psi_{\mathrm{LC}}$ は、$W_{\mathrm{LC}}(\delta) = \emptyset$ を求める。決定 60 で、ユーザーは、質問 42 が挙げた $G$ の内容の三つの候補のどれも選択しなかった。三つの候補は、次のとおりである。

```math
G_{\mathrm{ISO}} = \bigcup_{s \in \mathcal{S}_d,\ s \text{ は ISO}} \mathrm{terms}(s), \qquad
G_{\mathrm{T}} = \varnothing \ \ (\text{英語は和訳の後に括弧で添える}), \qquad
G_{\mathrm{W}} = \{\, t : t \text{ をライターが追加し、人間が承認した} \,\}
```

$\mathrm{terms}(s)$ は、規格 $s$ の用語と定義の箇条の見出し語である（仮説）。LCB は、大文字を先頭に有する語を語の判定から外した。$\psi_{\mathrm{LC}}$ も、大文字を先頭に有する語と頭字語を計数しない。

決定 60 により、ISO の英語の用語は、基本は英語のまま記載する。用語の集合 $G$ を選択する仕組みと、用語ごとの承認は作成しない。$W_{\mathrm{LC}}$ は用語集 $G$ を前提にした語の単位の判定なので、Docs のプロファイルは、この判定を使用しない。代わりに、行の単位で言語を判定する（[../documentation/checks.md](../documentation/checks.md)）。

Language Confusion は、独立した言語の指示と例示で減った（docs-standards「英語の用語と Language Confusion」）。

- 言語の指定をプロンプトの中に埋め込むと、Command R の LPR は 69 % であった。独立した指示では約 85 % であった。
- Command R Base に 5 個の例を示すと、単言語の LPR は 86.2 % から 99.0 % に上がった。

そこで、ライターのコンテクスト $C_a$ に、言語の指示を独立した段落として置き、英語のまま記載する用語を使用した例文を添える（仮説）。$C_a$ の式は、../generalization.md「コンテクストの組立て」にある。Docs のプロファイルは、決定 60 で $W_{\mathrm{LC}}$ の判定を使わなくなった。そのため、和文の技術ドキュメントで $W_{\mathrm{LC}}(\delta)$ が誤って計数する語の割合は測定しない。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-28 | 最初の版 |
| 2026-11-28 | 和語の言い換えを、「追加する」「適用する」「該当する」「修正」「最大値」「内容」などの分野の標準の用語に修正した。決定 57 に従い、附属書 H の「大半」の数と $i_{\max}$ を、仮説の値から成果物が記載する値に変えた。1 ファイルに一つの主題を記載するため、ISO 以外の発行元の資料の許諾の節を generalization-docs-management-math.md に移し、標題と範囲を変えた。参照するドキュメントの表と、記号と略語の表に、本文が引くファイルと TPL を追加した。質問 38〜42 の節に、決定 56〜60 で決定された点を記載した |
| 2026-11-28 | 「英語の用語と Language Confusion」の最後の文を、決定 60 に合わせた。Docs は $W_{\mathrm{LC}}$ の判定を使用しないので、$W_{\mathrm{LC}}(\delta)$ が誤って計数する語の割合は測定しない |
| 2026-11-28 | management-standards.md の用語に合わせて、「論理の欠落」「垂直のトレーサビリティー」「チェックリスト」に修正した。選択しなかった所見の形の細目の文を除いた |
