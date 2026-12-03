---
name: waiso-for-neuralware
description: ニューラルウェアの成果物を作り、認証官に出す前に規格に沿って審査する。ニューラルウェアは、言語モデルと言語以外のモデルを含む。従来型以外のニューラルネットワークも含む。モデルのファイル（ONNX、NNEF、NIR）の形式を検査するときに使う。モデルカードや影響評価などの成果物を qmd で書き、項目を検査するときにも使う。評価の記録（JSON）を作り、記録から計算した量を、成果物が書いたしきい値と比べるときにも使う。量は、分類の指標や校正の誤差などである。大規模言語モデルを判定者にした評価の記録を検査するときにも使う。Neuralware の工程の表で、工程のレビュー（システム要求レビュー SRR から運用準備レビュー ORR まで）に出す成果物を準備するときにも使う。ニューラルウェアの Python のソースには、スキル waiso-for-software の規則と検査も当たる。審査の共通の手順はスキル waiso-auth に、規格のデータはスキル waiso にある。
---

# waiso-for-neuralware でニューラルウェアを審査する手順

waiso-for-neuralware は、ニューラルウェアのプロファイルである。分野の名前は NW である。ニューラルウェアは、次の AI を含む（決定 47）。

- 広義の言語モデル
- 言語以外のモデル。画像、音声、時系列、制御のモデルである
- 従来型以外のニューラルネットワーク。スパイキングニューラルネットワーク、低精度の演算のモデル、アナログのインメモリー計算のモデルである

waiso-for-neuralware は、waiso-for-software の上に作る（決定 38）。管理システムは、分野 NW が分野 SW に依存することを登録する。そのため、NW の成果物の審査では、次のものが Software との和になる。

- 検査：Software の検査と Neuralware の検査
- 型：Software の型と Neuralware の型
- 規則：分野が 0、SW、NW の規則。分野 0 は、全ての分野を表す

次のものは、Software のプロファイルが規定する。手順は、スキル waiso-for-software にある。

- 言語のアダプター
- 重要度の分類
- ECSS のレビューの列

スキル waiso-auth には、次の手順がある。

- 成果物の型の決定の方法
- 判定の値
- 所見の分類と扱い
- 提出の条件
- レビューを通る条件

規格の一覧、和訳、用語集、規則の表を読む手順は、スキル waiso にある。

パスは全て、WASo-JP のリポジトリーのルートからの相対パスである。設計の理由は、次のファイルにある。

- docs/waiso-auth/neuralware/formalization.md：Neuralware のプロファイルの規格、Software との関係、成果物の型、検査の一覧、工程
- docs/waiso-auth/neuralware/checks.md：検査に共通する規定。ツール、判定の値、規則のパラメーター、評価の記録の形
- docs/waiso-auth/neuralware/artifact-checks.md：成果物と記録の形を見る 5 個の検査
- docs/waiso-auth/neuralware/metrics.md：記録から量を計算する 9 個の検査と、量の名前
- docs/waiso-auth/neuralware/process.md：Neuralware の工程と成果物の表
- docs/waiso-auth/formalization/review.md の「成果物が書くしきい値」：欄 thresholds と results、判定の値の式
- docs/waiso-auth/decisions.md の決定 35、38、40、42、43、47：規格、Software との関係、工程、しきい値、判定するモデル、範囲

実装は src/WAISO-harness/waiso_for_neuralware にある。モジュールの一覧は、src/WAISO-harness/waiso_for_neuralware/README.md にある。サブエージェントは、src/WAISO-harness のファイルを変えない。

## 略語

