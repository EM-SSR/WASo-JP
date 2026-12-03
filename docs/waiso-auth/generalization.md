# WAISO-Auth の要件の一般化

このドキュメントは、WAISO-Auth（以下 Auth）の要件（[requirements.md](requirements.md)）を、分野 $d$ を引数にした一つの問題にまとめる。材料は [survey/](survey/README.md) の 5 本の調査である。記号は WAISO の一般化（[generalization.md](../waiso/generalization.md)）と定式化（[formalization.md](../waiso/formalization.md)）による。プリント基板（PCB）と機械（CAD）は、同じ式に与える二つの入力である。出典は「調査の名前「節の名前」」の形で示す。調査にない主張は、文の後に「（仮説）」を付ける。「決定 N」は、ユーザーの決定（[decisions.md](decisions.md)）の番号である。

## 記号と略語

同じ文字が別の意味を有するので、次のように付け替えた。ほかの記号は WAISO の定式化のままである。

| 記号 | 意味 | 元の記号 |
|---|---|---|
| $d$ | 分野 | WAISO の一般化の $d$（仕様）は $\mathit{spec}$ にした |
| $\psi_q$ | テストの述語 | cad-model-checking の $\varphi_q$ |
| $z_q(\delta) \in \mathcal{Z}$ | 判定の値 | compliance-checking の $y_q(\delta) \in L$ |
| $\mathrm{desc}$、$\mathrm{ev}$、$\chi$、$\mathcal{X}$ | 記述、証拠、分類、分類の集合 | conformity-assessment の $s$、$e$、$c$、$C$ |
| $G_{\mathrm{eval}}$、$G_{\mathrm{rev}}$、$G_{\mathrm{dec}}$ | 評価、レビュー、決定の担当者の集合 | conformity-assessment の $P_{\mathrm{eval}}$、$P_{\mathrm{review}}$、$P_{\mathrm{decide}}$ |
| $\mathrm{cls}(q)$ | 判定が必要とするデータの複雑さを表すクラス（1〜4） | compliance-checking のクラス |
| $\pi(s)$ | 規格 $s$ の内容を LLM に使用する許諾の状態 | 追加した |

| 略語 | 元の用語 |
|---|---|
| 17065 ほか | ISO/IEC 17000、17020、17021-1、17050-1、17065、17067 |
| PCB、CAD、CAE | Printed Circuit Board、Computer-Aided Design、Computer-Aided Engineering |
| LLM | 大規模言語モデル |
| ISO、IEC、IEEE | 国際標準化機構、国際電気標準会議、米国電気電子学会 |
| JIS、JISC、ASME | 日本産業規格、日本産業標準調査会、米国機械学会 |
| BIM | Building Information Modeling（属性を有する建物の 3D モデル） |
| ERC、DRC | 電気的な規則のテスト、設計規則のテスト |
| ECSS | 欧州宇宙標準化協力機構 |
| STEP、AP242 | ISO 10303、応用規格の 242 |
| CAx-IF | STEP の実装を相互に試験する団体（CAx Implementor Forum） |
| GCI | Grid Convergence Index（格子の収束の指標） |
| GPS | Geometrical Product Specifications（製品の幾何特性仕様） |
| OBP | ISO の Online Browsing Platform |
| OCCT、SFA | Open CASCADE Technology、NIST（米国国立標準技術研究所）の STEP File Analyzer |
| OSCAL | NIST の Open Security Controls Assessment Language |
| PMI | 3D モデルの寸法、公差、注記（Product and Manufacturing Information） |
| V&V | Verification and Validation（検証と妥当性確認） |

## 一般化した問題

Auth は、分野 $d$ の規格の集合 $\mathcal{S}_d$ と、成果物の形式の集合 $\mathrm{Fmt}_d$ を入力にして、審査のプロファイル $\Pi_d$ を作成する。$K_d$ はテストの実装で、規則 $q$ に、$q$ を判定するプログラムかツールの呼出しを対応させる。

```math
\Pi_d = \Pi(\mathcal{S}_d,\ \mathrm{Fmt}_d) = (T_d,\ Q_d,\ \Phi_d,\ \Delta_d,\ M_d,\ K_d)
```

