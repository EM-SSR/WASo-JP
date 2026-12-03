# プロファイル Design の定式化

## 範囲

このファイルは、waiso-for-design が提供するプロファイル $\Pi_{\text{Design}}$ を規定する。Design のプロファイルは、審査に加えて、デザインを提供する（[requirements.md](../requirements.md)「作るもの」）。調査と決定のどちらにもない主張には、文の後に「（仮説）」を付ける。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [formalization/README.md](../formalization/README.md)、[profiles/generalization.md](../profiles/generalization.md) | 記号の表 |
| [formalization/review.md](../formalization/review.md) | 審査の式 |
| [decisions.md](../decisions.md) | ユーザーの決定。「決定 N」と記載する |
| [checks.md](checks.md)、[process.md](process.md) | 検査の式とツール、工程と成果物の表 |
| [formalization/tree.md](../formalization/tree.md) | 成果物の型の決定の方法 |
| [requirements.md](../requirements.md) | 要件 |
| [design-standards](../survey/design-standards.md) | デザインの規格の調査 |
| [translation/standard/review.md](../../translation/standard/review.md) | WASo-JP のレビューの手順 |

## 略語

| 略語 | 元の用語 |
|---|---|
| WCAG | W3C のウェブコンテンツのアクセシビリティー指針（Web Content Accessibility Guidelines）|
| DTCG | W3C の Design Tokens Community Group |
| OBP | ISO の試し読みのサイト（Online Browsing Platform） |
| LUFS | フルスケールを基準にしたラウドネスの単位（Loudness Units relative to Full Scale） |
| LU | ラウドネスの差の単位（Loudness Unit） |
| dBTP | true-peak のレベルの単位（decibels True Peak） |
| SVG | ベクター画像の形式（Scalable Vector Graphics） |
| CSS | スタイルシートの言語（Cascading Style Sheets） |
| HTML | ウェブページの記述言語（HyperText Markup Language） |
| PNG | ラスター画像の形式（Portable Network Graphics） |
| WAV | 音声のファイルの形式（Waveform Audio File Format） |
| PCM | パルス符号変調（Pulse Code Modulation） |
| qmd | Quarto が参照する Markdown のファイルの形式（Quarto Markdown） |
| YAML | qmd のヘッダーに使用するデータの形式（YAML Ain't Markup Language） |
| PCB、CAD | プリント基板（Printed Circuit Board）、コンピューターによる設計（Computer-Aided Design） |
| LLM、GUI | 大規模言語モデル（Large Language Model）、グラフィカルユーザーインターフェース |
| JSON | データの交換の形式（JavaScript Object Notation） |
| W3C、ITU、EBU | World Wide Web Consortium、国際電気通信連合、欧州放送連合 |
| SRR〜ORR | ECSS（欧州宇宙標準化協力機構）の 6 回のレビュー（[process.md](process.md)「レビュー」） |

## 規格

$\mathcal{S}'_{\text{Design}}$ は、次の 28 本からなる（決定 33）。$B_{\text{Design}} = \emptyset$ である。版は、[design-standards](../survey/design-standards.md)「規格ごとの版、価格、無料の範囲」による。

| 群 | 規格 | 本文 |
|---|---|---|
| 全文が無料 | WCAG 2.2、ISO/IEC Guide 71:2014、ITU-R BS.1770-5、EBU R 128（版 5.0） | 無料で参照できる |
| 人間とシステムの対話 | ISO 9241-11:2018、-110:2020、-112:2025、-125:2017、-210:2019、-303:2011 | 有料。OBP で冒頭を参照できる |
| 測色 | ISO/CIE 11664-1:2019、11664-6:2022 | 同上 |
| 安全標識と図記号 | ISO 3864-1:2011、-2:2016、-3:2024、-4:2011、ISO 7010:2019、ISO 22727:2007 | 同上 |
| アイコン | ISO/IEC 11581-10:2010 | 同上 |
| 高齢者と障害者への配慮 | ISO 24500:2010、24501:2010、24502:2010、24503:2011、24504:2014、24505-1:2025、24505-2:2025 | 同上 |
| 音響 | ISO 226:2023、ISO 7731:2003 | 同上 |

全ての規格で $\pi(s) = \text{可}$ である。根拠の決定は、次のとおりである。

- ISO の規格：決定 1
- W3C、ITU、EBU の規格：決定 37

ライターは OBP を開いてよい（決定 36）。表の「全文が無料」の群の 4 本では、規則の水準が「本文」になる。有料の ISO の規格では、OBP で参照した箇条が「無料」、ほかの箇条が「知識」になる。

## 成果物の形式