| 略語 | 元の用語 |
|---|---|
| ONNX | Open Neural Network Exchange |
| NNEF | Neural Network Exchange Format。Khronos Group の形式 |
| NIR | Neuromorphic Intermediate Representation |
| HDF5 | 階層を持つデータのファイルの形式（Hierarchical Data Format version 5） |
| ECE、MCE | 校正の誤差（Expected Calibration Error）と、その最大値（Maximum Calibration Error） |
| ASR | 攻撃の成功率（Attack Success Rate） |
| SQNR | 信号対量子化雑音比（Signal-to-Quantization-Noise Ratio） |
| mCE | 破損の誤差の平均（mean Corruption Error） |
| DPD | 選択率の差（Demographic Parity Difference） |
| DPR | 選択率の比（Demographic Parity Ratio） |
| EOD | 均等オッズの差（Equalized Odds Difference） |
| LLM | 大規模言語モデル（Large Language Model） |
| AISI | AI セーフティ・インスティテュート |
| npy | NumPy が配列を保存するファイルの形式 |
| hai | 人と AI の相互作用（Human-AI Interaction）。Amershi ら 2019 は、この相互作用の設計の指針を 18 個規定した。指針の番号は G1〜G18 である |
| SRR | システム要求レビュー（System Requirements Review） |
| PDR | 基本設計レビュー（Preliminary Design Review） |
| CDR | 詳細設計レビュー（Critical Design Review） |
| QR | 適格性確認レビュー（Qualification Review） |
| AR | 受入れレビュー（Acceptance Review） |
| ORR | 運用準備レビュー（Operational Readiness Review） |
| ECSS | 欧州宇宙標準化協力機構（European Cooperation for Space Standardization） |
| qmd | Quarto が読む Markdown のファイルの形式（Quarto Markdown） |

## 成果物の型

Neuralware の成果物の型は、次の 11 個である（docs/waiso-auth/neuralware/formalization.md の「成果物の形式と型」）。型の名前は、Software と Design の型の名前と重ならない。

| 型 | 形式 | 決定の方法 |
|---|---|---|
| モデル | ONNX（.onnx）、NNEF（graph.nnef とテンソルのファイル）、NIR（.nir。HDF5） | 拡張子 .onnx、.nnef、.nir。NNEF では、graph.nnef を成果物のファイルにする |
| 評価の記録 | JSON | 拡張子が .json で、共通の 4 個のキーを持つ JSON のオブジェクト |
| 獲得した知識の記述 | qmd | YAML の type |
| データの記録 | qmd | YAML の type |
| モデルカード | qmd か markdown。Hugging Face のモデルカード（README.md）を含む | YAML の type |
| モデルの評価の報告書 | qmd | YAML の type |
| レッドチーミングの報告書 | qmd | YAML の type |
| リスク管理の記述 | qmd | YAML の type |
| 影響評価 | qmd | YAML の type |
| 技術ドキュメント | qmd | YAML の type |
| 継続的妥当性確認の記録 | qmd | YAML の type |

ニューラルウェアの成果物にある Python のソースの型は、Software の型「ソースコード」である。`waiso_check` に domain="NW" を指定すると、そのソースの分野は NW になり、SW と NW の規則が当たる。重要度の分類の記録には、モデルのファイルのパスも units に書く。

## 評価の記録

評価の記録は、JSON のオブジェクトである。記録は、YAML のヘッダーを持たない。記録の値は、その記録を欄 results.ID.records に挙げた qmd の成果物で判定する。

全ての評価の記録は、次の 4 個のキーを持つ（docs/waiso-auth/neuralware/checks.md の「評価の記録」）。

| キー | 内容 |
|---|---|
| recorded | 記録した日（YYYY-MM-DD） |
| target | 評価した成果物の識別番号と改訂の記号 |
| tool、tool_version | 評価に使ったツールの名前と版 |

1. 記録に書くパスは、記録のファイルのディレクトリーからの相対パスにする。
2. 評価の結果を表すキーは、検査ごとに違う。キーは、docs/waiso-auth/neuralware/metrics.md と artifact-checks.md の検査ごとの節にある。
3. 記録は、作った後に内容を変えない。評価を再実行したときは、新しい記録のファイルを作る。

読めない記録と、キーのない記録の規則は、判定の値が情報不足になる。

### LLM を判定者にした評価の記録

LLM で答えを判定した評価では、位置を入れ替えた 2 回の判定と、参照の解答を記録する（決定 43）。記録は、共通の 4 個のキーに加えて、次のキーを持つ。判定するモデルの系統は問わない。

| キー | 内容 |
|---|---|
| judge | 判定するモデルの名前 |
| evaluated | 評価されるモデルの名前の列 |
| items | 設問の列。各要素は id と、正解があるときは answer を持つ |
| judgments | 判定の列。各要素は item、first、second、winner、reference を持つ。winner は first、second、tie のどれかである |

## 成果物の YAML の欄

### 欄 thresholds と results

Neuralware の量には、規格と論文に合否のしきい値の数値がない。そのため、成果物が、評価の前にしきい値を書く（決定 42）。成果物は、qmd の YAML のヘッダーの欄 thresholds と results に、規則の ID ごとに値を書く（docs/waiso-auth/formalization/review.md の「成果物の YAML のヘッダー」）。

