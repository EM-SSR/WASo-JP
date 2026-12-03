# WAISO-Auth の部分の構成の定式化

## 範囲

このファイルは、WAISO-Auth の 10 個の部分の構成について、次のものを規定する。記号は [README.md](README.md) の表による。

- 依存の木と、部分のソースとドキュメントの場所
- 各部分がほかの部分に提供するデータと関数の型
- プロファイルの祖先と、型の制約
- 成果物の型と、適用する規則
- 部分を読み込む順序
- ツールを置く部分
- ほかのファイルへの変更

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [README.md](README.md) | 記号の表 |
| [decisions.md](../decisions.md) | 決定 13、24、38、53、54 |
| [profiles/generalization-docs-management-math.md](../profiles/generalization-docs-management-math.md) | Docs、MG、Math を追加するときの、型の分離とプロファイルの間の依存 |
| [documentation/formalization.md](../documentation/formalization.md) | $Y_{\text{Docs}}$ と、既にある成果物の type |
| [generalization.md](../generalization.md)、[profiles/generalization.md](../profiles/generalization.md) | auth が提供する $\mathsf{A}$、プロファイルの間の依存 |
| [review.md](review.md) | 成熟度で変わる判定者 |
| [cad/formalization.md](../cad/formalization.md) | STEP のファイルの型 |

## 依存の木と部分の場所

部分は 10 個で、依存は木である（決定 13）。$(a, b) \in E$ は、$a$ が $b$ の関数とデータを使用することを表す。

```math
\mathcal{P} = \{\mathrm{waiso},\ \mathrm{auth}\} \cup \mathcal{P}_\Pi, \qquad
\mathcal{P}_\Pi = \{\mathrm{docs},\ \mathrm{pcb},\ \mathrm{cad},\ \mathrm{design},\ \mathrm{software},\ \mathrm{neuralware},\ \mathrm{management},\ \mathrm{math}\}
```

```math
E = \{(\mathrm{auth}, \mathrm{waiso}),\ (\mathrm{docs}, \mathrm{auth}),\ (\mathrm{neuralware}, \mathrm{software}),\ (\mathrm{math}, \mathrm{software})\} \cup \{\, (a,\ \mathrm{docs}) : a \in \{\mathrm{pcb},\ \mathrm{cad},\ \mathrm{design},\ \mathrm{software},\ \mathrm{management}\} \,\}
```

辺の根拠は、次のとおりである。

- pcb、cad、design、software、management は、docs に依存する（決定 53）。
- neuralware は software に依存する（決定 38）。
- math は software に依存する（決定 54）。
- docs は auth に依存する（決定 53）。

waiso を除く全ての部分は、親をちょうど一つ有する（[profiles/generalization-docs-management-math.md](../profiles/generalization-docs-management-math.md)「プロファイルの間の依存」）。

```math
\forall a \in \mathcal{P} \setminus \{\mathrm{waiso}\} :\ \bigl\lvert \{\, b : (a, b) \in E \,\} \bigr\rvert = 1
```

部分 $a$ のコードが読み込む部分 $b$ は、$(a, b) \in E^{+}$（推移閉包）を満たす。全てのプロファイルの部分は、$E^{+}$ を通して auth と waiso も読み込む。auth は、organize（WASo-organize-harness）の工程のモデルも使用する。

$\mathcal{P}_\Pi$ はプロファイルの部分の集合である。プロファイルの部分 $a, b \in \mathcal{P}_\Pi$ のうち、$(a, b) \in E^{+}$ を満たす対は、次の 9 個である。ほかの対では、$a$ と $b$ は互いを読み込まない。

```math
\{\, (a,\ \mathrm{docs}) : a \in \mathcal{P}_\Pi \setminus \{\mathrm{docs}\} \,\} \cup \{(\mathrm{neuralware},\ \mathrm{software}),\ (\mathrm{math},\ \mathrm{software})\}
```