$\mathrm{Fmt}_{\text{Design}}$ は、決定 44 の 7 形式である。型は 9 個ある。7 個は、7 形式の型である。残りの 2 個は、qmd で記載する利用の状況の記述とユーザーの要求である（[profiles/generalization.md](../profiles/generalization.md) の $\Delta_{\text{Design}}$）。

| 型 $y \in Y_{\text{Design}}$ | 形式 | 拡張子 | 形式の仕様 |
|---|---|---|---|
| トークン | DTCG の形式の JSON | .tokens.json、.tokens | DTCG の Format Module 2025.10 と Color Module 2025.10。メディア型は application/design-tokens+json |
| ベクター画像 | SVG | .svg | SVG 2 |
| スタイルシート | CSS | .css | なし |
| 画面 | HTML | .html、.htm | なし |
| ラスター画像 | PNG | .png | なし |
| 音声 | WAV（リニア PCM） | .wav | なし |
| 評価の報告書、利用の状況の記述、ユーザーの要求 | qmd | .qmd | YAML のヘッダーの type で型を決定する |

型は、[formalization/tree.md](../formalization/tree.md)「成果物の型と、適用する規則」の方法で決定する。$\mathrm{ext}(\delta)$ は、ファイルの名前の最後の「.」から後の文字列である。ただし、名前の末尾が .tokens.json のときは、.tokens.json である。

```math
\mathrm{type}(\delta) = \begin{cases}
\{\text{トークン}\} & \mathrm{ext}(\delta) \in \{\texttt{.tokens.json},\ \texttt{.tokens}\} \\
\{\text{ベクター画像}\},\ \{\text{スタイルシート}\},\ \{\text{ラスター画像}\},\ \{\text{音声}\} & \mathrm{ext}(\delta) = \texttt{.svg},\ \texttt{.css},\ \texttt{.png},\ \texttt{.wav} \\
\{\text{画面}\} & \mathrm{ext}(\delta) \in \{\texttt{.html},\ \texttt{.htm}\} \\
\mathrm{split}(\mathit{type}(\delta)) & \mathrm{ext}(\delta) = \texttt{.qmd}
\end{cases}
```

$\mathrm{split}$ は、YAML の type の値を「、」で区切った型の集合である。ユーザーの要求の qmd は、type を「ユーザーの要求、要求仕様」と記載する。こうすると、$Y_0$ の要求仕様の規則も該当する。

PNG を SVG か HTML から描画したときは、元のファイルを $\mathrm{dep}(\delta)$ に追加する。元のファイルが変わると、organize の P-4 により、PNG は「要更新」になる。

## 検査

$K'_{\text{Design}}$ は、次の 8 個の検査からなる。[checks.md](checks.md) は、検査ごとに次のことを記載する。

- 式
- しきい値と出典
- 指摘の欄（kind、location、value、message）
- 判定の値の決定の方法

$\psi_q$ が真のとき違反である。

| 検査 | 対象の型 | $\psi_q$ |
|---|---|---|
| contrast | トークン、スタイルシート、画面、ベクター画像、ラスター画像 | 色の対のコントラスト比 $\kappa$ が、用途ごとのしきい値（4.5、7、3。大きな文字は 3、4.5）を下回る |
| spacing | 画面、スタイルシート | 文字の間隔を広げると、内容が切れる |
| target | 画面、スタイルシート | ポインターの的が 24 × 24 CSS px より小さい |
| color-difference | トークン | 区別する色の対の $\Delta E_{00}$ が $\theta_{\mathrm{dist}}$ より小さいか、合わせる色の対の $\Delta E_{00}$ が $\theta_{\mathrm{match}}$ より大きい |
| loudness | 音声 | $\lvert L_{KG} + 23.0 \rvert > 1.0$ LU |
| true-peak | 音声 | true-peak のレベルが −1 dBTP を超える |
| tokens-syntax | トークン | DTCG の形式に反する |
| report-items | 評価の報告書 | 必要な YAML の欄がない |

検査が使用するツールの版とライセンスは、[checks.md](checks.md)「ツール」にある。

## 判定者

8 個の検査の規則は、$\eta^{\circ}(q) = P$ である。ほかの規則の判定者は、[profiles/generalization.md](../profiles/generalization.md)「判定者の分類の方法」の $\eta(q)$ の式で決定する。

美しさ、分かりやすさ、色の調和を判定する規則を、まとめて $Q_{\mathrm{aes}}$ と記載する。規則の版 1 を記載するライターは、これらの規則の表の「判定者」の列に LH と記載し、理由を添える。人間は、その値を承認する。$Q_{\mathrm{aes}}$ は、[formalization/review.md](../formalization/review.md)「規則の表の判定者の列」の式で決定される。