成果物の形式は次のとおりである。

- $\mathrm{Fmt}_{\text{PCB}}$：KiCad のファイル、qmd（Quarto のマークダウン）
- $\mathrm{Fmt}_{\text{CAD}}$：[cad/formalization.md](cad/formalization.md)「成果物の形式」の表の形式（決定 7、16、28）

適合性評価は、機能を次の式の順に適用する（conformity-assessment「適合性評価の機能」）。Auth は、選択、確定、レビューを提出の前にする。決定と証明は、提出の後に認証官がする。

```math
\mathrm{CA}(\delta,\ Q_d) = \mathrm{attest} \circ \mathrm{decide} \circ \underbrace{\mathrm{review} \circ \mathrm{determine} \circ \mathrm{select}}_{\mathrm{Auth}_{\Pi_d}}\,(\delta,\ Q_d)
```

審査 $\mathrm{Auth}_{\Pi_d}$ は、成果物 $\delta \in \Delta_d$ を入力にして、所見の集合 $\mathcal{F}(\delta)$ を返す。

```math
\begin{aligned}
Q_d(\delta) &= \{\, q \in Q_d : y(q) \cap \mathrm{type}(\delta) \ne \emptyset,\ \sigma_q = \text{承認} \,\} \\
\mathcal{F}_0(\delta) &= \{\, f_q : q \in Q_d(\delta),\ z_q(\delta) \in \{\text{違反},\ \text{情報不足},\ \text{人の確認}\} \,\} \\
\mathcal{F}(\delta) &= \mathcal{F}_0(\delta) \setminus \mathcal{R}(\delta)
\end{aligned}
```

$z_q(\delta)$ は判定の値である。$\mathcal{R}(\delta)$ は反論を認めた所見の集合で、その条件は「誤った指摘を落とす仕組み」にある。所見は、17021-1 が規定する 4 項目に、判定した者の種類 $\eta$ を追加した組である（conformity-assessment「審査の指摘の分類と記録の形」）。要求事項は、出典を有する規則 $q$ に置き換える。

```math
f = (q,\ \mathrm{desc},\ \mathrm{ev},\ \chi,\ \eta), \qquad
\chi \in \mathcal{X} = \{\text{重大な不適合},\ \text{軽微な不適合},\ \text{懸念事項},\ \text{改善の機会}\}, \qquad
\eta \in \{P,\ L,\ H\}
```

$\mathrm{desc}$ は不適合の記述で、原因と解決策を含めない。$\mathrm{ev}$ は客観的証拠で、成果物の箇所と、プログラムが測定した値を有する。$P$、$L$、$H$ は、プログラム、LLM、人間である。違反の集合 $V(\delta)$ は、分類が不適合の所見の集合である。

```math
V(\delta) = \{\, f \in \mathcal{F}(\delta) : \chi(f) \in \{\text{重大な不適合},\ \text{軽微な不適合}\} \,\}
```

## 分野によらない部分と、分野のプロファイル

分野 $d$ のハーネスは、Auth の部分 $\mathsf{A}$ とプロファイル $\Pi_d$ の組である。$\mathsf{A}$ は $d$ によらない。

```math
H_d = (\mathsf{A},\ \Pi_d), \qquad
\mathsf{A} = \bigl(\ell,\ \pi,\ \mathcal{X},\ \mathcal{Z},\ \eta,\ \text{担当の独立},\ H_{\mathrm{ap}} \text{ の型},\ \text{来歴},\ \sigma_q,\ \sigma(\delta),\ C \text{ の組立て}\bigr)
```

WAISO の工程とドキュメントの規格 5 本は、発行元の要旨の上では機械の設計にも当てはまる（mechanical-drawing-standards「WAISO の工程とドキュメントの規格 5 本を機械の設計に当てはめる」）。この 5 本を $\mathcal{S}_0$ とし、その規則 $Q_0$ とテスト $K_0$ を全ての分野で共有する（決定 15）。

```math
\mathcal{S}_d = \mathcal{S}_0 \cup \mathcal{S}'_d, \qquad Q_d = Q_0 \cup Q'_d, \qquad K_d = K_0 \cup K'_d
```