部分のソースは、src/WAISO-harness の下に置く Python のパッケージである（決定 24）。部分 $a$ のパッケージのディレクトリーを src($a$) と記載する。

| 部分 $a$ | src($a$) | ドキュメント | NAME($a$) | prof($a$) |
|---|---|---|---|---|
| waiso | src/WAISO-harness/waiso | docs/waiso | waiso | なし |
| auth | src/WAISO-harness/waiso_auth | docs/waiso-auth | waiso-auth | なし |
| docs | src/WAISO-harness/waiso_for_docs | docs/waiso-auth/documentation | waiso-for-docs | Docs |
| pcb | src/WAISO-harness/waiso_for_pcb | docs/waiso-auth/pcb | waiso-for-pcb | PCB |
| cad | src/WAISO-harness/waiso_for_cad | docs/waiso-auth/cad | waiso-for-cad | CAD |
| design | src/WAISO-harness/waiso_for_design | docs/waiso-auth/design | waiso-for-design | Design |
| software | src/WAISO-harness/waiso_for_software | docs/waiso-auth/software | waiso-for-software | SW |
| neuralware | src/WAISO-harness/waiso_for_neuralware | docs/waiso-auth/neuralware | waiso-for-neuralware | NW |
| management | src/WAISO-harness/waiso_for_management | docs/waiso-auth/management | waiso-for-management | MG |
| math | src/WAISO-harness/waiso_for_math | docs/waiso-auth/math | waiso-for-math | Math |

NAME($a$) は、API（Application Programming Interface。アプリケーションプログラミングインターフェース）のパスと、管理 GUI（グラフィカルユーザーインターフェース）で使用する部分の名前である。prof($a$) は、プロファイルの部分 $a$ の分野である。docs、management、math の 3 個のパッケージは、まだない（「ほかのファイルへの変更」）。

## waiso が提供するデータと規則の表の行

```math
D = (\mathcal{S},\ T,\ V,\ Q^{\circ},\ M), \qquad
s = (\mathit{id},\ \mathit{edition},\ \mathit{publisher},\ \mathit{jis},\ \omega_{\mathrm{jis}},\ \pi(s))
```

$\mathcal{S} = \mathcal{S}_0 \cup \bigcup_{d \in \mathcal{D}} \mathcal{S}'_d$ である。規則の表の行 $q^{\circ}$ は、WAISO の規則の列に 4 列（$\eta^{\circ}$、$d$、$\mathrm{maj}$、$n_q$）を追加した組である。状態 $\sigma_q$ は auth が有する。

```math
q^{\circ} = \bigl(\mathit{id},\ s,\ c,\ \ell,\ r,\ y,\ \mathit{check},\ \mathrm{text}(q),\ \theta_q,\ \eta^{\circ}(q),\ d(q),\ \mathrm{maj}(q),\ n_q\bigr)
```

$\eta^{\circ}(q)$ は、規則の表で判定者の列に記載する値である。値は、次のどれかである。

- P：プログラム
- L：LLM（大規模言語モデル）のエディター
- H：人間
- LH：成熟度で変わる判定者。意味は、[review.md](review.md)「成熟度で変わる判定者」にある

「分野」の列の値 $d(q)$ は、0 か、「依存の木と部分の場所」の節の表にある prof($a$) の値である。0 は、全ての分野で共有する規則を表す。

全ての分野の規則の表を、docs/waiso/rules/ に置く。規則の表は waiso が有する規格のデータである（決定 13）。

## auth が提供する関数と型

auth は、[generalization.md](../generalization.md) の $\mathsf{A}$ を、次の関数と型で出力する。

