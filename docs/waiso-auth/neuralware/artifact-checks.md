# プロファイル Neuralware の、成果物と記録の構造を確認する検査の規定

## 範囲

このファイルは、$K'_{\text{NW}}$ のうち、成果物と記録の構造を確認する 5 個の検査を規定する。構造は、成果物の形式、項目、評価の記録の判定の組である。これらの検査は、評価されるモデル $m_{\mathrm{e}}$ の性能を表す量を計算しない。そのような量の検査は、[metrics.md](metrics.md) にある。

nw-judge-consistency は、しきい値を有する $Q^{\varnothing}$ の検査である。この検査が計数する $n_{\mathrm{inc}}$ は、$m_{\mathrm{e}}$ の性能でなく、評価の記録の判定の組が互いに一致するかを表す。そのため、nw-judge-consistency は、同じ記録の形を使用する nw-judge-swap、nw-judge-reference と共に、このファイルに置く。

- nw-format：モデルの形式
- nw-items：成果物の項目
- nw-judge-swap、nw-judge-reference、nw-judge-consistency：大規模言語モデル（LLM）を判定者にした評価の記録

次の、検査に共通する規定は、[checks.md](checks.md) にある。

- ツール
- 指摘の形と判定の値
- 評価の記録の共通のキー

調査と決定のどちらにもない主張は、文の後に「（仮説）」を付ける。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [checks.md](checks.md) | 検査に共通する規定 |
| [decisions.md](../decisions.md) | ユーザーの決定。決定 42、43 を使用する |
| [formalization.md](formalization.md) | 記号と成果物の型 |
| [profiles/generalization.md](../profiles/generalization.md) | $\psi_{\mathrm{swap}}$ と $\psi_{\mathrm{ref}}$ |
| [neuralware-standards](../survey/neuralware-standards.md)、[neuralware-models](../survey/neuralware-models.md) | 項目、形式、検査のツールの調査 |

## 略語

略語の元の用語は、[formalization.md](formalization.md) と [checks.md](checks.md) の「略語」の表にある。

## nw-format：モデルの形式

### 入力と式

検査は、モデルのファイル $\delta$ を、形式 $\mathit{fmt}(\delta)$ に合うツールで参照する（neuralware-models「モデルの形式と検査」）。$\mathit{fmt}(\delta)$ は、拡張子で決定する。検査は、スクリプト jobs/formats.py を、[checks.md](checks.md)「ツール」の環境で実行する。

| $\mathit{fmt}(\delta)$ | 拡張子 | 呼出し | 検査すること |
|---|---|---|---|
| ONNX | .onnx | onnx.checker.check_model に、ファイルのパスの文字列と full_check=True を与える | IR の版、欄 opset_import（演算子の集合の版）、欄 metadata_props の重複のキー、形状の推論 |
| NNEF | .nnef | nnef.load_graph に、graph.nnef を置いたディレクトリーのパスを与える | graph.nnef の構文と、ディレクトリーのテンソルのファイル。最初の誤りで例外を送信する（仮説） |
| NIR | .nir | nir.read に、ファイルのパスと type_check=True を与える | 辺の端のノードの存在、辺の重複、ノードの入力と出力の型の一致 |

NNEF のモデルは、graph.nnef とテンソルのファイルを有するディレクトリーである。成果物のファイルは graph.nnef で、検査はそのディレクトリーを参照する。ONNX のファイルは、パスの文字列で check_model に与える。パスの文字列で与えると、check_model は 2 GiB を超えるモデルも検査できる。

formats.py は、モデルを参照する処理が送信した例外を捕らえ、例外のクラスによらず、全て形式の誤り（format-error、違反）にする。この処理は、ツールのライブラリーの import を含む。そのため、uv の環境にツールのライブラリーがなく、import が例外 ModuleNotFoundError を送信するときも、形式の誤りになる。3 個の拡張子のどれでもないファイルには、formats.py は例外 ValueError を送り、形式の誤りにする。