| 欄 | 形 | 内容 |
|---|---|---|
| thresholds.ID.value | 数 | しきい値 |
| thresholds.ID.written | 日付（YYYY-MM-DD） | しきい値を書いた日付 |
| results.ID.value | 数 | 成果物が書いた値 |
| results.ID.records | パスの列 | 評価の記録のファイル。パスは成果物のディレクトリーからの相対パスである |
| results.ID.evaluated | 日付（YYYY-MM-DD） | 評価の記録の最初の日付 |

ID は、規則の表の ID の列の値である。

```yaml
thresholds:
  NW-ECE-01:
    value: 0.05
    written: 2026-11-20
results:
  NW-ECE-01:
    value: 0.043
    records: [logs/ece.json]
    evaluated: 2026-11-21
```

検査は、記録から値を再計算し、次の順で判定の値を決定する。

| 判定の値 | 条件 |
|---|---|
| 情報不足 | しきい値、書いた日付、成果物の値、評価の日付のどれかがない。又は、records が空か、records のファイルがない |
| 違反 | 成果物の値と再計算した値の差が、許容幅 tolerance を超える。又は、再計算した値がしきい値を満たさない。又は、しきい値を書いた日付が評価の日付より後である |
| 合格 | それ以外 |

しきい値は、評価の前に書く。評価の後にしきい値を書くと、違反になる。

### 欄 items と、型ごとの欄

nw-items は、成果物の項目があるかを見る。成果物は、YAML のヘッダーの欄 items に、項目の ID ごとに、その項目を書いた節の見出しを書く。見出しの節は、本文に置き、空にしない。

| 型 | 項目の ID | 出典 |
|---|---|---|
| モデルカード | MC-1〜MC-9 | Mitchell ら 2019 |
| データの記録 | DS-1〜DS-7 | Gebru らのデータシート |
| 影響評価 | IA-6.2〜IA-6.9 | ISO/IEC 42005 の 6.2〜6.9 |
| 技術ドキュメント（高リスクの AI システム） | IV-1〜IV-9 | AI 法の附属書 IV |
| 技術ドキュメント（汎用 AI モデル） | XI-1、XI-2 | AI 法の附属書 XI |
| 技術ドキュメント（システミックリスクのある汎用 AI モデル） | XI-1〜XI-4 | AI 法の附属書 XI |
| レッドチーミングの報告書 | RT-1〜RT-8 | AISI のレッドチーミング手法ガイドの別添 2 |
| モデルの評価の報告書 | EV-1〜EV-5 | AI 法の附属書 IV の 2(g) |

項目の名前は、docs/waiso-auth/neuralware/artifact-checks.md の「項目の集合」にある。型によっては、次の欄も書く。

| 欄 | 書く成果物 | 値 |
|---|---|---|
| ai_act | 技術ドキュメント | high-risk、gpai、gpai-systemic のどれか。項目の集合を選択する |
| license、model-index | モデルカード | ライセンスと、Hugging Face のモデルカードの評価の結果 |
| interactive、hai | 人と対話するシステムを評価した報告書 | interactive を true にし、hai に指針 G1〜G18 ごとに「適用」「違反」「対象外」のどれかを書く |

nw-items は、項目があるかだけを見る。内容が十分かは、Neuralware の規則のうち、判定者がエディター（L）か人間（H）の規則で判定する。

## 検査

1. `waiso_check(path, target, domain="NW")` を呼ぶ。path は、リポジトリーのルートからの相対パスである。target は、拡張子と YAML の type で型が決定されないときの型である。domain は、審査する分野である。
2. 結果の所見を、スキル waiso-auth の「審査」の手順で読み、成果物か記録を修正する。
3. 評価を再実行したときは、新しい記録のファイルを作り、手順 1 から繰り返す。

Neuralware の検査は、次の 14 個である（src/WAISO-harness/waiso_for_neuralware/checks/README.md）。規則の表の「検査」の列が、この名前を指す。

