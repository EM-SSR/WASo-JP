# デザイン、ソフトウェア、ニューラルウェアのプロファイルを追加するときの一般化

## 範囲

このドキュメントは、WAISO-Auth（以下 Auth）の要件の一般化に、3 個のプロファイルを追加する。分野は、デザイン（Design）、ソフトウェア（Software）、ニューラルウェア（Neuralware）である。3 個の分野は、PCB、CAD と同じ式 $\Pi_d$ に追加する入力である。既にある式は参照し、再び記述しない。出典は「調査の名前「節の名前」」の形で示す。ユーザーが決定した点には、決定の番号を付ける。調査と決定のどちらにもない主張は、文の後に「（仮説）」を付ける。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [../requirements.md](../requirements.md) | 要件 |
| [../generalization.md](../generalization.md) | 記号と、既にある式 |
| [../formalization/tree.md](../formalization/tree.md) | $\Pi_d$ の組と、依存の木 |
| [../decisions.md](../decisions.md) | ユーザーの決定。「決定 N」と記載する。質問 16〜30 への決定は、決定 33〜47 である |
| [../survey/](../survey/README.md) の design-standards、software-standards、neuralware-standards | 材料の 3 本の調査 |
| [questions.md](questions.md) | 質問 16〜30 |
| [../../waiso/decisions.md](../../waiso/decisions.md) | WAISO の決定。「WAISO の決定 N」と記載する |

## 記号と略語

| 記号 | 意味 |
|---|---|
| $\mathcal{D}$ | 分野の集合 $\{\text{PCB},\ \text{CAD},\ \text{Design},\ \text{SW},\ \text{NW}\}$。SW は Software、NW は Neuralware |
| $E_\Pi$、$\mathrm{anc}(d)$ | プロファイルの依存の辺の集合と、$d$ の祖先のプロファイルの集合 |
| $P_d$、$\kappa_d$ | 分野 $d$ の工程の集合と、工程にその工程を完了するレビューを対応させる関数 |
| $a(X, Y)$ | 判定者 $X$ と判定者 $Y$ の判定の一致 |
| $m_{\mathrm{e}}$、$m_{\mathrm{j}}$ | 評価されるモデルと、評価の中で判定するモデル |
| $c(x)$ | ソフトウェアのコンポーネント $x$ の重要度の分類（A〜D） |

ほかの略語は、3 本の調査の略語の表にある。

| 略語 | 元の用語 |
|---|---|
| ECSS | 欧州宇宙標準化協力機構 |
| SRR、PDR、CDR、QR、AR、ORR | ECSS の 6 回のレビュー（システム要求、基本設計、詳細設計、認定、受入れ、運用準備） |
| WCAG | W3C のウェブコンテンツのアクセシビリティー指針 |
| VLM | Vision-Language Model（視覚と言語のモデル） |
| ECE、ASR | 校正の誤差（Expected Calibration Error）、攻撃の成功率（Attack Success Rate） |
| OBP | ISO の Online Browsing Platform |

## 一般化した問題