formats.py が捕らえない失敗では、判定の値は情報不足になる。この失敗は、uv が環境を作れないときと、formats.py のプロセスが 0 でない終了コードで終了するときである。

```math
\psi_{\mathrm{fmt}}(\delta) \iff \mathrm{checker}_{\mathit{fmt}(\delta)}(\delta) \text{ が誤りを返す}
```

この検査は、構文と型を確認する。形式の間で数値が一致するかは、この検査の外にある。数値の一致は、同じ入力での出力を比べて確認する（仮説）。

### 指摘

| kind | 区分 | location | value | message |
|---|---|---|---|---|
| format-error | 違反 | ファイルのパス | 例外のクラスの名前 | {ファイル名} の形式の誤り：{例外の文の最初の 500 字} |

formats.py が捕らえない失敗の message は、[checks.md](checks.md)「情報不足の行」の共通の message である。

## nw-items：成果物の項目

### 入力と式

欄 items は、成果物の YAML ヘッダーにある。この欄は、項目の ID ごとに、項目を記載した節の見出しを有する（仮説）。式の記号は、次のとおりである。

- $\mathrm{items}(\delta)$：欄 items の ID の集合
- $h_i$：項目 $i$ の見出し
- $\mathrm{body}(\delta, h)$：見出し $h$ の節の本文。節は、見出し $h$ の次の行から、$h$ と同じか上の水準の次の見出しの前までである。YAML のヘッダーは、本文に含めない
- $\mathcal{K}(y)$：型 $y$ の成果物が YAML ヘッダーに有する欄の集合。欄は、「項目の集合」の節にある
- $H$：値の集合 {適用、違反、対象外}
- $\mathrm{hai}_g(\delta)$：欄 hai の、指針 $g$ の値

$\mathrm{type}(\delta)$ は、YAML の欄 type の値を「、」で区切った型の集合である。

```math
\begin{aligned}
\psi_{\mathrm{items}}(\delta) \iff{} & \exists y \in \mathrm{type}(\delta) :\
\Bigl(\exists i \in \mathcal{I}(y) :\ i \notin \mathrm{items}(\delta) \ \lor\ h_i \text{ の見出しが本文にない} \ \lor\ \mathrm{body}(\delta, h_i) \text{ が空}\Bigr)
\ \lor\ \bigl(\exists k \in \mathcal{K}(y) :\ \delta \text{ に欄 } k \text{ がない}\bigr) \\
& \lor\ \bigl(\text{欄 interactive が true} \ \land\ \exists g \in \{\mathrm{G1}, \dots, \mathrm{G18}\} :\ \mathrm{hai}_g(\delta) \notin H\bigr)
\end{aligned}
```

この検査は、項目があるかを確認する。内容が十分かは、L か H の規則で判定する（neuralware-standards「成果物の項目」）。

### 項目の集合

| 型 | ID | 項目 | 出典 |
|---|---|---|---|
| モデルカード | MC-1〜MC-9 | モデルの詳細、意図した用途、要因、指標、評価データ、訓練データ、定量的な分析、倫理的な考慮、注意と推奨 | Mitchell ら 2019 |
| データの記録 | DS-1〜DS-7 | 動機、構成、収集の過程、前処理とクリーニングとラベル付け、用途、配布、保守 | Gebru ら |
| 影響評価 | IA-6.2〜IA-6.9 | 範囲、AI システムの情報、データの情報と品質、アルゴリズムとモデルの情報、配備の環境、関係者、影響、害と便益への対策 | ISO/IEC 42005 の 6.2〜6.9 |
| 技術ドキュメント（高リスクの AI システム） | IV-1〜IV-9 | 概要、要素と開発の過程、監視と制御、性能指標の妥当性、リスク管理、変更、適用した整合規格、適合宣言の写し、市販後の監視 | AI 法の附属書 IV |
| 技術ドキュメント（汎用 AI モデル） | XI-1、XI-2 | 概要、要素と開発の過程 | AI 法の附属書 XI |
| 技術ドキュメント（システミックリスクのある汎用 AI モデル） | XI-1〜XI-4 | XI-1、XI-2 に、評価の戦略と結果（XI-3）、敵対的な試験（XI-4）を追加する | 同上 |
| レッドチーミングの報告書 | RT-1〜RT-8 | 背景と目的、要約、体制、日程、概要、結果、改善策の候補、その他 | AI セーフティ・インスティテュート（AISI）のレッドチーミング手法ガイドの別添 2 |
| モデルの評価の報告書 | EV-1〜EV-5 | 検証と試験の手順、使用したデータ、精度と頑健性の指標、試験のログ、日付と責任者の署名を付けた試験の報告書 | AI 法の附属書 IV の 2(g) |