| 要素 | Auth が有するもの | $\Pi_d$ が有するもの |
|---|---|---|
| 規格、用語集 | $s$ と $t$ の形、$\ell(c)$、$\pi(s)$、訳語の選択の方法（WAISO の決定 10）、$V$ | $\mathcal{S}'_d$ と $T_d$ の行 |
| 規則、テスト | $q$ の形、$r$ と $\eta$ の分類の方法、$\sigma_q$、テストの呼出しの形、$K_0$ | $Q'_d$ の行、$\theta_q$、$K'_d$（PCB は kicad-cli、CAD は決定 7 の四つ） |
| 所見 | $f$ の形、$\mathcal{X}$、$\mathcal{Z}$、差戻しと注意 | 重大と軽微の境 |
| 工程、成果物 | $\mu$、$\mathrm{req}$、$\mathrm{pass}(k)$、$\sigma(\delta)$、$\tau(\delta)$、$m$ の形 | $\Phi_d$ の表、$\Delta_d$、$\mathrm{Fmt}_d$、$M_d$ |
| 担当、承認、来歴 | 担当の独立、$H_{\mathrm{ap}}$ の型、所見の記録 | 取り消せない操作の種類 |

EU の決定 768/2008/EC は、技術ドキュメントの要素を、分野を問わずに六つ規定する（conformity-assessment「設計のドキュメントの審査」）。Auth はこの六つを成果物の型として有し、$\Delta_d$ の型を六つのどれかに対応させる（仮説）。

### 今の WAISO を分割する先

分割の方法と依存の木は、[decisions.md](decisions.md) の決定 13 による。要素を置く先は次のとおりである。

- waiso-auth：$\mathsf{A}$、$K_0$
- waiso：規格のデータ $\mathcal{S}_d$、$T_d$、$Q_d$ の表、$M_d$
- waiso-for-$d$：$K'_d$、$\Phi_d$ の表

各部分のパッケージとドキュメントの場所は、[formalization/tree.md](formalization/tree.md)「依存の木と部分の場所」にある。

## 判定者の分類の方法

規則は、判定する者で三つに分かれる（compliance-checking「一般化した問題」）。強いルールはプログラムで判定する。ほかの範囲の規則は、2 段で判定する。1 段目の判定者はプログラム、2 段目の判定者は LLM か人間である（WAISO の定式化「規則」）。

```math
Q_d = Q_P \sqcup Q_L \sqcup Q_H, \qquad r(q) = S \iff \eta(q) = P
```

病院の規制では、論理の規則に書き換えられた要求の 98 % がクラス 1 と 2 であった（compliance-checking「建築の BIM の自動適合テスト」）。この結果と WAISO の強いルールの条件を合わせ、プログラムで判定する条件を、次の述語 $\mathrm{prog}(q)$ にする（仮説）。

```math
\mathrm{prog}(q) \iff \mathrm{cls}(q) \le 2 \ \land\ q \text{ の判定に必要なデータを } \delta \text{ が有する} \ \land\ \theta_q \text{ が理由と共に記録されている}
```

プログラムで判定しない規則の判定者は、原則としてエディター（$L$）である。人間（$H$）は、エディターでは判定できない十分な理由がある規則の判定者である（決定 75）。$\mathrm{why}_H(q)$ は、その理由が規則の表の「判定者、重大、件数の理由」の節にあることを表す。

```math
\eta(q) = \begin{cases}
P & \mathrm{prog}(q) \\
H & \lnot\,\mathrm{prog}(q) \ \land\ \mathrm{why}_H(q) \\
L & \text{それ以外}
\end{cases}
```

この式は、全ての分野の規則に適用する。$L$ の条件は、[profiles/generalization.md](profiles/generalization.md) の条件 $a(L, H) \ge a(H, H)$ に代わる。美しさの規則 $Q_{\mathrm{aes}}$ の判定者は、決定 41 の式による。

