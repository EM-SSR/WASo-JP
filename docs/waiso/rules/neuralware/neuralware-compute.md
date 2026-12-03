# neuralware-compute の規則の表（計算の誤差、計算の量、エネルギー）

## 範囲

このファイルは、Neuralware の分野で使用する規則の表を有する。このファイルの規則では、テストが、次の量を評価の記録から計算する。管理システムが、その値を、成果物が評価の前に記載したしきい値と比べる。

- 量子化による出力の誤差
- アナログのインメモリー計算による予測の誤差
- NeuroBench（ニューロモーフィックな計算のベンチマーク）が規定する演算の数とメモリーの量
- 推論ごとのエネルギー

Neuralware の規則を分割した 4 個のファイルは、[neuralware-artifacts.md](neuralware-artifacts.md) の初めに挙げた。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [README.md](../README.md) | 規則の表の形と、記述の規則 |
| [neuralware-artifacts.md](neuralware-artifacts.md) | Neuralware の規則を分割した 4 個のファイルの一覧 |
| [standards.tsv](../../../../src/WAISO-harness/data/standards.tsv) | 規格の版 |
| [metrics.md](../../../waiso-auth/neuralware/metrics.md) | 量の式と、テストが受け付ける量の名前 |
| [metrics.py](../../../../src/WAISO-harness/waiso_for_neuralware/checks/metrics.py) | 量を計算するテストのモジュール |
| [formalization/review.md](../../../waiso-auth/formalization/review.md) | 成果物が記載するしきい値と、判定の値の式 |
| [profiles/generalization.md](../../../waiso-auth/profiles/generalization.md) | ソースにしきい値がない量 |
| [column-values.md](../column-values.md) | 判定者、分野、重大、件数の決定の方法 |
| [decisions.md](../../../waiso-auth/decisions.md) | WAISO-Auth の決定。決定 42 を使用する |
| [neuralware-standards](../../../waiso-auth/survey/neuralware-standards.md)、[neuralware-models](../../../waiso-auth/survey/neuralware-models.md) | ISO の規格を入手した範囲と、精度 A の式の調査 |

## このファイルの規則に関わる意図した結果

重大の列は、[column-values.md](../column-values.md) の「決定の方法」で決定する。違反が意図した結果を損なう規則に、1 を付ける。このファイルにある規則では、Neuralware の意図した結果のうち、次の二つで重大を決定した。

- 成果物が評価の前に記載したしきい値を、モデルの計算の値が満たすこと
- 成果物が記載した評価の結果を、記録から再計算できること

一つ目の結果は、EU の AI 法（Regulation (EU) 2024/1689。以下「AI 法」）の第 9 条第 8 項による。この項は、高リスクの AI システムを、事前に規定したメトリクスとしきい値に照らして試験することを求める。

## 規格と、規則を立てた範囲

| 規格 | 版 | 規則を立てた範囲 | 水準 |
|---|---|---|---|
| ISO/IEC TR 17903 | 2024（第 1 版） | 5.2、6.1.2 | 知識 |
| ISO/IEC TS 4213 | 2022（第 1 版） | 6.6.1、6.6.4、6.6.5 | 知識 |
| ISO/IEC TR 20226 | 2025（第 1 版） | 6.6.3 | 知識 |

版は [standards.tsv](../../../../src/WAISO-harness/data/standards.tsv) の版である。

## 根拠にした資料と水準

- ISO/IEC TR 17903、TS 4213、TR 20226：目次で箇条の番号と見出しを確認した。入手した範囲は、調査 neuralware-standards と neuralware-models にある。和訳はない。規則の根拠にした箇条の本文は、入手した写しにない。原文のユニットは、規定の表現（shall、should、may など。[forms.md](../../../md-ref/WAISO-JP/forms.md)）を含む要求の文を有しない。そのため、ユーザーの決定（2026-11-30、README.md「記述の規則」）に従い、水準を知識にした。規則の列には、目次の見出しを、原文のまま写した。
- ISO/IEC TR 17903 の 5.2（計算）：見出しは、アナログのインメモリー計算を名指ししない。WN-40 の要求の内容は、Rasch ら 2023 の量（[neuralware-models](../../../waiso-auth/survey/neuralware-models.md)「量子化、低精度の演算、アナログの計算」）から記載した。

要求の内容は、節「要求の内容と本文で確認する点」にある。水準が知識の規則の所見は、重大の値によらず、懸念事項になる（[column-values.md](../column-values.md)）。