| 名前 | 内容 |
|---|---|
| $\sigma_q$、decide | 規則の状態 $\sigma_q$ と、人間が規則を承認する関数 decide。どちらも WAISO の決定 11 による |
| $\mathrm{Auth}$、$f$、$z$、$\chi$ | 審査 $(\Pi_d,\ \delta) \mapsto \mathcal{F}(\delta)$ と、所見の型 |
| $\mathrm{act}$、$\mathrm{submit}$、$\mathrm{pass}_d$ | 所見の扱い、提出の条件、レビューを通る条件 |
| register | $\Pi_d$ を auth と organize に登録する |
| $K_0$、$H_{\mathrm{ap}}$ の型 | titleblock、doctype、requirement の検査（決定 13）と、取り消せない操作の承認 |

## プロファイルが出力するデータ

```math
\Pi_d = (d,\ \mathrm{Fmt}_d,\ Y_d,\ K'_d,\ \Phi_d,\ \Delta_d,\ \Theta^{0}_d), \qquad
K'_d(\mathit{name}) : (\mathit{path},\ \theta) \mapsto (\mathit{kind},\ \mathit{location},\ \mathit{value},\ \mathit{message})^{*}
```

この組は、プロファイルのパッケージが出力するデータである。$\Theta^{0}_d$ は $\theta_q$ の既定の値である。既定の値は規則の表に写す。検査は、人間が承認した後の値を使用する（WAISO の決定 11）。

## プロファイルの祖先と型の制約

プロファイルの部分 $a \in \mathcal{P}_\Pi$ の分野 $\mathrm{prof}(a)$ は、「依存の木と部分の場所」の節の表にある。プロファイルの依存の辺 $E_\Pi$ は、$E$ のうちプロファイルの部分の間の辺である。分野 $d$ の祖先 $\mathrm{anc}(d)$ は、$E_\Pi$ の推移閉包でたどれる分野である（[profiles/generalization.md](../profiles/generalization.md)「プロファイルの間の依存」）。

```math
E_\Pi = \{\, (\mathrm{prof}(a),\ \mathrm{prof}(b)) : (a, b) \in E,\ a, b \in \mathcal{P}_\Pi \,\} = \{(\text{NW},\ \text{SW}),\ (\text{Math},\ \text{SW})\} \cup \{\, (d,\ \text{Docs}) : d \in \{\text{PCB},\ \text{CAD},\ \text{Design},\ \text{SW},\ \text{MG}\} \,\}
```

```math
\mathrm{anc}(d) = \{\, d' : (d, d') \in E_\Pi^{+} \,\}, \qquad \mathrm{anc}^{*}(d) = \mathrm{anc}(d) \cup \{d\}
```

祖先は、次のとおりである。

| 分野 $d$ | $\mathrm{anc}(d)$ |
|---|---|
| Docs | $\emptyset$ |
| PCB、CAD、Design、SW、MG | $\{\text{Docs}\}$ |
| NW、Math | $\{\text{SW},\ \text{Docs}\}$ |

全ての分野で共有する規則の分野 $0$ には、$\mathrm{anc}^{*}(0) = \emptyset$ とする。分野 $d$ の審査が使用する検査 $K_d$ と規則 $Q_d$ は、全ての分野で共有する検査と規則に、$d$ とその祖先のプロファイルの検査と規則を合わせた和である。型の和 $Y^{*}_d$ は、$d$ とその祖先のプロファイルの型の和で、$Y_0$ を含まない。$T_d$ と $M_d$ は、waiso の $D$ から作成する。

```math
K_d = K_0 \cup \bigcup_{d' \in \mathrm{anc}^{*}(d)} K'_{d'}, \qquad
Y^{*}_d = \bigcup_{d' \in \mathrm{anc}^{*}(d)} Y_{d'}, \qquad
Q_d = \{\, q \in Q^{\circ} : d(q) \in \{0\} \cup \mathrm{anc}^{*}(d) \,\}
```

