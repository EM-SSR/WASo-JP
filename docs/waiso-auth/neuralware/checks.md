# プロファイル Neuralware の検査に共通する規定

## 範囲

このファイルは、$K'_{\text{NW}}$ の 14 個の検査に共通する、次の事項を規定する。

- ツール
- 指摘の形と判定の値
- 規則のパラメーター
- 評価の記録の形

検査ごとの規定は、次の 2 個のファイルにある。

- [artifact-checks.md](artifact-checks.md)：成果物と記録の構造を確認する 5 個の検査
- [metrics.md](metrics.md)：評価されるモデルの性能を表す量を、記録から計算する 9 個の検査

2 個のファイルは、検査ごとに、次のことを記載する。

- 入力と、取り出す値
- 式
- しきい値の扱い
- 指摘の形（kind、location、value、message）
- 情報不足になる場合と、その message

$K_{\text{NW}}$ は、Software の検査 $K'_{\text{SW}}$ も含む（[決定 38](../decisions.md)）。Software の検査は、[software/formalization.md](../software/formalization.md)「検査」にある。調査と決定のどちらにもない主張は、文の後に「（仮説）」を付ける。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [formalization.md](formalization.md) | 記号、成果物の型、検査の表 |
| [decisions.md](../decisions.md) | ユーザーの決定。決定 38 を使用する |
| [software/formalization.md](../software/formalization.md) | Software の検査 |
| [formalization/tree.md](../formalization/tree.md) | 検査の行の形 |
| [design/checks.md](../design/checks.md) | 判定の値を決定する順 |
| [artifact-checks.md](artifact-checks.md)、[metrics.md](metrics.md) | 検査ごとの規定 |
| [formalization/review.md](../formalization/review.md) | 判定の値の式と、成果物が記載するしきい値 |
| [neuralware-standards](../survey/neuralware-standards.md)、[neuralware-models](../survey/neuralware-models.md) | 式とツールの調査 |

## 略語

略語を置くファイルは、次のように決定する。

- プロファイルの全体で使用する略語：formalization.md の「略語」の表。JSON、YAML、LLM（大規模言語モデル）は、この表にある
- 検査の規定の 3 個のファイル（checks.md、artifact-checks.md、metrics.md）だけで使用する略語：次の表

| 略語 | 元の用語 | 使用するファイル |
|---|---|---|
| IR | ONNX の中間表現（Intermediate Representation） | artifact-checks.md |
| DPD、DPR、EOD | 選択率の差（Demographic Parity Difference）、選択率の比（Demographic Parity Ratio）、均等オッズの差（Equalized Odds Difference） | metrics.md |
| TPR、FPR | 真陽性率（True Positive Rate）、偽陽性率（False Positive Rate） | metrics.md |
| FP32、FP16 | 32 ビットと 16 ビットの浮動小数点数 | metrics.md |
| npy | NumPy が配列を保存するファイルの形式 | metrics.md |
| MAC、AC | 積和（Multiply-Accumulate）、加算（Accumulate） | metrics.md |
| SynOps | シナプスの演算の数（Synaptic Operations） | metrics.md |
| CFR | 米国連邦規則集（Code of Federal Regulations） | metrics.md |

## ツール

検査のうち 4 個は、外部のライブラリーを使用するスクリプトを、uv で作成する Python 3.12 の環境で実行する。スクリプトは、src/WAISO-harness/waiso_for_neuralware/jobs にある。ライブラリーの版は、同じディレクトリーの runner.py の PINS が固定する。次の表は、PINS と同じ版を記載する。版を変えるときは、PINS とこの表を同時に修正する。

| スクリプト | ライブラリー | 版 | ライセンス | 使用する検査 |
|---|---|---|---|---|
| formats.py | onnx | 1.23.2 | Apache-2.0 | nw-format |
| formats.py | nnef（NNEF-Tools のパーサー） | 1.0.10 | Apache-2.0 | nw-format |
| formats.py | nir | 1.0.8 | BSD-3-Clause | nw-format |
| fairness.py | fairlearn | 0.15.0 | MIT | nw-fairness |
| arrays.py | numpy | 2.5.5 | BSD-3-Clause（仮説） | nw-quantization、nw-neurobench |
| arrays.py | onnx | 1.23.2 | Apache-2.0 | nw-neurobench（モデルの重みを参照する） |

numpy 以外のライブラリーの版は、調査が 2026-11-24 に GitHub で確認した最新の版と同じである（neuralware-standards「ツール」、neuralware-models「ツール」）。arrays.py は、nw-quantization と nw-neurobench の量を、metrics.md の式で、NumPy を使用して計算する。この 2 個の検査は、PyTorch と、PyTorch の上に作成したライブラリー（neurobench と snnTorch）を使用しない。

ほかの検査は、ハーネスの Python で JSON と YAML を参照し、式を計算する。

## 指摘の形と判定の値

検査は、[formalization/tree.md](../formalization/tree.md) の形で行を返す。

```math
K'_{\text{NW}}(\mathit{name}) : (\mathit{path},\ \theta) \mapsto (\mathit{kind},\ \mathit{location},\ \mathit{value},\ \mathit{message})^{*}
```

各検査の指摘の表で、kind の列は指摘の種類の名前である。「区分」の列は、その行が違反に該当するかを示す。区分が「なし」の行は、$Q^{\varnothing}$ の規則の行である。この行では、review.md の式で判定の値を決定する。message の列の {} の部分は、行の値で埋める。