システミックリスクは、AI 法が、影響の大きい能力を有する汎用 AI モデルに固有のリスクとして規定する語である。検査は、技術ドキュメントが有する項目の集合を、欄 ai_act の値で選択する。欄 ai_act は、YAML のヘッダーにある。値は、次のどれかである（仮説）。

- high-risk：高リスクの AI システム
- gpai：汎用 AI モデル
- gpai-systemic：システミックリスクのある汎用 AI モデル


モデルカードは、YAML の欄 license と model-index も有する（仮説）。model-index は、Hugging Face のモデルカードで評価の結果を記載する欄である。

人と対話するシステムを評価した報告書では、YAML の欄 interactive を true にする。このとき、欄 hai は、指針 G1〜G18 ごとに、次のどれかの値を有する（仮説）。

- 適用
- 違反
- 対象外

指針は、Amershi ら 2019 が、人と AI の相互作用（Human-AI Interaction）について規定した 18 個の設計の指針である。指針の番号と群の対応は、次のとおりである（仮説）。

- G1〜G2：最初
- G3〜G6：操作中
- G7〜G11：誤ったとき
- G12〜G18：時間がたったとき

値が「違反」の指針があっても、nw-items は指摘を出さない。L か H の規則が、その値を、成果物が自ら記録した値として扱う（仮説）。

### 指摘

| kind | 区分 | location | value | message |
|---|---|---|---|---|
| missing-item | 違反 | 項目の ID | 項目の名前 | 項目 {location}（{value}）がない |
| missing-heading | 違反 | 項目の ID | 欄 items の見出し | 見出し {value} が本文にない |
| empty-section | 違反 | 項目の ID | 見出し | 節 {value} に本文がない |
| missing-field | 違反 | 欄の名前 | なし | 欄 {location} がない |
| guideline-value | 違反 | 指針の番号 | 記載した値 | 指針 {location} の値 {value} は 3 個の値のどれでもない |

情報不足になる場合は、次のとおりである（[checks.md](checks.md)「情報不足の行」）。

| 場合 | message |
|---|---|
| 型が技術ドキュメントで、欄 ai_act がないか、欄の値が 3 個の値のどれでもない | 欄 ai_act がないので、技術ドキュメントの項目の集合を選べない。 |

実装の message は、欄の値が 3 個の値のどれでもない場合を、欄がない場合と区別しない。どちらの場合も、message は「欄 ai_act がない」と記載する。成果物の作者は、欄がなければ欄を追加し、欄があれば値を 3 個の値のどれかに修正する。

## 大規模言語モデルを判定者にした評価の記録

### 記録の形

[決定 43](../decisions.md) によると、評価の成果物は、次の 2 個を記録する。

- 位置を入れ替えた 2 回の判定
- 参照の解答

評価の記録は、共通の 4 個のキー（[checks.md](checks.md)「評価の記録」）に加えて、次のキーを有する（仮説）。