解の証明が必要なクラス 4 の規則と、モデルのリスクか証拠の十分さを判断する規則は、$\mathrm{why}_H(q)$ の候補である（仮説）。解析の報告書では、記録と数値を確認する規則が $Q_P$ に入る（cae-standards「プログラムで判定できる量と、人間か LLM が判断する量」）。理由を記録しない規則は、次の表で $H$ とした規則でも、判定者が $L$ である。

| 判定者 | PCB | CAD のモデル | 解析の報告書 |
|---|---|---|---|
| $P$ | ERC と DRC、導体の幅、参照指定、表題欄 | STEP の構文、体積と重心の再計算、PMI の数、ISO 10303-59 の判定（数値の判定はしきい値の記録が必要） | 記録の項目の有無、GCI の再計算、$u_{\mathrm{val}}$ と $\lvert E \rvert$ の比較 |
| $L$ | 要求の文の弱い語彙 | 図面の注記の文（仮説） | 前提と簡略化の妥当性 |
| $H$ | ランドパターンの放熱と振動の調整 | 変換の差のうち無視する差 | モデルのリスクの評価、証拠の十分さ |

出典は、cad-model-checking「ERC、DRC と同じ流れの検査」「NIST の PMI の試験」である。

## 所見の分類と扱い

WAISO は、指摘の扱いを根拠の水準で決定する（WAISO の決定 7）。17021-1 は、所見を 4 区分に分類し、決定の前の扱いを区分で変える（conformity-assessment「審査の指摘の分類と記録の形」）。二つを合わせ、分類を次の式で決定する（仮説）。

```math
\chi(f_q) = \begin{cases}
\text{懸念事項} & \ell(q) = \text{知識} \ \lor\ z_q(\delta) \in \{\text{情報不足},\ \text{人の確認}\} \\
\text{重大な不適合} & \ell(q) \ge \text{無料},\ z_q(\delta) = \text{違反},\ q \in Q^{\mathrm{maj}}_d \\
\text{軽微な不適合} & \ell(q) \ge \text{無料},\ z_q(\delta) = \text{違反},\ q \notin Q^{\mathrm{maj}}_d
\end{cases}
```

$Q^{\mathrm{maj}}_d$ は、成果物 $\delta$ が反すると $\delta$ の意図した結果を達成する能力が損なわれる規則の集合である。17021-1 の 3.12 注記 1 に従い、同じ $q$ の軽微な不適合が $n_q$ 件以上なら、重大な不適合にする（仮説）。扱いと提出の条件は、次のとおりである。

```math
\mathrm{act}(f) = \begin{cases} \text{差戻し} & \chi(f) \in \{\text{重大な不適合},\ \text{軽微な不適合}\} \\ \text{注意} & \chi(f) = \text{懸念事項} \end{cases}, \qquad
\mathrm{submit}(\delta) \iff \{\, f \in \mathcal{F}(\delta) : \mathrm{act}(f) = \text{差戻し} \,\} = \emptyset
```

分類と判定の値は、決定 10 と 11 による。

## 評価、レビュー、決定の担当

17065 では、評価に関わらなかった人がレビューと決定をする（conformity-assessment「適合性評価の機能」）。Auth では、エディターが評価を、ジャッジが反論のレビューを、人間が決定を担当する。

```math
G_{\mathrm{rev}} \cap G_{\mathrm{eval}} = \emptyset, \qquad G_{\mathrm{dec}} \cap G_{\mathrm{eval}} = \emptyset, \qquad \text{ライター} \notin G_{\mathrm{eval}}
```

担当者の同一性は、コンテクストで決定する。17021-1 の監査員は、原因と解決策を示さない（conformity-assessment「審査の指摘の分類と記録の形」）。要件でも、校正者は修正案を提示せず、違反を挙げる（requirements.md「作業の順序」）。

## 誤った指摘を落とす仕組み

反論を認める条件は、判定した者の種類で変える（仮説）。

```math
f \in \mathcal{R}(\delta) \iff \begin{cases}
\text{同じ } \delta \text{ で } K_d \text{ が合格を出力する、か、人間が } \theta_q \text{ の除外を承認した} & \eta(q) = P \\
\text{ジャッジが反論を認めた} & \eta(q) = L \\
\text{人間が反論を認めた} & \eta(q) = H
\end{cases}
```

