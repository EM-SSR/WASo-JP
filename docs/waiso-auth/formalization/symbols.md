# formalization の定式化に共通の記号と略語

## 範囲

このファイルは、formalization/ と分野のディレクトリーの定式化が共通に使う記号と略語を規定する。ファイルの一覧は [README.md](README.md) にある。

## 参照するドキュメント

このファイルにない記号と略語は、次のドキュメントの「記号と略語」の表による。

| ドキュメント | 内容 |
|---|---|
| [../generalization.md](../generalization.md) | WAISO-Auth の要件の一般化の記号と略語 |
| [../profiles/generalization.md](../profiles/generalization.md) | Design、SW、NW のプロファイルの記号と略語 |
| [../profiles/generalization-docs-management-math.md](../profiles/generalization-docs-management-math.md) | Docs、MG、Math のプロファイルの記号と略語 |

## 記号と略語

FDA 2016 は、米国食品医薬品局（FDA）が 2016 年に出した、医療機器の計算モデルについてのガイダンスである。FDA 2023 は、FDA が 2023 年に出した、同じ主題のガイダンスである。2016 年のガイダンスは報告書の記録を、2023 年のガイダンスは計算モデルの信頼性の評価を扱う。PMI（製品製造情報。Product and Manufacturing Information）は、3D モデルに付けた寸法や公差などの情報である。判定者の値は、次のとおりである。

- P：プログラム
- L：LLM（大規模言語モデル）のエディター
- H：人間

LH は、成果物の成熟度で L と H を切り替える規則の印である。

ここで追加する記号は、次のとおりである。

| 記号 | 意味 |
|---|---|
| $\mathcal{P}$、$E$ | 部分の集合と、依存の辺の集合 |
| $\mathcal{P}_\Pi$、$\mathrm{prof}(a)$ | プロファイルの部分の集合と、プロファイルの部分 $a$ の分野 |
| $E_\Pi$ | プロファイルの依存の辺の集合。$E$ のうちプロファイルの部分の間の辺を、分野の対に写したもの |
| $\mathrm{anc}(d)$、$\mathrm{anc}^{*}(d)$ | 分野 $d$ の祖先の分野の集合と、それに $d$ を追加した集合。ただし、全ての分野で共有する規則の分野 0 では、$\mathrm{anc}^{*}(0) = \emptyset$ と規定する |
| $K_d$、$Q_d$ | 全ての分野で共有する検査と規則に、分野 $d$ とその祖先の検査と規則を追加した和 |
| $Y^{*}_d$ | 分野 $d$ とその祖先の型の和。$Y_0$ を含まない |
| $d(q)$ | 規則 $q$ の分野。$0$ は全ての分野で共有する規則 |
| $d(\delta)$、$\mathrm{ok}(d, \delta)$ | 成果物 $\delta$ の分野と、$\delta$ の型が分野 $d$ とその祖先の型に収まる条件 |
| $d_{\mathrm{type}}(\delta)$ | $\delta$ の型を持つ分野のうち、ほかのどの分野の祖先にも該当しない分野 |
| $x(\delta, k)$ | 成果物 $\delta$ をレビュー $k$ で除外にする印。マネジメントのプロファイル（MG）以外の分野では常に 0 |
| $Y_d$ | 分野 $d$ の成果物の型の集合。型は規則の対象 $y$ の値である |
| $\mathrm{type}(\delta)$ | 成果物のファイル $\delta$ の型の集合 |
| $\eta^{\circ}(q)$、$\eta(q, \delta)$ | 規則の表で判定者の列に書く値（P、L、H、LH）と、成果物 $\delta$ を判定するときの判定者 |
| $Q_{\mathrm{aes}}$ | 美しさ、分かりやすさ、色の調和の規則の集合。判定者の列が LH の規則 |
| $\bar\mu(\delta)$、$\mathrm{fin}(\delta)$ | 成果物 $\delta$ の目標の成熟度と、$\delta$ が最終成果物である条件 |
| $k^{*}_d$ | 分野 $d$ で、今の工程を完了するレビュー |
| $z^{H}_q(\delta)$ | 人間が管理 GUI で規則 $q$ と $H(\delta)$ の組に決定した判定の値 |
| $\mathrm{hum}(\delta)$ | 最終成果物で、$Q_{\mathrm{aes}}$ の規則の全てに人間の判定がある条件 |
| $Q^{\varnothing}$ | 成果物がしきい値を書く規則の集合。パラメーターの threshold が artifact の規則 |
| $\theta_q(\delta)$、$t_\theta(\delta)$ | 成果物 $\delta$ が書いたしきい値と、それを書いた日付 |
| $v_q(\delta)$、$\hat v_q(\delta)$ | 成果物 $\delta$ が書いた値と、記録から検査が計算した値 |
| $\mathrm{rec}_q(\delta)$、$t_{\mathrm{eval}}(\delta)$ | 予測と判定を記録したファイルの列と、評価の記録の最初の日付 |
| $\bowtie_q$、$\epsilon_q$ | $\hat v_q(\delta)$ がしきい値を満たす向き（$\le$ か $\ge$）と、$v_q$ と $\hat v_q$ の差の許容幅 |
| $\mathrm{lack}_q(\delta)$ | $Q^{\varnothing}$ の規則で、判定に必要な欄か記録がない条件 |
| $\mathrm{maj}(q)$、$n_q$ | 重大の印と、軽微な不適合を重大に上げる件数 |
| $\nu(\delta, k)$、$\hat\nu(\delta)$ | 解析の報告書がレビュー $k$ までに完了する FDA 2023 の手順の番号と、完了した番号 |
| $\mathrm{Ann}(\delta)$ | 成果物 $\delta$ の注記の多重集合。要素は（PMI の型、値の文字列）の組である |
| $M(\delta)$ | 成果物 $\delta$ を出力した FreeCAD のドキュメント（.FCStd） |

レビューの略語（SRR、PDR、CDR、QR、AR、ORR）は、[docs/waiso/formalization.md](../../waiso/formalization.md) の表にある。成熟度の値（Initial、Preliminary、Baseline、Updated、Final）は、[docs/organize/formalization.md](../../organize/formalization.md)「工程のモデル」による。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-28 | 最初の版。1 ファイルに一つの主題を書くため、README.md の「記号と略語」の節をこのファイルに移した。記号の意味は変えていない |
