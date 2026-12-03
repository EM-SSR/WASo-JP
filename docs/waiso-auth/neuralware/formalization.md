# プロファイル Neuralware の定式化

## 範囲

このファイルは、waiso-for-neuralware が提供するプロファイル $\Pi_{\text{NW}}$ を規定する。$\Pi_{\text{NW}}$ は、Software のプロファイル $\Pi_{\text{SW}}$ の上に作成する（決定 38）。次のものは、Software のプロファイルが規定する。このファイルは、これらを再び記述せず、[software/](../software/README.md) のファイルを参照する。

- 言語のアダプター
- 重要度の分類
- ECSS のレビューの列

ニューラルウェアは、次の AI を含む（決定 47）。

- 広義の言語モデル
- 言語以外のモデル。画像、音声、時系列、制御のモデルである
- 従来型以外のニューラルネットワーク。スパイキングニューラルネットワーク、低精度の演算のモデル、アナログのインメモリー計算のモデルである

「決定 N」は [decisions.md](../decisions.md) の決定である。調査と決定のどちらにもない主張は、文の後に「（仮説）」を付ける。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [formalization/README.md](../formalization/README.md)、[profiles/generalization.md](../profiles/generalization.md) | 記号の表 |
| [formalization/tree.md](../formalization/tree.md)、[formalization/review.md](../formalization/review.md) | プロファイルの組、型の決定の方法、審査の式、成果物が記載するしきい値 |
| [software/formalization.md](../software/formalization.md) | $\Pi_{\text{SW}}$ の式 |
| [checks.md](checks.md)、[artifact-checks.md](artifact-checks.md)、[metrics.md](metrics.md)、[process.md](process.md) | 検査の規定とツール、工程と成果物の表 |
| [neuralware-standards](../survey/neuralware-standards.md)、[neuralware-models](../survey/neuralware-models.md) | 材料の調査 |

## 記号

| 記号 | 意味 |
|---|---|
| $\mathrm{Fmt}'_{\text{NW}}$、$\Delta'_{\text{NW}}$ | Neuralware だけの形式と、Neuralware だけの成果物の集合 |
| $\mathit{fmt}(\delta)$ | モデルのファイル $\delta$ の交換の形式。値は ONNX、NNEF、NIR のどれかである |
| $\mathcal{I}(y)$ | 型 $y$ の成果物が有する項目の集合 |
| $P_{\mathrm{AI}}$ | ISO/IEC 5338 が追加した 3 個の工程の集合 |
| $m_{\mathrm{e}}$、$m_{\mathrm{j}}$ | 評価されるモデルと、評価の中で判定するモデル |

## 略語

| 略語 | 元の用語 |
|---|---|
| ONNX | Open Neural Network Exchange |
| NNEF | Neural Network Exchange Format。Khronos Group の形式 |
| NIR | Neuromorphic Intermediate Representation |
| HDF5 | 階層を有するデータのファイルの形式（Hierarchical Data Format version 5） |
| JSON | データの交換の形式（JavaScript Object Notation） |
| qmd | Quarto が参照する Markdown のファイルの形式（Quarto Markdown） |
| YAML | qmd のヘッダーに使用するデータの形式（YAML Ain't Markup Language） |
| SNN | スパイキングニューラルネットワーク（Spiking Neural Network） |
| ECE、MCE | 校正の誤差（Expected Calibration Error）と、その最大値（Maximum Calibration Error） |
| ASR | 攻撃の成功率（Attack Success Rate） |
| SQNR | 信号対量子化雑音比（Signal-to-Quantization-Noise Ratio） |
| mCE | 破損の誤差の平均（mean Corruption Error） |
| LLM | 大規模言語モデル（Large Language Model） |
| NIST、AISI | 米国国立標準技術研究所、AI セーフティ・インスティテュート |
| OBP | ISO の試し読みのサイト（Online Browsing Platform） |
| SRR〜ORR、RB〜OP、PAF | ECSS（欧州宇宙標準化協力機構）のレビューとファイル（[software/formalization.md](../software/formalization.md)「略語」） |

## 規格

$\mathcal{S}'_{\text{NW}}$ は、決定 35 の規格と資料に、決定 47 で追加する規格と資料を合わせたものである。決定 35 の規格と資料は、次の表のとおりである。版と価格は、[neuralware-standards](../survey/neuralware-standards.md)「規格とフレームワークの版、価格、無料の範囲」にある。