```math
Q_{\mathrm{aes}} = \{\, q : \eta^{\circ}(q) = \mathrm{LH} \,\}
```

$Q_{\mathrm{aes}}$ の規則は、人間とサブエージェントの両方が評定する（決定 41）。評定の記録は、管理システムが所見の記録 $\Sigma$ に記載する。評定の記録の形は、次のとおりである。

```math
h = (q,\ \mathit{path},\ H(\delta),\ z,\ s,\ \mathit{rater},\ t,\ \mathit{reason}), \qquad
l = (q,\ \mathit{path},\ H(\delta),\ z,\ s,\ \mathit{model},\ \mathit{job},\ t,\ \mathit{reason})
```

- $h$ は人間の評定である。人間は、管理 GUI で評定を追加する。$\mathit{rater}$ は、管理 GUI に登録した人間の名前である。
- $l$ は LLM の評定である。エディターが waso_verdict で返す。$\mathit{model}$ はモデルの名前、$\mathit{job}$ はエディターを起動したジョブの ID である。
- $z \in \{\text{合格},\ \text{違反}\}$ は評定の値、$t$ は評定した時刻である。
- $s \in \{1, \dots, 7\}$ は 7 段階の評定で、書かなくてもよい。7 段階は、Luera ら（2025）の評定の段階である（design-standards「人間か LLM が判断する量」）。$s$ は証拠で、$z$ を決定しない。

エディターは、ライターと別のコンテクストを有する（決定 12）。$h$ と $l$ は $H(\delta)$ に結び付く。成果物が変わると、前の評定は使用しない。管理システムは、規則 $q$ と $H(\delta)$ の組ごとに、人間の判定の値 $z^{H}_q(\delta)$ を 1 個持つ。後に追加した $h$ の $z$ は、前の値を置き換える。$\delta$ への LLM の評定の集合を $\mathcal{L}_q(\delta) = \{l : l.q = q,\ l.H = H(\delta)\}$ と記載する。

最終成果物は、[formalization/review.md](../formalization/review.md)「最終成果物」の $\mathrm{fin}(\delta)$ で決定する。$\mathrm{fin}(\delta) \iff \bar\mu(\delta) = \text{Final}$ で、$\bar\mu(\delta)$ は、成果物の表（[process.md](process.md)）で $\delta$ の行が目標にする成熟度である。判定者 $\eta(q, \delta)$ は、review.md「成熟度で変わる判定者」の式で決定される。判定の値は、次の式で決定する。

```math
z_q(\delta) = \begin{cases}
z^{H}_q(\delta) & z^{H}_q(\delta) \text{ がある} \\
\text{人の確認} & z^{H}_q(\delta) \text{ がない} \ \land\ \mathrm{fin}(\delta) \\
l.z \ (l \in \mathcal{L}_q(\delta) \text{ の最新}) & z^{H}_q(\delta) \text{ がない} \ \land\ \lnot\,\mathrm{fin}(\delta)
\end{cases}
```

1 行目と 2 行目は $\eta(q, \delta) = H$ の場合、3 行目は $\eta(q, \delta) = L$ の場合である。review.md の $\eta(q, \delta)$ の式では、$z^{H}_q(\delta)$ がある成果物は、途中の成果物でも $\eta(q, \delta) = H$ になる。そのため、途中の成果物でも、人間が評定すれば人間の値を使用する。LLM の評定が違反で、規則の水準が無料以上のとき、審査はその所見を不適合に分類する。不適合の所見は、差戻しになる。

## 提供の流れ

提供は、作成と審査の繰り返しである（[profiles/generalization.md](../profiles/generalization.md)「デザインを提供すること」）。成果物の集合 $D$ を、1 回の提供の単位にする。$\mathit{spec}$ は、利用の状況の記述とユーザーの要求の組である（ISO 9241-210 の 7.2、7.3）。状態は $x = (i,\ D)$ で、$i$ は繰り返しの回である。$D$ の段階 $m(D) \in \{\text{途中},\ \text{最終}\}$ は、$\mathrm{fin}$ で決定される。

```math
m(D) = \begin{cases}
\text{最終} & \exists \delta \in D :\ \mathrm{fin}(\delta) \\
\text{途中} & \text{それ以外}
\end{cases}
```