例えば、$Y^{*}_{\text{NW}} = Y_{\text{NW}} \cup Y_{\text{SW}} \cup Y_{\text{Docs}}$ で、$Y^{*}_{\text{PCB}} = Y_{\text{PCB}} \cup Y_{\text{Docs}}$ である。$Y_0 = \{\text{ドキュメント},\ \text{要求仕様}\}$ は、全ての分野の型である。$Y_{\text{Docs}}$ は、15289 の 7 個の一般の型と、記録の型からなる（[documentation/formalization.md](../documentation/formalization.md)「成果物の形式」）。プロファイルと規則の表は、次の三つを満たす。

```math
d \ne d' \Rightarrow Y_d \cap Y_{d'} = \emptyset \ \ (d, d' \in \mathcal{D} \cup \{0\}), \qquad
r(q) = S \Rightarrow \mathit{check}(q) \in \mathrm{dom}(K_{d(q)}), \qquad
d(q) \ne 0 \Rightarrow y(q) \subseteq Y^{*}_{d(q)}
```

$\mathrm{anc}^{*}(0) = \emptyset$ なので、$d(q) = 0$ の規則の検査は $K_0$ の検査である。三つ目の式によって、NW の規則は、SW と Docs の型の成果物にも適用できる。

## 成果物の型と、適用する規則

### 型の決定の方法

成果物のファイル $\delta$ の型 $\mathrm{type}(\delta)$ は、型の集合である。$\mathrm{type}(\delta)$ は、ある分野 $d$ とその祖先の型と、$Y_0$ の和に含まれる。

```math
\exists d \in \mathcal{D} :\ \mathrm{type}(\delta) \subseteq Y^{*}_d \cup Y_0
```

$\mathrm{type}(\delta)$ は、拡張子で決定する。qmd は、Quarto のドキュメントのファイルである。qmd では、YAML で記載したファイルの先頭の欄（YAML のヘッダー）にある type の値で決定する。type の値には、複数の型を「、」で区切って記載できる。ほかの分野の qmd と markdown のドキュメントは、type に、分野の型と 15289 の型の両方を記載する（決定 53）。例えば、Software の開発計画の type の値は「開発計画、計画」である。型を追加する行の範囲は、[documentation/formalization.md](../documentation/formalization.md)「既にある成果物の type」にある。

STEP（製品データの交換の規格 ISO 10303）のファイルでは、ヘッダーの FILE_SCHEMA の値と、保存したビューの有無で決定する。型が 2 個以上になるファイルは、次の 2 種類である（[cad/formalization.md](../cad/formalization.md)「成果物の形式」）。

- type に複数の型を記載した qmd か markdown のファイル
- 保存したビューを有する AP242（ISO 10303 の応用規格 242）の STEP のファイル

### 成果物の分野

成果物の分野 $d(\delta)$ は、次の順に決定する。$d_{\mathrm{yaml}}(\delta)$ は qmd の YAML のヘッダーにある domain の値、$d_{\Pi}$ は審査 $\mathrm{Auth}(\Pi_d, \delta)$ に指定したプロファイルの分野 $d$ である。$d_{\mathrm{type}}(\delta)$ は、$\delta$ の型を有する分野のうち、ほかのどの分野の祖先にも該当しない分野である。

```math
d_{\mathrm{type}}(\delta) = \text{次を満たす } d :\ \mathrm{type}(\delta) \cap Y_d \ne \emptyset \ \land\ \forall d' \ne d :\ \bigl(\mathrm{type}(\delta) \cap Y_{d'} \ne \emptyset \Rightarrow d' \in \mathrm{anc}(d)\bigr)
```

$\mathrm{type}(\delta) \not\subseteq Y_0$ のとき、$d_{\mathrm{type}}(\delta)$ は一つに決定される。型の条件を満たす分野 $d$ について、$\delta$ の型を有する分野は $\mathrm{anc}^{*}(d)$ に入る。依存は木なので、$\mathrm{anc}^{*}(d)$ の分野は、根の Docs から $d$ への 1 本の道に並ぶ。$d_{\mathrm{type}}(\delta)$ は、その道で最も根から遠い分野である。