| 群 | 全文が無料の資料 | 有料の規格 |
|---|---|---|
| 概念と工程 | ISO/IEC 22989 | ISO/IEC 5338、23053、12792 |
| 管理とリスク | NIST AI 100-1、NIST AI 600-1、規則 (EU) 2024/1689（AI 法）、総務省の AI 事業者ガイドライン | ISO/IEC 42001、23894、42005、TR 24027、TR 24028、TR 5469 |
| 品質とデータ | なし | ISO/IEC 25059、5259-1〜-5 |
| 評価と頑健性 | NIST AI 100-2 E2025、AISI の評価観点ガイド、AISI のレッドチーミング手法ガイド | ISO/IEC TS 4213、TR 24029-1、24029-2、TS 8200 |

決定 47 は、言語以外のモデルと従来型以外のニューラルネットワークの規格も使用するとする。そこで、[neuralware-models](../survey/neuralware-models.md)「規格と資料の一覧」から、次の規格と資料を追加する（仮説）。

| 対象 | 規格と資料 | 状態 |
|---|---|---|
| 機械学習の品質の評価 | ISO/IEC TS 25058、TR 24372、TR 17903 | 発行済み |
| 知覚の AI の安全 | ISO 21448、ISO/PAS 8800 | 発行済み |
| 頑健性 | ISO/IEC 24029-3、IEEE 3129 | 24029-3 は案 |
| 環境への影響 | ISO/IEC TR 20226 | 発行済み |
| 機械学習の算術の形式 | IEEE P3109 | 案 |
| モデルの交換の形式 | ONNX 1.23.2、NNEF 1.0.5、NIR v1.0.8 | 全文が無料 |
| ベンチマークの規則 | MLPerf Inference の規則（2026-08-20 の版）、NeuroBench（Yik ら 2025） | 全文が無料 |

全ての規格と資料で $\pi(s) = \text{可}$ である。根拠は、発行元ごとに、次の決定である。

- ISO の規格：決定 1
- NIST の資料：決定 18
- ほかの発行元の資料：決定 37

本文を買う規格はない（決定 35 の $B_{\text{NW}} = \emptyset$）。有料の規格では、OBP の試し読み（決定 36）で参照した箇条から規則を作成する。

## Software との関係

プロファイルの依存の辺は $E_\Pi = \{(\text{NW},\ \text{SW})\}$ で、$\mathrm{anc}(\text{NW}) = \{\text{SW}\}$ である（決定 38）。Neuralware の審査で使用する次のものは、Software との和である（[profiles/generalization.md](../profiles/generalization.md)「プロファイルの間の依存」）。

- 検査
- 型
- 規則

```math
K_{\text{NW}} = K_0 \cup K'_{\text{SW}} \cup K'_{\text{NW}}, \qquad
Y^{*}_{\text{NW}} = Y_{\text{SW}} \cup Y_{\text{NW}}, \qquad
Q_{\text{NW}} = Q_0 \cup Q'_{\text{SW}} \cup Q'_{\text{NW}}
```

$\Pi_{\text{NW}}$ の各要素は、次のとおりである。

```math
\Pi_{\text{NW}} = \bigl(\text{NW},\ \mathrm{Fmt}_{\text{SW}} \cup \mathrm{Fmt}'_{\text{NW}},\ Y_{\text{NW}},\ K'_{\text{NW}},\ \Phi_{\text{SW}},\ \Delta_{\text{SW}} \cup \Delta'_{\text{NW}},\ \emptyset\bigr), \qquad
Y_{\text{NW}} \cap Y_{\text{SW}} = \emptyset
```

| 要素 | 値 | Software との関係 |
|---|---|---|
| $\mathrm{Fmt}_{\text{NW}}$ | Software の形式に、モデルのファイル、評価の記録（JSON）、Neuralware の qmd を追加する | 和 |
| $Y_{\text{NW}}$ | 「成果物の形式と型」の節の 11 個の型 | 互いに素 |
| $K'_{\text{NW}}$ | 「検査」の節の 14 個の検査 | $K_{\text{NW}}$ は $K'_{\text{SW}}$ を含む |
| $\Phi_{\text{NW}}$ | $\Phi_{\text{SW}}$ | 同じ列 |
| $\Delta_{\text{NW}}$ | Software の 25 行に、Neuralware の 11 行を追加する（[process.md](process.md)） | 和 |
| $\Theta^{0}_{\text{NW}}$ | 空 | Software の規則は $\Theta^{0}_{\text{SW}}$ を使用する |