$\mathcal{F}(D) = \bigcup_{\delta \in D} \mathcal{F}(\delta)$ は、$D$ の全ての成果物の所見の集合である。$Q_{\mathrm{aes}}$ の規則の所見は、「判定者」の節の $\eta(q, \delta)$ が判定する。$\mathrm{submit}(D) \iff \forall \delta \in D :\ \mathrm{submit}(\delta)$ とする。$\mathrm{hum}(\delta)$ は、review.md「提出とレビューへの影響」の式である。

```math
\mathrm{rated}(D) \iff \forall \delta \in D :\ \mathrm{hum}(\delta)
```

```math
x_0 = (0,\ W(\mathit{spec}))
```

```math
(i,\ D) \to \begin{cases}
\text{待つ} & \lnot\mathrm{rated}(D) \\
\text{提供}\ \bigl(D,\ \mathcal{F}(D)\bigr) & \mathrm{rated}(D),\ \mathrm{submit}(D) \\
\bigl(i + 1,\ W(D,\ \mathcal{F}(D))\bigr) & \mathrm{rated}(D),\ \lnot\mathrm{submit}(D),\ i < i_{\max} \\
\text{人間に出す}\ \bigl(D,\ \mathcal{F}(D)\bigr) & \mathrm{rated}(D),\ \lnot\mathrm{submit}(D),\ i = i_{\max}
\end{cases}
```

$m(D) = \text{途中}$ のとき、$\mathrm{rated}(D)$ は常に真なので、工程は人間の評定を待たない。$m(D) = \text{最終}$ のとき、最終成果物の $Q_{\mathrm{aes}}$ の規則は人間だけが判定するので、工程は人間の評定を待つ（決定 41）。ライターは、評価に加わらない。$i_{\max} = 4$ を初めの値にする（仮説）。この値は、WASo-JP のレビューの最大値である（[review.md](../../translation/standard/review.md)「手順」）。

## 工程と成果物

$\Phi_{\text{Design}}$ は、ECSS のレビューの列である（決定 39）。ISO 9241-210 は、箇条 7 で 4 活動を規定する。$\kappa_{\text{Design}}$ は、各活動を、その活動を完了するレビューに対応させる。$P_{\text{Design}}$ は、7.4 の活動を、構想と具体化の 2 個の工程に分割する（design-standards「プロファイル $\Pi_{\text{Design}}$ の候補」）。

```math
\Phi_{\text{Design}} = (\text{SRR},\ \text{PDR},\ \text{CDR},\ \text{QR},\ \text{AR},\ \text{ORR}), \qquad
P_{\text{Design}} = \{7.2,\ 7.3,\ 7.4\text{ 構想},\ 7.4\text{ 具体化},\ 7.5\}
```

```math
\kappa_{\text{Design}}(7.2) = \kappa_{\text{Design}}(7.3) = \text{SRR}, \quad
\kappa_{\text{Design}}(7.4\text{ 構想}) = \text{PDR}, \quad
\kappa_{\text{Design}}(7.4\text{ 具体化}) = \text{CDR}, \quad
\kappa_{\text{Design}}(7.5) = \text{QR}
```

$\kappa_{\text{Design}}(7.5) = \text{QR}$ は、試作の評価を QR で完了することを表す（仮説）。AR と ORR では、評価の報告書に、引き渡す版と運用の前の版の評価を追加する。

レビュー $k_{\mathrm{now}}$ の後に、評価の結果で活動 $p$ に戻ったときは、$p$ を完了するレビューから後を全て再実行する（決定 39）。$\mathit{passed}$ は、通ったレビューの集合である。

```math
\mathrm{redo}(p) = \{\, r \in \Phi_{\text{Design}} : \mathrm{idx}(r) \ge \mathrm{idx}(\kappa_{\text{Design}}(p)) \,\}, \qquad
\mathit{passed} := \mathit{passed} \setminus \mathrm{redo}(p)
```

戻る先の $p$ は、人間が管理 GUI で選択する（仮説）。$p$ の後の活動が作成した成果物は、organize の P-4 により「要更新」になる。[formalization/review.md](../formalization/review.md)「レビューを通る条件」の $\nu(\delta, k)$ は、Design では 0 である。

$\Delta_{\text{Design}}$ の表は [process.md](process.md) にある。$\Delta_{\text{Design}}$ は、PCB と CAD の表と共通の 11 行に、Design だけの 10 行を追加したものである。Design だけの行は、次の成果物である。

- 利用の状況の記述とユーザーの要求
- qmd を除く 6 個の形式の成果物
- 検査の結果の記録
- 評価の報告書

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-24 | 最初の版 |
| 2026-11-25 | 最終成果物を formalization/review.md の fin(δ) で規定し、提供の流れの段階を fin(δ) で決定した。印 aes(q) を、判定者の列の値 LH にした |