次の 4 個の検査は、しきい値を有しない。

- nw-format
- nw-items
- nw-judge-swap
- nw-judge-reference

これら 4 個の検査では、[design/checks.md](../design/checks.md)「指摘の形と判定の値」と同じく、次の式の順で判定の値を決定する（仮説）。

```math
z_q(\delta) = \begin{cases}
\text{対象外} & y(q) \cap \mathrm{type}(\delta) = \emptyset \\
\text{違反} & \mathit{out}_q(\delta) \text{ に区分が違反の行がある} \\
\text{情報不足} & \mathit{out}_q(\delta) \text{ に区分が情報不足の行がある} \\
\text{合格} & \text{それ以外}
\end{cases}
```

ほかの 10 個の検査の規則は、$Q^{\varnothing}$ の規則である。判定の値は、[formalization/review.md](../formalization/review.md)「しきい値と記録による判定」の $z_q(\delta)$ の式で決定する。検査は、記録 $\mathrm{rec}_q(\delta)$ から $\hat v_q(\delta)$ を計算し、value に $\hat v_q(\delta)$ を有する行を 1 行返す。$\hat v_q(\delta)$ をしきい値と比べるのは、検査でなく、管理システムの waiso_auth/thresholds.py である。違反のとき、管理システムは検査の行を指摘にする。そして、message を、次の値を列挙した文に置き換える。

- しきい値と、それを記載した日
- 成果物が記載した値 $v_q(\delta)$
- 記録から計算した値 $\hat v_q(\delta)$
- 許容幅と、評価を開始した日

違反でないときは、管理システムは指摘を出さない。

### 情報不足の行

検査は、判定に必要な値を得られないとき、行を返さずに、例外 MissingData を送信する。外部のライブラリーのスクリプトが失敗したときも、同じく MissingData を送信する。管理システムの waiso_auth/verify.py は、この例外から、判定の値が情報不足の行を 1 行作る。この行は、kind と location を有しない。message は、例外の文である。$Q^{\varnothing}$ の規則では、この行があるとき、$\mathrm{lack}_q(\delta)$ は真である。

各検査の節の「情報不足になる場合」の表は、この message を挙げる。message の {} の部分は、記録の値で埋める。どの検査にも共通する message は、次のとおりである。

| 場合 | message |
|---|---|
| スクリプトが失敗した | {スクリプトのファイル名} が失敗した：{標準エラー出力の末尾の 400 字} |

## 規則のパラメーターと評価の記録

### パラメーター

$Q^{\varnothing}$ の規則では、$\theta_q$ を表す JSON が、review.md の 3 個のキー（threshold、compare、tolerance）を有する。Neuralware では、次の 2 個のキーを追加する（仮説）。

| キー | 値 |
|---|---|
| metric | 検査が計算する量の名前。名前は、各検査の節にある |
| of | nw-ratio の規則だけが有する。比の分子にする規則の ID |

1 個の検査は、量ごとに別の規則を有する。例えば、nw-ece は、metric が ece の規則と、metric が mce の規則を有する。

### 評価の記録

評価の記録は、JSON のオブジェクトである。記録に記載するパスは、記録のファイルを置いたディレクトリーからの相対パスである。全ての評価の記録は、次の 4 個のキーを有する（仮説）。4 個のキーは、記録の型の成果物が有する項目（ISO/IEC/IEEE 15289 の 9.2）に合わせた。

| キー | 内容 |
|---|---|
| recorded | 記録した日（YYYY-MM-DD） |
| target | 評価した成果物の識別番号と改訂の記号 |
| tool、tool_version | 評価に使用したツールの名前と版 |

成果物の型「評価の記録」は、次の 2 個の条件で決定する（records.py の is_record）。

- 拡張子が .json である
- ファイルの内容が JSON のオブジェクトで、上の表の 4 個のキーを全て有する

2 個の条件のどちらかを満たさない JSON のファイルは、評価の記録の型を有しない。例えば、nw-quantization と nw-robustness が記録から参照する予測の記録は、キー items を有し、共通のキーを有しない。この予測の記録は、評価の記録の型を有しない。

評価の結果を表すキーは、検査ごとに違う。結果のキーは、各検査の節にある（仮説）。評価の記録は、作成した後に内容を変えない。評価を再実行したときは、新しい記録のファイルを作成する（仮説）。

検査に必要なキーは、4 個の共通のキーと、各検査の節のキーである。記録を参照する検査の判定の値は、次の場合、情報不足である。

| 場合 | message |
|---|---|
| 記録を読めないか、内容が JSON でない | 記録 {ファイル名} を読めない：{誤りの文} |
| 検査に必要なキーがない | 記録 {ファイル名} にキー {ないキーの列} がない。 |
| 量の式の分母が 0 である | {分母の名前} が 0 なので、量を計算できない。 |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-25 | 最初の版 |
| 2026-11-25 | 実装に合わせて修正した。ツールの表を、runner.py の PINS に合わせた。表から、PyTorch と、その上に作成したライブラリーを除いた。表に、NumPy を追加した。情報不足の行の形と message を記載した。評価の記録の型の決定の方法を記載した。検査の規定のファイルだけで使用する略語を、この表に集めた |