## しきい値を成果物が記載する規則の判定

範囲の列では、S はプログラムで判定する規則を表し、N は文と段落を参照して判定する規則を表す。判定者の列では、P はプログラムを表し、L は大規模言語モデル（LLM）のエディターを表す。分野の列の NW は、Neuralware を表す（README の「表の形」）。範囲が S の規則は、どれも、パラメーターの threshold が artifact の規則である。成果物は、YAML のヘッダーの欄 thresholds と results に、規則の ID ごとに値を記載する（[formalization/review.md](../../../waiso-auth/formalization/review.md)「成果物の YAML のヘッダー」）。判定は、review.md「しきい値と記録による判定」の式による。この式で、成果物の判定の値が違反になるのは、次の三つのどれかが成り立つときである。

- 成果物が記載した値と、記録から計算した値との差が、tolerance（許容幅）を超える。
- 記録から計算した値が、しきい値を満たさない。
- しきい値を記載した日が、評価を開始した日より後である。評価を開始した日は、記録にある最も早い日付である。

要求の内容の文は、二つ目の条件だけを記載する。成果物に、その規則の ID の欄がないとき、判定の値は情報不足になる。

## 規則の表

表で使用する量の意味は、次のとおりである。式は、metrics.md「nw-quantization」と「nw-neurobench」にある。

- SQNR：信号対量子化雑音比（Signal-to-Quantization-Noise Ratio）。量子化による誤差に対する、元の出力の信号の比を dB で表す。
- 正規化 L2 誤差：量子化した出力と元の出力の差の L2 ノルムを、元の出力の L2 ノルムで割った値
- 精度 A：アナログのインメモリー計算で、重みを書き込んでから時間がたつと、予測の誤差が増える。A は、その増え方を表す値である。誤差が元のモデルと同じなら 1、当て推量と同じなら 0 になる（Rasch ら 2023 の式 1）。
- フットプリント：モデルの全ての初期値のバイト数の和
- 疎性：重みか入力の活性のうち、値が 0 の要素の割合
- シナプスの演算の数：層の重みと入力の活性から計数する、積和か加算の回数

| ID | 規格 | 箇条 | 水準 | 範囲 | 対象 | テスト | 規則 | パラメーター | 判定者 | 分野 | 重大 | 件数 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WN-38 | ISO/IEC TR 17903 | 6.1.2 | 知識 | S | モデルの評価の報告書、継続的妥当性確認の記録 | nw-quantization | Effectiveness and efficiency | {"threshold": "artifact", "compare": ">=", "tolerance": 0.05, "metric": "sqnr"} | P | NW | 1 | なし |
| WN-39 | ISO/IEC TR 17903 | 6.1.2 | 知識 | S | モデルの評価の報告書、継続的妥当性確認の記録 | nw-quantization | Effectiveness and efficiency | {"threshold": "artifact", "compare": "<=", "tolerance": 0.0005, "metric": "l2"} | P | NW | 1 | なし |
| WN-40 | ISO/IEC TR 17903 | 5.2 | 知識 | S | モデルの評価の報告書、継続的妥当性確認の記録 | nw-quantization | Computing | {"threshold": "artifact", "compare": ">=", "tolerance": 0.0005, "metric": "analog"} | P | NW | 1 | なし |
| WN-41 | ISO/IEC TS 4213 | 6.6.1 | 知識 | S | モデルの評価の報告書、継続的妥当性確認の記録 | nw-neurobench | General | {"threshold": "artifact", "compare": "<=", "tolerance": 0, "metric": "footprint"} | P | NW | 1 | なし |
| WN-42 | ISO/IEC TS 4213 | 6.6.4 | 知識 | S | モデルの評価の報告書、継続的妥当性確認の記録 | nw-neurobench | Classification efficiency | {"threshold": "artifact", "compare": ">=", "tolerance": 0.0005, "metric": "connection-sparsity"} | P | NW | 1 | なし |
| WN-43 | ISO/IEC TS 4213 | 6.6.4 | 知識 | S | モデルの評価の報告書、継続的妥当性確認の記録 | nw-neurobench | Classification efficiency | {"threshold": "artifact", "compare": ">=", "tolerance": 0.0005, "metric": "activation-sparsity"} | P | NW | 1 | なし |
| WN-44 | ISO/IEC TS 4213 | 6.6.4 | 知識 | S | モデルの評価の報告書、継続的妥当性確認の記録 | nw-neurobench | Classification efficiency | {"threshold": "artifact", "compare": "<=", "tolerance": 0, "metric": "synops-dense"} | P | NW | 1 | なし |
| WN-45 | ISO/IEC TS 4213 | 6.6.4 | 知識 | S | モデルの評価の報告書、継続的妥当性確認の記録 | nw-neurobench | Classification efficiency | {"threshold": "artifact", "compare": "<=", "tolerance": 0, "metric": "synops-mac"} | P | NW | 1 | なし |
| WN-46 | ISO/IEC TS 4213 | 6.6.4 | 知識 | S | モデルの評価の報告書、継続的妥当性確認の記録 | nw-neurobench | Classification efficiency | {"threshold": "artifact", "compare": "<=", "tolerance": 0, "metric": "synops-ac"} | P | NW | 1 | なし |
| WN-47 | ISO/IEC TS 4213 | 6.6.5 | 知識 | S | モデルの評価の報告書、継続的妥当性確認の記録 | nw-energy | Energy consumption | {"threshold": "artifact", "compare": "<=", "tolerance": 0, "metric": "energy"} | P | NW | 1 | なし |
| WN-48 | ISO/IEC TR 20226 | 6.6.3 | 知識 | N | モデルの評価の報告書 | なし | Estimation versus measurement | なし | L | NW | 0 | 3 |