$\Theta^{0}_{\text{NW}}$ が空である理由は、次のとおりである。調査で参照した規格と論文は、Neuralware の量に合否のしきい値を数値で規定しない（neuralware-standards「結論」、neuralware-models「結論」）。そのため、Neuralware の全てのしきい値を、成果物が評価の前に記載する（決定 42）。MLPerf の規則にある比の値は、成果物が選べる値の例である。

Neuralware の成果物にある Python のソースの型は、Software の型「ソースコード」である。この成果物の分野は、[formalization/tree.md](../formalization/tree.md) の $d(\delta)$ の式で NW になる。Software の検査と規則が、このソースに該当する。

重要度の分類 $c(x)$ は、[software/formalization.md](../software/formalization.md)「重要度の分類」の式で決定する。モデルのファイルも、ちょうど 1 個のコンポーネントに属する（仮説）。分類の記録の欄 units に、モデルのファイルのパスを記載する。

## 成果物の形式と型

$\mathrm{type}(\delta)$ は、[formalization/tree.md](../formalization/tree.md)「成果物の型と、適用する規則」の方法で決定する。qmd と markdown の型は、YAML のヘッダーにある type の値で決定する。型の名前は、Software と Design の型の名前と重ならないようにした。

| 型 $y \in Y_{\text{NW}}$ | 形式 | 決定の方法 |
|---|---|---|
| モデル | ONNX（.onnx。protobuf の 1 ファイル）、NNEF（graph.nnef とテンソルのバイナリーのファイル）、NIR（.nir。HDF5 のファイル） | 拡張子。拡張子が $\mathit{fmt}(\delta)$ も決定する |
| 評価の記録 | JSON | 拡張子が .json で、内容が共通の 4 個のキー（recorded、target、tool、tool_version）を全て有する JSON のオブジェクトである（[checks.md](checks.md)「評価の記録」） |
| 獲得した知識の記述 | qmd | YAML の type |
| データの記録 | qmd。データシートの 7 節を有する | 同上 |
| モデルカード | qmd か markdown。Hugging Face のモデルカード（README.md）を含む | 同上 |
| モデルの評価の報告書 | qmd | 同上 |
| レッドチーミングの報告書 | qmd | 同上 |
| リスク管理の記述 | qmd | 同上 |
| 影響評価 | qmd | 同上 |
| 技術ドキュメント | qmd。AI 法の附属書 IV か XI の項目を有する | 同上 |
| 継続的妥当性確認の記録 | qmd | 同上 |

評価の記録は、YAML のヘッダーを有しない。評価の記録の値は、その記録を欄 records に挙げた qmd の成果物で判定する（[formalization/review.md](../formalization/review.md)「規則の表のパラメーターの列」）。nw-judge-swap と nw-judge-reference の 2 個の検査は、評価の記録のファイルそのものを審査する。

## 検査

$K'_{\text{NW}}$ は、次の 14 個の検査からなる。$\psi_q$ が真のとき、成果物は規則 $q$ に違反する。検査ごとの次のことは、「規定する場所」の列のファイルにある。

- 入力
- 式
- しきい値の扱い
- 指摘の形（kind、location、value、message）


| 検査 | 入力 | $\psi_q$ | 規定する場所 |
|---|---|---|---|
| nw-format | モデル | 形式の検査のツールが誤りを返す | [artifact-checks.md](artifact-checks.md) |
| nw-items | モデルカード、データの記録、影響評価、技術ドキュメント、レッドチーミングの報告書、モデルの評価の報告書 | $\mathcal{I}(y)$ の項目がない | 同上 |
| nw-judge-swap | 評価の記録 | 位置を入れ替えた判定がない組がある | 同上 |
| nw-judge-reference | 同上 | 参照の解答がない判定がある | 同上 |
| nw-judge-consistency | 評価の記録を欄 results.ID.records に挙げた qmd | 2 回の判定が一致しない件数がしきい値を超える | 同上 |
| nw-classification | 同上 | ISO/IEC TS 4213 の指標がしきい値を満たさない | [metrics.md](metrics.md) |
| nw-ece | 同上 | ECE か MCE がしきい値を満たさない | 同上 |
| nw-asr | 同上 | ASR がしきい値を満たさない | 同上 |
| nw-fairness | 同上 | 公平性の指標がしきい値を満たさない | 同上 |
| nw-quantization | 同上 | SQNR、正規化 L2 誤差、アナログの計算の精度がしきい値を満たさない | 同上 |
| nw-ratio | 同上 | 参照モデルに対する比がしきい値を満たさない | 同上 |
| nw-robustness | 同上 | mCE がしきい値を満たさない | 同上 |
| nw-neurobench | 同上 | NeuroBench の量がしきい値を満たさない | 同上 |
| nw-energy | 同上 | 推論ごとのエネルギーがしきい値を満たさない | 同上 |