分野 $d \in \mathcal{D}$ のプロファイルは、tree.md「プロファイルが出すデータ」の組 $\Pi_d = (d,\ \mathrm{Fmt}_d,\ Y_d,\ K'_d,\ \Phi_d,\ \Delta_d,\ \Theta^{0}_d)$ である。$\mathrm{Fmt}_{\text{Design}}$ は決定 44 で、$\Phi_{\text{Design}}$ と $\Phi_{\text{NW}}$ は決定 39 と 40 で決定した。ほかの値は、各調査が仮説として挙げた候補である。3 個の分野は、この組に次の値を追加する。

| 要素 | Design | SW | NW |
|---|---|---|---|
| $\mathrm{Fmt}_d$ | .tokens.json、.svg、.css、.html、.png、.wav、.qmd | Python のソース、pytest の JUnit XML、coverage.py の XML、ruff と radon の JSON、qmd、トレースのテキスト | YAML のヘッダーを有する qmd か markdown、評価のツールが記載するログ（JSON） |
| $Y_d$ | トークン、ベクター画像、スタイルシート、画面、ラスター画像、音声、評価の報告書 | 設計ドキュメント、ソースコード、試験計画、試験報告、検証報告、ユーザーマニュアル、トレース行列、開発計画 | モデルカード、データシート、評価の結果、レッドチーミングの報告書、リスクの記録、影響評価、技術ドキュメント |
| $K'_d$ | $\psi_\kappa$、$\psi_{\text{spacing}}$、$\psi_{\text{target}}$、$\psi_{\Delta E_{00}}$、$\psi_{L_{KG}}$、$\psi_{\text{TP}}$、$\psi_{\text{DTCG}}$ | test、coverage、lint、type、complexity、trace | 見出しと YAML の欄の検査、ECE と ASR と公平性の指標の再計算、ベンチマークの再実行 |
| $\Phi_d$ | ECSS の列に、ISO 9241-210 が箇条 7 で規定する 4 活動を適用する | ECSS-E-ST-40C の 5.3.4 の SRR〜ORR | SW の $\Phi$ に、ISO/IEC 5338 の 3 工程の成果物を追加する |
| $\Delta_d$ | 利用の状況の記述、ユーザーの要求、トークン、画面の試作、SVG、CSS、音声、評価の報告書 | ECSS が表 A-1 で挙げる 7 個のファイル（要求のベースライン、技術仕様、設計定義、設計正当化、管理、保守、運用）に追加するドキュメント | $Y_{\text{NW}}$ の型の成果物 |
| $\Theta^{0}_d$ | $\theta_\kappa$：4.5、7、3。$\theta_{\text{spacing}}$：1.5、2、0.12、0.16。$\theta_{\text{target}}$：24 CSS px。$\theta_L$：$\lvert L_{KG} + 23.0 \rvert \le 1.0$ LU。$\theta_{\text{TP}}$：−1 dBTP | 網羅率は $c(x)$ ごと、$v(G) \le 10$、$n_{\mathrm{gap}} = 0$ | 空 |

出典は、design-standards「プロファイル $\Pi_{\text{Design}}$ の候補」、software-standards「プロファイルの要素への対応」、neuralware-standards「プロファイルの要素への対応」である。

SW の $\mathrm{Fmt}_{\text{SW}}$ と $K'_{\text{SW}}$ の値は、Python の値である。決定 46 で、対象の言語は Python、C と C++、Rust、Haskell、Lean の 5 個になった。ほかの言語も後から足せる形にする。ほかの言語のツールと、言語によらない出力の形式は、調査 software-languages で探す。重要度の分類 $c(x)$ は、コンポーネントごとに付ける。サブエージェントが案を出力し、人間が承認する（決定 45）。

tree.md は $Y_{\text{PCB}} \cap Y_{\text{CAD}} = \emptyset$ を求める。5 個の分野では、この条件を全ての対に広げる（仮説）。

```math
d \ne d' \ \Rightarrow\ Y_d \cap Y_{d'} = \emptyset, \qquad d, d' \in \mathcal{D}
```

## プロファイルの間の依存

ニューラルウェアは、ソフトウェアの上で動く（[requirements.md](../requirements.md)「作るもの」）。プロファイルの依存の辺の集合を $E_\Pi \subseteq \mathcal{D} \times \mathcal{D}$ とする。$(d, d') \in E_\Pi$ は、$d$ が $d'$ の検査と型を使用することを表す。プロファイル $d$ が使用する検査、型、規則は、$d$ とその祖先のプロファイルの和である。

```math
\mathrm{anc}(d) = \{\, d' : (d, d') \in E_\Pi^{+} \,\}, \qquad \mathrm{anc}^{*}(d) = \mathrm{anc}(d) \cup \{d\}
```

```math
K_d = K_0 \cup \bigcup_{d' \in \mathrm{anc}^{*}(d)} K'_{d'}, \qquad
Y^{*}_d = Y_0 \cup \bigcup_{d' \in \mathrm{anc}^{*}(d)} Y_{d'}, \qquad
Q_d = Q_0 \cup \bigcup_{d' \in \mathrm{anc}^{*}(d)} Q'_{d'}
```

tree.md「成果物の型と、適用する規則」は、規則の分野の条件を $d(q) \in \{0,\ d(\delta)\}$ とする。この条件を、次の式に広げる。$E_\Pi = \emptyset$ のとき、tree.md の式に一致する。

```math
Q(\delta) = \{\, q : y(q) \cap \mathrm{type}(\delta) \ne \emptyset,\ d(q) \in \{0\} \cup \mathrm{anc}^{*}(d(\delta)),\ \sigma_q = \text{承認} \,\}
```

決定 38 で、$E_\Pi = \{(\text{NW},\ \text{SW})\}$ である。したがって、$\mathrm{anc}(\text{NW}) = \{\text{SW}\}$ で、ほかの分野の $\mathrm{anc}$ は空である。パッケージの依存は木である（決定 13）。tree.md の $E$ の $(\text{nw}, \text{auth})$ を $(\text{nw}, \text{sw})$ に置き換える。nw は、$E^{+}$ を通して auth を読み込む。読み込みの順序は $\mathrm{idx}(\text{sw}) < \mathrm{idx}(\text{nw})$ になる。

## 工程の列

PCB と CAD の工程の列は、ECSS のレビューの列である（WAISO の決定 1 と、このプロジェクトの決定 14）。SW では、ECSS-E-ST-40C が同じ列を規定する。Design も、同じ列を使用する（決定 39）。そこで、分野の違いを、工程の集合 $P_d$ と対応 $\kappa_d$ に置く（仮説）。

```math
\Phi_d = (\text{SRR},\ \text{PDR},\ \text{CDR},\ \text{QR},\ \text{AR},\ \text{ORR}), \qquad
\kappa_d : P_d \to \Phi_d
```

工程 $p$ が出力する成果物は、レビュー $\kappa_d(p)$ で承認する（仮説）。ISO/IEC 5338 は、15288 の 30 個の工程に、AI の 3 個の工程を追加する（neuralware-standards「ソフトウェアの工程との関係」）。3 個の工程を完了するレビューは、決定 40 で決定した。

```math
P_{\text{NW}} = P_{\text{SW}} \cup P_{\text{AI}}, \qquad
P_{\text{AI}} = \{\text{知識獲得},\ \text{AI データエンジニアリング},\ \text{継続的妥当性確認}\}, \qquad
\kappa_{\text{NW}}|_{P_{\text{SW}}} = \kappa_{\text{SW}}
```

```math
\kappa_{\text{NW}}(\text{知識獲得}) = \kappa_{\text{NW}}(\text{AI データエンジニアリング}) = \text{PDR}, \qquad
\kappa_{\text{NW}}(\text{継続的妥当性確認}) = \text{ORR}
```

$P_{\text{SW}}$ と $\kappa_{\text{SW}}$ は、12207:2026 の工程の上で規定する（software-standards「工程とレビュー」）。5338 の引用規格は、15288:2023 と 12207:2017 である。$P_{\text{SW}}$ が基にする 12207:2026 とは版が異なる。そのため、5338 の 30 工程を、名前で $P_{\text{SW}}$ と同じ工程とすることは、仮説である。

Design の対応は、ISO 9241-210 の箇条 7 から次のようになる（design-standards「プロファイル $\Pi_{\text{Design}}$ の候補」）。

```math
\kappa_{\text{Design}}(7.2) = \kappa_{\text{Design}}(7.3) = \text{SRR}, \quad
\kappa_{\text{Design}}(7.4\ \text{構想}) = \text{PDR}, \quad
\kappa_{\text{Design}}(7.4\ \text{具体化}) = \text{CDR}, \quad
\kappa_{\text{Design}}(7.5) \in \{\text{QR},\ \text{AR},\ \text{ORR}\}
```

9241-210 の 5.5 は、工程を繰り返す原則を挙げる。評価の結果で活動 $p$ に戻ったときは、$p$ を完了するレビューから後を全て再実行する（決定 39）。

```math
\mathrm{redo}(p) = \{\, r \in \Phi_{\text{Design}} : \mathrm{idx}(r) \ge \mathrm{idx}(\kappa_{\text{Design}}(p)) \,\}
```

## 判定者の分類の方法

3 個の分野の判定者は、../generalization.md「判定者の分類の方法」の式で決定する（決定 75）。プログラムで判定しない規則の判定者は、原則としてエディター（$L$）である。人間（$H$）は、エディターでは判定できない十分な理由 $\mathrm{why}_H(q)$ を、規則の表の「判定者、重大、件数の理由」の節に記録した規則の判定者である。

```math
\eta(q) = \begin{cases}
P & \mathrm{prog}(q) \\
H & \lnot\,\mathrm{prog}(q) \ \land\ \mathrm{why}_H(q) \\
L & \text{それ以外}
\end{cases}
```

決定 75 の前は、$L$ の条件を、LLM（大規模言語モデル）と人の判定の一致 $a(L, H) \ge a(H, H)$ にしていた（design-standards「判定者の置き方」）。決定 75 で、この条件を削除した。次の表の一致は、$\mathrm{why}_H(q)$ を記録するときの根拠の一つになる。

$\eta(q) = H$ の規則でも、LLM が先に所見を出してよい。その所見は懸念事項に分類する（design-standards「判定者の置き方」）。../generalization.md「所見の分類と扱い」の $\chi$ の懸念事項の条件に、次の条件を追加する（仮説）。

```math
\eta(f) = L \ \land\ \eta(q(f)) = H \ \Rightarrow\ \chi(f) = \text{懸念事項}
```

3 本の調査が報告した一致は、次のとおりである。

| 分野 | 比べたもの | LLM か VLM と人 | 人と人 | 出典 |
|---|---|---|---|---|
| Design | UI の美しさの評定（7 段階） | Pearson の $r$ = 0.21〜0.62 | なし | design-standards「人間か LLM が判断する量」（Luera ら 2025） |
| Design | UI の対の選好 | 正解率 UIClip 75.12 %、GPT-4V 51.58 % | デザイナー同士の $\alpha$ = 0.37 | 同上（UIClip） |
| Design | UI の講評の質 | zero-shot 0.31、few-shot 0.48 | 人の講評 0.75、専門家の Fleiss の $\kappa$ = 0.29 | 同上（UICrit） |
| SW | コードレビュー | F1 は 1 回で 19.38 % 以下、10 回をまとめて 21.91 % | なし | software-standards「LLM の判定」 |
| SW | 要求の文の品質 | $\kappa$ = 0.05〜0.40 | なし | 同上 |
| NW | 会話の応答の対比較 | GPT-4 と人の一致 85 % | 81 % | neuralware-standards「LLM で LLM を評価するときの信頼性」 |

LLM と人の一致が人と人の一致以上であった行は、NW の 1 行だけである。この行のデータは会話の応答である。Design と SW の行の低い一致は、規則ごとに $\mathrm{why}_H(q)$ を記録するかを判断するときの根拠になる。$\eta(q)$ の変更は、規則の表の変更なので、人間が承認する（WAISO の決定 11）。

美しさ、分かりやすさ、色の調和の規則の集合を $Q_{\mathrm{aes}}$ と記載する。$Q_{\mathrm{aes}}$ では、人間とサブエージェントの両方が評定できる（決定 41）。最終成果物では、人間だけが判定の権限を有する。途中の成果物では、人間の評定は任意で、工程は人間の評定を待たない。

```math
q \in Q_{\mathrm{aes}} :\quad \eta(q, \delta) = \begin{cases}
H & \delta \text{ が最終成果物} \\
L \text{（} H \text{ の評定は任意）} & \text{それ以外}
\end{cases}
```

## 出典にしきい値がない量

この節の内容は、[generalization-thresholds.md](generalization-thresholds.md) にある。

## LLM で LLM を評価するときの記録

ニューラルウェアでは、LLM が LLM を評価する。LLM の判定者の判定は、次の三つで偏る（neuralware-standards「LLM で LLM を評価するときの信頼性」）。

- 答えの位置：位置を入れ替えたときの一貫性は、GPT-4 で 65.0 % であった。
- 答えの長さ：繰り返しのリストの攻撃で、GPT-3.5 と Claude-v1 の失敗率は 91.3 % であった。
- 自己の出力：勝率は、人の判定と比べて GPT-4 で 10 %、Claude-v1 で 25 % 高かった。自己の出力を識別する能力と優遇の強さには、線形の相関があった。

参照の解答を添えると、GPT-4 が誤答を正しいとした回数は 20 回のうち 14 回から 3 回に減った（同上）。決定 43 で、判定するモデル $m_{\mathrm{j}}$ の系統は問わない。$m_{\mathrm{j}}$ は、評価されるモデル $m_{\mathrm{e}}$ と同じ系統でもよい。成果物は、位置を入れ替えた 2 回の判定と、参照の解答を記録する。この記録を、次の 2 個の検査にする。$\mathrm{pairs}(\delta)$ は対比較の組、$\mathrm{ans}(\delta)$ は正解がある設問の集合である。

```math
\psi_{\mathrm{swap}}(\delta) \iff \forall (x, x') \in \mathrm{pairs}(\delta) :\ (x, x') \text{ と } (x', x) \text{ の判定がある}, \qquad
\psi_{\mathrm{ref}}(\delta) \iff \forall x \in \mathrm{ans}(\delta) :\ x \text{ の判定に参照の解答がある}
```

2 個の検査は、位置の偏りと誤った合格を減らす。自己の出力の優遇は、この 2 個の検査の後にも残る（questions.md の質問 26）。

## デザインを提供すること

Design のプロファイルは、審査に加えて、デザインを提供する（requirements.md「作るもの」）。提供する形式は、決定 44 の 7 形式である。ライター $W$ は成果物を作成する。審査 $\mathrm{Auth}_{\Pi_d}$ は所見 $\mathcal{F}$ を返す。提供は、作成と審査の繰り返しである（仮説）。$\mathit{spec}$ は、利用の状況の記述とユーザーの要求（9241-210 の 7.2、7.3）である。

```math
\delta^{(0)} = W(\mathit{spec}), \qquad
\delta^{(i+1)} = W\bigl(\delta^{(i)},\ \mathcal{F}(\delta^{(i)})\bigr), \qquad
i^{*} = \min\{\, i \le i_{\max} : \mathrm{submit}(\delta^{(i)}) \,\}
```

```math
\mathrm{provide}(\mathit{spec}) = \begin{cases}
\bigl(\delta^{(i^{*})},\ \mathcal{F}(\delta^{(i^{*})})\bigr) & i^{*} \text{ がある} \\
\bigl(\delta^{(i_{\max})},\ \mathcal{F}(\delta^{(i_{\max})})\bigr) \text{ を人間に出す} & \text{それ以外}
\end{cases}
```

$\mathrm{submit}$ は、../generalization.md「所見の分類と扱い」の式である。途中の $\delta^{(i)}$ では、$Q_{\mathrm{aes}}$ をサブエージェントが評定し、人間の評定を待たずに次の $i$ に進む。最終成果物 $\delta^{(i^{*})}$ の $Q_{\mathrm{aes}}$ は、人間が判定する（決定 41）。ライターは評価に加わらない（../generalization.md「評価、レビュー、決定の担当」）。$i_{\max}$ は、WASo-JP のレビューの最大値 4 回（[review.md](../../translation/standard/review.md)「手順」）を初めの値にする（仮説）。同じ繰り返しは、FreeCAD で成果物を作成する CAD（決定 26）にも当てはまる（仮説）。

## ISO 以外の発行元の許諾 π(s)

ISO の規格は $\pi(s) = \text{可}$ である（決定 1）。決定 37 で、決定 3 の扱いを、ISO 以外の全ての発行元に広げた。3 個の分野では、次の発行元の資料も、利用規約を調査せずに LLM で使用する。

- Design：W3C、ITU、EBU、CIE、DTCG
- SW：ECSS、IEEE、RTCA
- NW：EU、総務省、AISI

これらの資料は $\pi(s) = \text{可}$ である。
ISO の試し読み（OBP）は、ユーザーが利用規約に同意したので、ライターが開いてよい（決定 36）。

## 変数、目的、制約

../generalization.md「変数、目的、制約」の変数 $\Theta$ に、次の変数を追加する。

| 変数 | 内容 | 決定 |
|---|---|---|
| $\mathcal{S}'_d$、$B_d$ | 3 個の分野の規格と、本文を買う規格（$B_d = \emptyset$） | 33〜35 |
| OBP の利用規約への同意 | ISO の試し読みを開くか | 36 |
| $\pi(s)$ | ISO 以外の発行元が出力する資料の許諾 | 37 |
| $E_\Pi$ | プロファイルの依存の辺 | 38 |
| $\kappa_{\text{Design}}$、$\mathrm{redo}$ | Design の工程とレビューの対応と、再実行するレビュー | 39 |
| $\kappa_{\text{NW}}\vert_{P_{\text{AI}}}$ | AI の 3 工程を完了するレビュー | 40 |
| $\eta(q)$、$q \in Q_{\mathrm{aes}}$ | 美しさ、分かりやすさ、色の調和の規則の判定者 | 41 |
| $\theta_q \in \Theta^{\varnothing}_d$ | しきい値を記載する者（成果物） | 42 |
| $m_{\mathrm{j}}$ | 評価の中で判定するモデルと、判定の記録 | 43 |
| $\mathrm{Fmt}_{\text{Design}}$ | Design が提供する成果物の形式 | 44 |
| $c(x)$ | 重要度の分類と、分類を付ける者と単位 | 45 |
| $\mathrm{Fmt}_{\text{SW}}$、$K'_{\text{SW}}$ | 対象の言語と検査 | 46 |
| $\mathcal{S}'_{\text{NW}}$ の範囲 | 言語以外のモデルと、従来型以外のニューラルネットワーク | 47 |
| $i_{\max}$ | 提供の繰り返しの最大値 | なし |

$i_{\max}$ を除く変数は、決定の列の決定で決定した。$\mathrm{Fmt}_{\text{SW}}$ と $K'_{\text{SW}}$ では、決定 46 が対象の言語を決定した。言語ごとのツールと形式は、調査 software-languages で探す。

目的は、../generalization.md の式のままである。この式は、見逃しと誤った指摘に重みを付けて追加する。制約には、次の四つを追加する。

- 型の分離：「一般化した問題」の $Y_d \cap Y_{d'} = \emptyset$
- 依存：$E \cup E_\Pi$ から作成するパッケージの依存が木である（決定 13）
- 評価の記録：「LLM で LLM を評価するときの記録」の $\psi_{\mathrm{swap}}$ と $\psi_{\mathrm{ref}}$
- しきい値の事前の記録：$\Theta^{\varnothing}_d$ の規則で $t_\theta(\delta) \le t_{\mathrm{eval}}(\delta)$

## 調査で確認する点

次の点は、調査を続けて確認する。出典は、各調査の「これから確認する点」の節である。

- design-standards
  - 対応する JIS と対応の種類（日本規格協会と日本産業標準調査会のサイトに接続できなかった。）
  - $\theta_{\Delta E_{00}}$ の値を有する CIE の技術報告
  - ISO 24502、24505-1、3864-4、7731、226 と IEC 60601-1-8 の式と値（決定 36 で、試し読みを開ける。）
  - 美しさについて、LLM と人の判定の一致を測定する指標と、その下限
- software-standards
  - 12207:2026、25010:2023、29119 などに対応する JIS
  - 15289 の対応表を 12207:2026 の工程に移したときの差
  - ECSS-M-ST-10-01 のレビューの合否の基準
  - 25023 の測定量の式と、5055 の弱点の数
  - 静的解析の指摘の数のしきい値の出典
  - 規格の要求ごとの LLM のレビューの再現率と適合率
- software-languages：5 個の言語の検査のツールと、条件判定の網羅（MC/DC）を測定するツール
- neuralware-standards
  - 5338 で変わった 15288 の工程
  - 42001 の附属書 A の全文
  - 24029-2 の 4 個の性質の式
  - CEN-CENELEC JTC 21 の整合規格の番号と時期
  - ほかの AI の JIS
  - 規格のドキュメントを審査するときの、LLM の判定者の偏り
- neuralware-models：言語以外のモデルと、従来型以外のニューラルネットワークの規格と評価の方法

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-24 | 最初の版 |
| 2026-11-24 | 質問を参照した箇所を、決定 33〜47 の番号と内容で修正した |
| 2026-11-28 | 調査の最後の節を引く箇所を、新しい題名「これから確認する点」に修正した |
| 2026-11-30 | 構造の規則 F-1 の字数の最大値を超えたので、節「出典にしきい値がない量」を [generalization-thresholds.md](generalization-thresholds.md) に分割した。語彙を分野の標準の用語に修正した |