| キー | 内容 |
|---|---|
| judge | 判定するモデル $m_{\mathrm{j}}$ の名前 |
| evaluated | 評価されるモデル $m_{\mathrm{e}}$ の名前の列 |
| items | 設問の列。各要素は id と、正解があるときは answer を有する |
| judgments | 判定の列。各要素は item、first、second、winner、reference を有する |

first と second は、判定の指示に列挙した順の 2 個の答えである。winner は first、second、tie のどれかである。$\mathrm{pairs}(\delta)$ は、judgments の (item, first, second) の組の集合である。$\mathrm{ans}(\delta)$ は、answer の値が空でない設問の集合である。

nw-judge-swap と nw-judge-reference は、評価の記録のファイルそのものを審査する。nw-judge-consistency は $Q^{\varnothing}$ の検査で、記録を欄 results.ID.records に挙げた qmd を審査する。3 個の検査に必要なキーは、次の 2 組である。どれかのキーがないとき、判定の値は情報不足になる（[checks.md](checks.md)「評価の記録」）。

- 共通の 4 個のキー
- 上の表の 4 個のキー

$m_{\mathrm{j}}$ と $m_{\mathrm{e}}$ の系統は問わない（決定 43）。判定するモデルが自己の出力を優遇する偏りは、この記録を作成しても除けない（profiles/generalization.md「LLM で LLM を評価するときの記録」）。

### nw-judge-swap：位置を入れ替えた判定

```math
\psi_{\mathrm{swap}}(\delta) \iff \exists (i, x, x') \in \mathrm{pairs}(\delta) :\ (i, x', x) \notin \mathrm{pairs}(\delta)
```

| kind | 区分 | location | value | message |
|---|---|---|---|---|
| missing-swap | 違反 | 設問の id と、2 個の答え（{id}：{x}、{x'}） | なし | 設問 {id} で、{x'} を先にした判定がない |

### nw-judge-reference：参照の解答

```math
\psi_{\mathrm{ref}}(\delta) \iff \exists (i, x, x') \in \mathrm{pairs}(\delta) :\ i \in \mathrm{ans}(\delta) \ \land\ \text{判定の reference が空}
```

判定の reference がないときも、空として扱う。

| kind | 区分 | location | value | message |
|---|---|---|---|---|
| missing-reference | 違反 | 設問の id と、2 個の答え（{id}：{x}、{x'}） | なし | 設問 {id} の判定に参照の解答がない |

### nw-judge-consistency：2 回の判定の不一致

$w(i, x, x')$ は、判定の winner である。$\bar w$ は、first と second を入れ替え、tie をそのままにする写像である。2 回の判定が一致しない組の件数を、順序のない組 $\{x, x'\}$ ごとに 1 回計数する。1 回だけ計数するため、検査は、first の名前が second の名前より文字列の順で前にある判定だけを確認する。

```math
\hat v_q(\delta) = n_{\mathrm{inc}} = \#\bigl\{\, (i, \{x, x'\}) :\ (i, x, x'),\ (i, x', x) \in \mathrm{pairs}(\delta),\ w(i, x, x') \ne \bar w\bigl(w(i, x', x)\bigr) \,\bigr\}
```

量の名前は inconsistent である。compare は <= である。しきい値は成果物が記載する（決定 42）。一致しない組は、評価の結果で引き分けとして計数する（仮説）。

| kind | 区分 | location | value | message |
|---|---|---|---|---|
| inconsistent | なし | 記録のパス | $n_{\mathrm{inc}}$ | 両方の順の判定がある {組の数} 組のうち、2 回の判定が一致しない組は {n_inc} 件 |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-25 | 最初の版 |
| 2026-11-25 | 実装に合わせて修正した。NNEF の検査を nnef.load_graph にした。nw-format の location と message を修正した。nw-items の式に指針の値を追加した。情報不足の行を message の表にした。範囲に、このファイルの主題と、nw-judge-consistency を置く理由を記載した |