次の 4 個の検査は、しきい値を有しない。

- nw-format
- nw-items
- nw-judge-swap
- nw-judge-reference

ほかの 10 個の検査の規則は、[formalization/review.md](../formalization/review.md)「成果物が書くしきい値」の $Q^{\varnothing}$ の規則である。検査は、記録から値 $\hat v_q(\delta)$ を計算する。管理システムは、成果物が記載した値 $v_q(\delta)$ と $\hat v_q(\delta)$ を比べる。そして、$\hat v_q(\delta)$ をしきい値 $\theta_q(\delta)$ と比べる（決定 42）。全ての検査は $\eta^{\circ}(q) = P$ である。成果物の内容が十分かどうかは、Neuralware の L か H の規則で判定する（仮説）。

決定 43 で、判定するモデル $m_{\mathrm{j}}$ の系統は問わない。nw-judge-swap と nw-judge-reference は、[profiles/generalization.md](../profiles/generalization.md) の $\psi_{\mathrm{swap}}$ と $\psi_{\mathrm{ref}}$ である。

## 工程と成果物

$\Phi_{\text{NW}}$ は $\Phi_{\text{SW}}$ である（[software/formalization.md](../software/formalization.md)「工程と成果物」）。工程の集合は、Software の工程に、ISO/IEC 5338 が追加した 3 個の工程を追加したものである（neuralware-standards「ソフトウェアの工程との関係」）。

```math
\Phi_{\text{NW}} = (\text{SRR},\ \text{PDR},\ \text{CDR},\ \text{QR},\ \text{AR},\ \text{ORR}), \qquad
P_{\text{NW}} = P_{\text{SW}} \cup P_{\mathrm{AI}}, \qquad
\kappa_{\text{NW}}|_{P_{\text{SW}}} = \kappa_{\text{SW}}
```

```math
P_{\mathrm{AI}} = \{\text{知識獲得 (6.4.7)},\ \text{AI データエンジニアリング (6.4.8)},\ \text{継続的妥当性確認 (6.4.14)}\}
```

知識獲得と AI データエンジニアリングの成果物は PDR で、継続的妥当性確認の成果物は ORR で承認する（決定 40）。成果物 $\delta$ を作成する工程を $p(\delta)$ と記載する。承認は、成果物を Baseline にすることである。

```math
\kappa_{\text{NW}}(\text{知識獲得}) = \kappa_{\text{NW}}(\text{AI データエンジニアリング}) = \text{PDR}, \qquad
\kappa_{\text{NW}}(\text{継続的妥当性確認}) = \text{ORR}
```

```math
p(\delta) \in P_{\mathrm{AI}} \ \Rightarrow\ \mu^{*}\bigl(\delta,\ \kappa_{\text{NW}}(p(\delta))\bigr) = \text{Baseline}
```

各レビューで承認するファイル $\mathrm{appr}(k)$ は、Software と同じである。Neuralware の成果物は、ECSS-E-ST-40C の表 A-1 にない。そこで、各成果物を追加するファイル $\mathrm{file}(\delta)$ を、[process.md](process.md)「レビューと成熟度を選択した理由」で決定した（仮説）。Software と同じく、Neuralware の行は、成果物のファイルを承認するレビューにだけ、成熟度の値を有する。

```math
\delta \in \Delta'_{\text{NW}},\ \mu^{*}(\delta, k) \text{ がある} \ \Rightarrow\ \mathrm{file}(\delta) \in \mathrm{appr}(k)
```

Neuralware の成果物は解析の報告書を含まないので、$\nu(\delta, k) = 0$ である。レビューを通る条件は、[formalization/review.md](../formalization/review.md)「レビューを通る条件」の $\mathrm{pass}_{\text{NW}}(k)$ である。

## 確認する点

- ISO/IEC 5338 が変えた、15288 の工程
- ISO/IEC 42001 の附属書 A にある管理策の全文
- ISO/IEC TS 4213 の箇条 6 と 7（多クラスと多ラベルの指標、有意性の検定）
- ISO/IEC 24029-2 の 4 個の性質の式
- 獲得した知識の記述、リスク管理の記述、継続的妥当性確認の記録が有する項目
- 規格のドキュメントを審査するとき、LLM の判定者の判定が偏るか

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-25 | 最初の版 |
| 2026-11-25 | 実装に合わせて修正した。評価の記録の型を、拡張子 .json と共通の 4 個のキーで決定するようにした。nw-judge-consistency の入力を qmd にした |