```math
\mathrm{ok}(d, \delta) \iff \mathrm{type}(\delta) \subseteq Y^{*}_d \cup Y_0, \qquad
d(\delta) = \begin{cases}
d_{\mathrm{yaml}}(\delta) & d_{\mathrm{yaml}}(\delta) \text{ がある} \land \mathrm{ok}(d_{\mathrm{yaml}}(\delta), \delta) \\
d_{\Pi} & d_{\Pi} \text{ がある} \land \mathrm{ok}(d_{\Pi}, \delta) \\
d_{\mathrm{type}}(\delta) & \mathrm{type}(\delta) \not\subseteq Y_0 \\
0 & \text{それ以外}
\end{cases}
```

例えば、次のように決定される。

- type が「開発計画、計画」の qmd では、開発計画は $Y_{\text{SW}}$ の型で、計画は $Y_{\text{Docs}}$ の型である。$\text{Docs} \in \mathrm{anc}(\text{SW})$ なので、$d_{\mathrm{type}}(\delta) = \text{SW}$ になる。
- neuralware のプロファイルで Python のソースを審査するとき、ソースの型は SW の型である。それでも、$d_{\Pi} = \text{NW}$ で $\mathrm{ok}(\text{NW}, \delta)$ が成り立つので、$d(\delta) = \text{NW}$ である。
- PCB のプロファイルで、type が「ドキュメント、計画」の開発の計画を審査するとき、$\mathrm{ok}(\text{PCB}, \delta)$ が成り立つ。そのため、$d(\delta) = \text{PCB}$ である。

### 適用する規則

適用する規則は、型が $\delta$ に合い、人間が承認した規則である。そのうち、分野が $0$ の規則、$d(\delta)$ の規則、$d(\delta)$ の祖先の規則を適用する。

```math
Q(\delta) = \{\, q : y(q) \cap \mathrm{type}(\delta) \ne \emptyset,\ d(q) \in \{0\} \cup \mathrm{anc}^{*}(d(\delta)),\ \sigma_q = \text{承認} \,\}
```

$\text{Docs} \in \mathrm{anc}^{*}(d(\delta))$ が、$d(\delta) \ne 0$ の全ての成果物で成り立つ。そのため、Docs の規則は、type に $Y_{\text{Docs}}$ の型を有する全ての分野の成果物に適用される。規則の対象 $y(q)$ は、型の集合である。規則の表の「対象」の列に、型を「、」で列挙して記載する。例えば、図面の表し方の規則は、2D 図面の 3 形式（PDF、DXF、AP242）に適用する。

## 読み込みの順序

society/plugins.py の HARNESSES の列では、依存される部分が先に来る。$\mathrm{idx}(a)$ は、部分 $a$ のこの列での位置である。$\mathrm{TOOLS}(a)$ は、部分 $a$ が登録するツールの名前の集合である。次の式の 1 個目は、依存される部分が先に来ることを表す。2 個目は、二つの部分が同じ名前のツールを登録しないことを表す。

```math
\forall (a, b) \in E \cup \{(\mathrm{auth},\ \mathrm{organize})\} :\ \mathrm{idx}(b) < \mathrm{idx}(a), \qquad
a \ne b \Rightarrow \mathrm{TOOLS}(a) \cap \mathrm{TOOLS}(b) = \emptyset
```

列は、次の順である。

| idx | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 | 9 | 10 | 11 |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 部分 | organize | waiso | auth | docs | pcb | cad | design | software | neuralware | management | math |

この列は、$E$ の全ての辺で $\mathrm{idx}(b) < \mathrm{idx}(a)$ を満たす。$\mathrm{idx}(\mathrm{auth}) = 3 < \mathrm{idx}(\mathrm{docs}) = 4$ である。docs は、ほかの全てのプロファイルより先に来る。$\mathrm{idx}(\mathrm{software}) = 8$ は、$\mathrm{idx}(\mathrm{neuralware}) = 9$ と $\mathrm{idx}(\mathrm{math}) = 11$ より小さい。init(store) も、同じ順に呼ぶ。そのため、プロファイルが register を呼ぶ前に、auth と docs の init が済む。neuralware と math が register を呼ぶ前に、software の init も済む。API のパスは、/api/NAME($a$)/ を先頭に有する。NAME($a$) は、「依存の木と部分の場所」の節の表にある。