## 判定者、重大、件数の理由

範囲が S の規則（WN-38〜WN-47）の判定者は P である。重大の理由は、規則ごとに次の表に記載する。どの規則でも、違反は、三つの条件のどれかが成り立つことを示す。三つの条件は、「しきい値を成果物が記載する規則の判定」の節にある。

| ID | 判定者の理由 | 重大の理由 | 件数の理由 |
|---|---|---|---|
| WN-38 | なし | SQNR が小さいと、量子化したモデルの出力は、元のモデルの出力から外れる。 | なし |
| WN-39 | なし | 正規化 L2 誤差が大きいと、量子化したモデルの出力は、元のモデルの出力から外れる。 | なし |
| WN-40 | なし | A が小さいと、書き込みの後の時間で、アナログの計算の予測が崩れる。 | なし |
| WN-41 | なし | フットプリントがしきい値を超えると、モデルは、決定したメモリーの機器に載らない。 | なし |
| WN-42 | なし | 結合の疎性が十分でないと、成果物が見込んだ演算の削減が出ない。 | なし |
| WN-43 | なし | 活性の疎性が十分でないと、成果物が見込んだ演算の削減が出ない。 | なし |
| WN-44 | なし | 演算の数がしきい値を超えると、決定した機器で、決定した時間に推論が完了しない。 | なし |
| WN-45 | なし | 積和の数がしきい値を超えると、決定した機器で、決定した時間に推論が完了しない。 | なし |
| WN-46 | なし | 加算の数がしきい値を超えると、決定した機器で、決定した時間に推論が完了しない。 | なし |
| WN-47 | なし | エネルギーがしきい値を超えると、モデルは、決定した電源で動かない。 | なし |
| WN-48 | WN-48 は、報告書に記載した区別と機器の名前を参照すれば判定できる。そのため、WAISO-Auth の決定 75 に従い、判定者は L である。最終の確認は人間が行える。 | 区別がなくても、エネルギーの値は WN-47 で審査できる。 | エネルギーの値の数だけ不足が出る。同じ不足が 3 件あれば、書き手の手順の誤りと判断する。 |

## パラメーターの値と根拠

### threshold、compare、metric

- threshold：artifact。このファイルの量には、ソースに合否のしきい値がない（[profiles/generalization.md](../../../waiso-auth/profiles/generalization.md)「出典にしきい値がない量」）。そのため、成果物が評価の前に記載する（決定 42）。AI 法の第 9 条第 8 項も、事前に規定したメトリクスとしきい値で試験することを求める。
- compare：大きいほど良い量の規則は >= にした。小さいほど良い量の規則は <= にした。疎性は、大きいほど演算が減るので、>= にした。
- metric：テストが計算する量の名前である。名前は、metrics.md の表にある。テストのモジュール [metrics.py](../../../../src/WAISO-harness/waiso_for_neuralware/checks/metrics.py) は、この値を受け付ける。

### tolerance