| 検査 | 対象の型 | 違反の条件 | しきい値 |
|---|---|---|---|
| nw-format | モデル | 形式の検査のツールが誤りを返す | なし |
| nw-items | モデルカード、データの記録、影響評価、技術ドキュメント、レッドチーミングの報告書、モデルの評価の報告書 | 項目、見出し、節の本文、欄のどれかがない | なし |
| nw-judge-swap | 評価の記録 | 位置を入れ替えた判定がない組がある | なし |
| nw-judge-reference | 評価の記録 | 正解がある設問の判定に、参照の解答がない | なし |
| nw-judge-consistency | 評価の記録を records に挙げた qmd | 2 回の判定が一致しない件数がしきい値を超える | 成果物が書く |
| nw-classification | 同上 | ISO/IEC TS 4213 の指標がしきい値を満たさない | 成果物が書く |
| nw-ece | 同上 | ECE か MCE がしきい値を満たさない | 成果物が書く |
| nw-asr | 同上 | ASR がしきい値を満たさない | 成果物が書く |
| nw-fairness | 同上 | 公平性の指標（DPD、DPR、EOD）がしきい値を満たさない | 成果物が書く |
| nw-quantization | 同上 | SQNR、正規化 L2 誤差、アナログの計算の精度がしきい値を満たさない | 成果物が書く |
| nw-ratio | 同上 | 参照モデルに対する比がしきい値を満たさない | 成果物が書く |
| nw-robustness | 同上 | mCE がしきい値を満たさない | 成果物が書く |
| nw-neurobench | 同上 | NeuroBench の量がしきい値を満たさない | 成果物が書く |
| nw-energy | 同上 | 推論ごとのエネルギーがしきい値を満たさない | 成果物が書く |

全ての検査の規則の判定者は、プログラムの検査（P）である。判定者の記号は、スキル waiso-auth の「規則の状態と判定者」の表による。

### 規則のパラメーター

成果物がしきい値を書く 10 個の検査の規則は、パラメーターの JSON に次のキーを持つ。

| キー | 値 |
|---|---|
| threshold | 文字列 artifact。成果物がしきい値を書く印 |
| compare | 文字列 <= か >= |
| tolerance | 0 以上の数。成果物の値と再計算した値の差の許容幅 |
| metric | 検査が計算する量の名前（例：ece、mce、dpd、sqnr、l2）。名前は metrics.md の各検査の節にある |
| of | nw-ratio の規則だけが持つ。比の分子にする規則の ID |

1 個の検査は、量ごとに別の規則を持つ。例えば、nw-ece は、metric が ece の規則と、metric が mce の規則を持つ。

### 外部のツール

検査は、外部のライブラリーを使うスクリプト（src/WAISO-harness/waiso_for_neuralware/jobs）を、uv の一時的な環境で実行する。版は、runner.py の PINS で固定する。

| スクリプト | ライブラリー | 使う検査 |
|---|---|---|
| formats.py | onnx、nir、nnef | nw-format |
| fairness.py | fairlearn | nw-fairness |
| arrays.py | NumPy、onnx | nw-quantization、nw-neurobench |

量子化の誤差と NeuroBench の量は、NumPy で計算する。PyTorch と neurobench は入れない。NeuroBench の量は、ONNX のモデルが初期値に持つ重みと、層ごとに記録した入力の活性（npy。形は時刻 × 入力）から計算する。

## 工程

1. `waso_organize_plan(root, model="waiso-neuralware")` で、プロジェクトを Neuralware の工程の表に登録する。
2. docs/waiso-auth/neuralware/process.md の「成果物の表」で、各成果物を出すレビューと、求める成熟度を読む。
3. 成果物の状態を、スキル waiso-auth の「工程とレビュー」の手順で進める。

レビューの列と、各レビューで承認するファイルは、Software と同じである（スキル waiso-for-software の「工程」）。ISO/IEC 5338 が追加した 3 個の工程の成果物は、次のレビューで Baseline にする（決定 40）。

| 工程 | レビュー |
|---|---|
| 知識獲得（6.4.7） | PDR |
| AI データエンジニアリング（6.4.8） | PDR |
| 継続的妥当性確認（6.4.14） | ORR |

成果物の表は 36 行である。25 行は、Software の表の行である。11 行は、Neuralware の成果物である。

| 記号 | 成果物 |
|---|---|
| KNOW | 獲得した知識の記述 |
| DATR | データの記録 |
| MODL | モデル（ONNX、NNEF、NIR） |
| MCRD | モデルカード |
| EVLR | モデルの評価の報告書 |
| EVLG | 評価の記録（JSON） |
| REDR | レッドチーミングの報告書 |
| RISK | リスク管理の記述 |
| IMPA | 影響評価 |
| TDOC | 技術ドキュメント |
| CVAL | 継続的妥当性確認の記録 |

EVLG と CVAL は記録なので、作った後に内容を変えない。各レビューでは、新しい版の記録を別のファイルとして作る。