## ツールを置く部分

ツールの名前は、WAISO のツールの名前と同じである。waiso に置くツールは、waiso_standards である。auth に置くツールは、waiso_rules、waiso_check、waiso_request の 3 個である。waiso_rules は、auth が有する規則の状態 $\sigma_q$ を参照する。waiso_rules を waiso に置くと、waiso が auth を読み込む。この読み込みは、「依存の木と部分の場所」の節の $E^{+}$ の向きと逆である。そのため、waiso_rules を auth に置く。

## ほかのファイルへの変更

このファイルの式に合わせて、次のコードを変える予定である。このファイルを記載した時点では、コードは変えていない。

| ファイル | 変更 |
|---|---|
| society/plugins.py | HARNESSES の列に docs、management、math を追加し、「読み込みの順序」の節の 11 個の順にする |
| src/WAISO-harness/waiso_for_docs、waiso_for_management、waiso_for_math | パッケージを作成する。各パッケージは $\Pi_d$ を出力し、init で register を呼ぶ |
| src/WAISO-harness/waiso_for_pcb、waiso_for_cad、waiso_for_design、waiso_for_software | 親を auth から docs に変える。$\mathrm{anc}$ と $Y^{*}_d$ に Docs を追加する |
| src/WAISO-harness/waiso_auth | $d_{\mathrm{type}}(\delta)$ と型の条件を、「成果物の型と、適用する規則」の節の式にする。規則の表の分野の列に、Docs、MG、Math を許す |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 記録なし | 最初の版。日付ごとの変更の記録はない |
| 2026-11-28 | 決定 53、54 に合わせ、次のものを変えた。<br>・docs、management、math の部分と辺<br>・祖先<br>・型の条件と $d_{\mathrm{type}}(\delta)$<br>・読み込みの順序<br>コードの変更の予定を「ほかのファイルへの変更」に記載した。範囲、参照するドキュメント、変更の履歴の節を追加した |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 記録なし | 最初の版。日付ごとの変更の記録はない |
| 2026-11-28 | 決定 53、54 に合わせ、docs、management、math の部分と辺、祖先、型の条件、$d_{\mathrm{type}}(\delta)$、読み込みの順序を変えた。コードの変更の予定を「ほかのファイルへの変更」に書いた。範囲、参照するドキュメント、変更の履歴の節を追加した |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 記録なし | 最初の版。日付ごとの変更の記録はない |
| 2026-11-28 | 決定 53、54 に合わせ、docs、management、math の部分と辺、祖先、型の条件、$d_{\mathrm{type}}(\delta)$、読み込みの順序を変えた。コードの変更の予定を「ほかのファイルへの変更」に書いた。範囲、参照するドキュメント、変更の履歴の節を追加した |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 記録なし | 最初の版。日付ごとの変更の記録はない |
| 2026-11-28 | 決定 53、54 に合わせ、docs、management、math の部分と辺、祖先、型の条件、$d_{\mathrm{type}}(\delta)$、読み込みの順序を変えた。コードの変更の予定を「ほかのファイルへの変更」に書いた。範囲、参照するドキュメント、変更の履歴の節を追加した |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 記録なし | 最初の版。日付ごとの変更の記録はない |
| 2026-11-28 | 決定 53、54 に合わせ、docs、management、math の部分と辺、祖先、型の条件、$d_{\mathrm{type}}(\delta)$、読み込みの順序を変えた。コードの変更の予定を「ほかのファイルへの変更」に書いた。範囲、参照するドキュメント、変更の履歴の節を追加した |