tolerance は、量ごとに、成果物が値を記載するときの丸めの誤差から決定した。値は、次のとおりである。

- SQNR：0.05。単位は dB である。この表では、成果物が SQNR を小数第 1 位まで記載すると仮定した。小数第 1 位に丸めると、丸めの誤差は 0.05 以下になる。SQNR が無限大のとき、テストは値を inf にする。成果物も inf と記載すれば、差の条件では違反にならない。
- 正規化 L2 誤差、A、疎性：0.0005。値は割合か、割合から計算した値である。この表では、成果物が値を小数第 3 位まで記載すると仮定した。小数第 3 位に丸めると、丸めの誤差は 0.0005 以下になる。
- フットプリントと演算の数：0。値は整数で、成果物は丸めずに記載できる。
- エネルギー：0。推論ごとのエネルギーは、機器によって桁が大きく違う。全ての機器に合う絶対の幅はない。そのため、成果物は、テストが計算する値を丸めずに記載する。

## 要求の内容と本文で確認する点

水準が知識の規則の要求の内容と、本文で確認する点は、次のとおりである。

| ID | 要求の内容 | 確認する点 |
|---|---|---|
| WN-38 | 記録から計算した信号対量子化雑音比（SQNR）は、成果物が評価の前に記載したしきい値以上である。 | ISO/IEC TR 17903 が 6.1.2 で、低精度のデータ型による誤差の量を扱うか |
| WN-39 | 記録から計算した正規化 L2 誤差は、成果物が評価の前に記載したしきい値以下である。 | ISO/IEC TR 17903 が 6.1.2 で、低精度のデータ型による誤差の量を扱うか |
| WN-40 | 記録から計算したアナログの計算の精度 A は、成果物が評価の前に記載したしきい値以上である。 | ISO/IEC TR 17903 が 5.2 で、アナログのインメモリー計算を扱うか。扱わないときは、根拠の箇条を変える |
| WN-41 | 記録から計算したフットプリントは、成果物が評価の前に記載したしきい値以下である。 | ISO/IEC TS 4213 が 6.6 で規定する計算の複雑さとエネルギーの量が、NeuroBench の量と対応するか |
| WN-42 | 記録から計算した結合の疎性は、成果物が評価の前に記載したしきい値以上である。 | ISO/IEC TS 4213 が 6.6 で規定する計算の複雑さとエネルギーの量が、NeuroBench の量と対応するか |
| WN-43 | 記録から計算した活性の疎性は、成果物が評価の前に記載したしきい値以上である。 | ISO/IEC TS 4213 が 6.6 で規定する計算の複雑さとエネルギーの量が、NeuroBench の量と対応するか |
| WN-44 | シナプスの演算の数を、全ての重みと活性が 0 でないとして記録から計数した値は、成果物が評価の前に記載したしきい値以下である。 | ISO/IEC TS 4213 が 6.6 で規定する計算の複雑さとエネルギーの量が、NeuroBench の量と対応するか |
| WN-45 | 記録から計算した実効の積和の数は、成果物が評価の前に記載したしきい値以下である。 | ISO/IEC TS 4213 が 6.6 で規定する計算の複雑さとエネルギーの量が、NeuroBench の量と対応するか |
| WN-46 | 記録から計算した実効の加算の数は、成果物が評価の前に記載したしきい値以下である。 | ISO/IEC TS 4213 が 6.6 で規定する計算の複雑さとエネルギーの量が、NeuroBench の量と対応するか |
| WN-47 | 記録から計算した推論ごとのエネルギーは、成果物が評価の前に記載したしきい値以下である。 | ISO/IEC TS 4213 が 6.6 で規定する計算の複雑さとエネルギーの量が、NeuroBench の量と対応するか |
| WN-48 | 報告書は、エネルギーの値ごとに、測定した値か推定した値かと、測定した機器を記載する。 | ISO/IEC TR 20226 が 6.6.3 で、測定と推定の区別を記録することを求めるか |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-25 | 最初の版 |
| 2026-11-30 | 規則の列を、根拠の箇条の目次の見出し（原文）にした。原文のユニットは要求の文を有しないので、WN-38、WN-39、WN-41〜WN-48 の水準を無料から知識にした。WN-48 の判定者を H から L にした（決定 75）。節「要求の内容と本文で確認する点」を表にし、要求の内容の列を追加した。禁止の語を規定の語にした。 |