根拠は compliance-checking「判定の分担の方法と、誤った指摘の抑え方」にある。EVIDENT（静的解析の誤報を除く手法）では、LLM の最終判定が、本物のバグの 27.5〜45.0 % を除いた。証明を求めた構成は、本物のバグを一つも除かなかった。VulTrial（LLM がぜい弱性を議論する手法）では、反論する役を外すと、成績が下がった。議論の回を重ねた場合も下がった。そこで、反論は 1 件の所見に 1 回とする（仮説）。PoLL（Panel of LLm evaluators）では、別の系統の 3 モデルの多数決が、GPT-4 単独より人の判定とよく一致した。決定 12 は多数決を使用せず、判定者を 1 体（$k = 1$）にした。

## コンテクストの組立て

エディターとジャッジのコンテクストは、WASo-JP の段階 $\lambda$ の順に、抽象的なものから局所的なものへ連結する（requirements.md「管理システムと管理 GUI」）。規則の文 $\mathrm{text}(q)$ をコンテクストに置くかは、許諾の状態が決定する。

```math
\pi(s) \in \{\text{可},\ \text{不可},\ \text{未確認}\}, \qquad \mathrm{text}(q) \in C \ \Rightarrow\ \pi(s(q)) = \text{可}
```

決定 1 で、ISO の規格は $\pi(s) = \text{可}$ である。決定 3 の 4 団体の規格は、今の WAISO と同じに使用する。

```math
C_{\mathrm{editor}}(\delta) = \mathrm{Concat}\Bigl(\underbrace{\{\mathrm{text}(q), (s, c, \ell)\}_{q}}_{\lambda = 0},\ \underbrace{T_d|_\delta,\ V,\ \mathcal{X},\ \mathcal{Z},\ \{\theta_q\}_q}_{\lambda = 1},\ \underbrace{\{\mathrm{ev}(f) : \eta(f) = P\},\ \delta \text{ の箇所},\ \{\delta' : (\delta, \delta') \in L\}}_{\lambda = 2},\ \underbrace{\text{指示}}_{\lambda = 3}\Bigr)
```

```math
C_{\mathrm{judge}}(f) = \mathrm{Concat}\bigl(\mathrm{text}(q(f)),\ (s, c, \ell),\ f,\ \text{反論},\ \delta \text{ の箇所},\ \{\mathrm{ev}(f') : \eta(f') = P\}\bigr)
```

要素の根拠は、次の四つである。最初の三つは compliance-checking「LLM による適合検査と規則の生成」による。

- 規則の文に、条項ごとの例を添える。F1（適合率と再現率の調和平均）は、条項ごとに似た例で 0.703、無作為の例で 0.535〜0.606 であった。
- 数値はプログラムが計算する。LLM の値はモデルごとに 3,019〜7,585 W であった。テストツールの値は、毎回 3,019 W であった。
- 成果物は段落の単位で置く。GPT-4 の正解率は、文の単位で 41 %、段落の単位で 81 % であった。
- ジャッジに前の回の判定を見せない（[review.md](../translation/standard/review.md)「手順」）。

$\pi(s) \ne \text{可}$ の規格の規則は、次のように扱う（仮説）。$\eta(q) = L$ の規則では、エディターのコンテクストに $(s, c)$ だけを置き、エディターは水準を知識として扱う。その所見は懸念事項になる。$\eta(q) \in \{P, H\}$ の規則は、LLM を使用しないので、$\ell(q)$ のまま判定する。そのような規則の $\psi_q$ のコードは、人間が記載する。

```math
\ell_{\mathrm{LLM}}(q) = \begin{cases} \ell(q) & \pi(s(q)) = \text{可} \\ \text{知識} & \text{それ以外} \end{cases}
```

次の米国連邦政府の著作物は、$\pi = \text{可}$ である（決定 18）。

- NASA-STD-7009B
- 米国食品医薬品局（FDA）のガイダンス
- NIST の報告書

合衆国法典第 17 編 105 条の扱いは、cad-model-checking「オープンソースのツール」が SFA について示した。

## 変数、目的、制約

決定する変数 $\Theta$ は次のとおりである。$B_d \subseteq \mathcal{S}_d$ は、本文を買う規格の集合である。

- $\mathcal{S}'_d$、$\pi(s)$、$B_d$
- $\mathrm{Fmt}_d$、$K'_d$
- 各 $q$ の $(r, \eta, \theta_q)$、$Q^{\mathrm{maj}}_d$、$n_q$
- $\mathcal{X}$、$\mathcal{Z}$、$(\Phi_d, \mu, \mathrm{req})$、$H_{\mathrm{ap}}$
- コンテクスト、判定者の数 $k$ と系統
- ディレクトリーとスキルの分類の方法

$V^{*}(\delta)$ は、本文に基づく規則で判定した違反である。$\hat V(\delta)$ は確定の後、$\hat V'(\delta)$ はレビューの後の違反である。[WAISO の決定 6](../waiso/decisions.md) は再現率を優先し、誤った指摘を反論とジャッジで落とす。そこで、見逃しに重み 1、誤った指摘に重み $w$ を付ける。

```math
\min_{\Theta}\ \mathbb{E}_{\delta}\bigl[\, |V^{*}(\delta) \setminus \hat V'(\delta)| \,\bigr] + w\, \mathbb{E}_{\delta}\bigl[\, |\hat V'(\delta) \setminus V^{*}(\delta)| \,\bigr], \qquad 0 < w \ll 1
```

反論で落とした本物の違反は、最大値 $\varepsilon_{\mathrm{rebut}}$ 以下にする。$\eta(q) = P$ の規則では、この量に寄与するのは人間の誤りである（仮説）。

```math
\mathbb{E}_{\delta}\bigl[\, |V^{*}(\delta) \cap (\hat V(\delta) \setminus \hat V'(\delta))| \,\bigr] \le \varepsilon_{\mathrm{rebut}}
```

制約は、次のとおりである。

- 許諾：「コンテクストの組立て」の式
- 担当の独立：「評価、レビュー、決定の担当」の式
- 証拠と記述：「一般化した問題」の $\mathrm{ev}$ と $\mathrm{desc}$
- 全ての $q$ と $t$ が $(s, c, \ell)$ を有する（WAISO の定式化「規則」）。
- 確定の結果は、レビューの前に、第三者が判定を繰り返せる詳しさで記録する（conformity-assessment の、認証機関の記録の節）。
- 規則の変更は人間が承認する（WAISO の決定 11）。
- $\lvert H_{\mathrm{ap}} \rvert \le B_h$、$\lvert C \rvert \le L_{\max}$（WAISO の一般化「変数、目的、制約」）。

## 要件ごとの帰結

| 要件の節 | 帰結 | 調査と節 |
|---|---|---|
| 規格 | 機械製図の JIS 13 本のうち、ISO の現行版を基にしたものは 3 本である | mechanical-drawing-standards「規格ごとの版、価格、対応する JIS」 |
| 作業の順序 | ISO の利用規約は和訳に別の許諾を求める。決定 1、2 で、ISO の内容と訳文を使用する。CAE で全文が無料の資料は 4 本ある | mechanical-drawing-standards「無料の範囲を LLM で使用する条件」、cae-standards「規格ごとの版、価格、無料の範囲」 |

## 調査結果同士のトレードオフ

この節の内容は、[generalization-tradeoffs.md](generalization-tradeoffs.md) にある。

## 調査で確認する点

調査を続ければ答えが出る点は、[survey/](survey/README.md) の 5 本の調査の「これから確認する点」の節にある。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 記録なし | 最初の版。日付ごとの変更の記録はない |
| 2026-11-29 | 判定者の分類の方法を決定 75 に合わせた。禁止の語などを規定の語にし、調査で確認する点を調査の節への参照にした（規則 F-1） |
| 2026-11-30 | 構造の規則 F-1 の字数の最大値を超えたので、節「調査結果同士のトレードオフ」を [generalization-tradeoffs.md](generalization-tradeoffs.md) に分割した。語彙を分野の標準の用語に修正した |
