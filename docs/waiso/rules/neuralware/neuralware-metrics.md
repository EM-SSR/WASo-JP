# neuralware-metrics の規則の表（モデルの性能を表す量）

## 範囲

このファイルは、Neuralware の分野で使用する規則の表を有する。このファイルの規則では、テストが、モデルの性能を表す量を評価の記録から計算する。管理システムが、その値を、成果物が評価の前に記載したしきい値と比べる。量は、次の六つである。

- 分類の性能
- 校正の誤差
- 攻撃の成功率
- 公平性の指標
- 参照モデルに対する比
- 破損への頑健性（入力の画像が壊れても、予測の誤りが増えにくい性質）

Neuralware の規則を分割した 4 個のファイルは、[neuralware-artifacts.md](neuralware-artifacts.md) の初めに挙げた。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [README.md](../README.md) | 規則の表の形と、記述の規則 |
| [neuralware-artifacts.md](neuralware-artifacts.md) | Neuralware の規則を分割した 4 個のファイルの一覧 |
| [standards.tsv](../../../../src/WAISO-harness/data/standards.tsv) | 規格の版 |
| [EU の AI 法（Regulation (EU) 2024/1689。以下「AI 法」）の和訳](../../../md-ref/WAISO-JP/ai-frameworks/regulation-eu-2024-1689/README.md) | 第 9 条と第 15 条の訳文 |
| [neuralware-standards](../../../waiso-auth/survey/neuralware-standards.md)、[neuralware-models](../../../waiso-auth/survey/neuralware-models.md) | ISO の規格を入手した範囲の調査 |
| [metrics.py](../../../../src/WAISO-harness/waiso_for_neuralware/checks/metrics.py) | 量を計算するテストのモジュール |
| [metrics.md](../../../waiso-auth/neuralware/metrics.md) | 量の式と、テストが受け付ける量の名前 |
| [formalization/review.md](../../../waiso-auth/formalization/review.md) | 成果物が記載するしきい値と、判定の値の式 |
| [profiles/generalization.md](../../../waiso-auth/profiles/generalization.md) | ソースにしきい値がない量 |
| [column-values.md](../column-values.md) | 判定者、分野、重大、件数の決定の方法 |
| [decisions.md](../../../waiso-auth/decisions.md) | WAISO-Auth の決定。決定 42 を使用する |

## このファイルの規則に関わる意図した結果

重大の列は、[column-values.md](../column-values.md) の「決定の方法」で決定する。違反が意図した結果を損なう規則に、1 を付ける。このファイルにある規則では、Neuralware の意図した結果のうち、次の二つで重大を決定した。

- 成果物が評価の前に記載したしきい値を、モデルの性能の値が満たすこと
- 成果物が記載した評価の結果を、記録から再計算できること

一つ目の結果は、AI 法の第 9 条第 8 項による。この項は、高リスクの AI システムを、事前に規定したメトリクスとしきい値に照らして試験することを求める。例えば、成果物が正解率のしきい値を 0.9 と記載したら、記録から計算した正解率は 0.9 以上でなければならない。

## 規格と、規則を立てた範囲

| 規格 | 版 | 規則を立てた範囲 | 水準 |
|---|---|---|---|
| ISO/IEC TS 4213 | 2022（第 1 版） | 3.2.6、3.2.8〜3.2.12、5.3.13 | 知識 |
| ISO/PAS 8800 | 2024（第 1 版） | G.4.4 | 知識 |
| Regulation (EU) 2024/1689 | 2024-07-12 | 第 9 条第 8 項、第 15 条第 5 項 | 本文 |
| ISO/IEC TR 24027 | 2021（第 1 版） | 7.3、7.5 | 知識 |
| ISO/IEC TR 24029-1 | 2021（第 1 版） | 5.3、A.2 | 知識 |

版は [standards.tsv](../../../../src/WAISO-harness/data/standards.tsv) の版である。

## 根拠にした資料と水準

- ISO/IEC TS 4213：3.2.6、3.2.8〜3.2.12 は、ISO の試し読みのサイト（Online Browsing Platform）で参照した用語の定義である。定義は、正解率などの式を有する。WN-22〜WN-27 の規則の列には、定義の原文の文を写した。定義の文は、規定の表現（shall、should、may など。[forms.md](../../../md-ref/WAISO-JP/forms.md)）を含まない。5.3.13（適切なベースライン）の見出しは、目次で確認した。
- ISO/PAS 8800、ISO/IEC TR 24027、TR 24029-1：目次で見出しを確認した。入手した範囲は、調査 neuralware-standards と neuralware-models にある。規則の列には、目次の見出しを、原文のまま写した。
- AI 法：規則の列には、第 9 条第 8 項と第 15 条第 5 項の原文の要求の文を写した。どちらの文も、規定の表現 shall を含む。水準は本文である。和訳は [README.md](../../../md-ref/WAISO-JP/ai-frameworks/regulation-eu-2024-1689/README.md) から参照できる。

ISO の規格の原文のユニットは、規定の表現を含む要求の文を有しない。そのため、ユーザーの決定（2026-11-30、README.md「記述の規則」）に従い、ISO の規格の規則の水準を、無料から知識にした。要求の内容は、節「要求の内容と本文で確認する点」にある。水準が知識の規則の所見は、重大の値によらず、懸念事項になる（[column-values.md](../column-values.md)）。ISO の規格には、和訳がない。

## しきい値を成果物が記載する規則の判定

範囲の列では、S はプログラムで判定する規則を表し、N は文と段落を参照して判定する規則を表す。判定者の列では、P はプログラムを表し、L は大規模言語モデル（LLM）のエディターを表す。分野の列の NW は、Neuralware を表す（README の「表の形」）。範囲が S の規則は、どれも、パラメーターの threshold が artifact の規則である。成果物は、YAML のヘッダーの欄 thresholds と results に、規則の ID ごとに値を記載する（[formalization/review.md](../../../waiso-auth/formalization/review.md)「成果物の YAML のヘッダー」）。判定は、review.md「しきい値と記録による判定」の式による。この式で、成果物の判定の値が違反になるのは、次の三つのどれかが成り立つときである。

- 成果物が記載した値と、記録から計算した値との差が、tolerance（許容幅）を超える。
- 記録から計算した値が、しきい値を満たさない。
- しきい値を記載した日が、評価を開始した日より後である。評価を開始した日は、記録にある最も早い日付である。

要求の内容の文は、二つ目の条件だけを記載する。成果物に、その規則の ID の欄がないとき、判定の値は情報不足になる。

## 規則の表

表で使用する略語は、次のとおりである。

- ECE：校正の誤差（Expected Calibration Error）
- MCE：区間ごとに求めた校正の誤差のうち、最大の値（Maximum Calibration Error）
- mCE：破損の誤差の平均（mean Corruption Error）。MCE とは別の量である。
- 相対の mCE：破損した入力と破損のない入力とで誤差の差をとり、その差から求めた mCE（Relative mCE）
- DPD：選択率の差（Demographic Parity Difference）
- DPR：選択率の比（Demographic Parity Ratio）
- EOD：均等オッズの差（Equalized Odds Difference）

パラメーターの metric の値の意味は、テストごとに規定される。WN-29 と WN-35 は、どちらも metric を mce にする。WN-29 の mce は、テスト nw-ece が計算する MCE である。WN-35 の mce は、テスト nw-robustness が計算する mCE である。

| ID | 規格 | 箇条 | 水準 | 範囲 | 対象 | テスト | 規則 | パラメーター | 判定者 | 分野 | 重大 | 件数 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WN-22 | ISO/IEC TS 4213 | 3.2.6 | 知識 | S | モデルの評価の報告書、継続的妥当性確認の記録 | nw-classification | number of correctly classified samples divided by all classified samples | {"threshold": "artifact", "compare": ">=", "tolerance": 0.0005, "metric": "accuracy"} | P | NW | 1 | なし |
| WN-23 | ISO/IEC TS 4213 | 3.2.8 | 知識 | S | モデルの評価の報告書、継続的妥当性確認の記録 | nw-classification | harmonic mean of precision (3.2.9) and recall (3.2.10) | {"threshold": "artifact", "compare": ">=", "tolerance": 0.0005, "metric": "f1"} | P | NW | 1 | なし |
| WN-24 | ISO/IEC TS 4213 | 3.2.9 | 知識 | S | モデルの評価の報告書、継続的妥当性確認の記録 | nw-classification | number of samples correctly classified as positive divided by all samples classified as positive | {"threshold": "artifact", "compare": ">=", "tolerance": 0.0005, "metric": "precision"} | P | NW | 1 | なし |
| WN-25 | ISO/IEC TS 4213 | 3.2.10 | 知識 | S | モデルの評価の報告書、継続的妥当性確認の記録 | nw-classification | number of samples correctly classified as positive divided by all positive samples | {"threshold": "artifact", "compare": ">=", "tolerance": 0.0005, "metric": "recall"} | P | NW | 1 | なし |
| WN-26 | ISO/IEC TS 4213 | 3.2.11 | 知識 | S | モデルの評価の報告書、継続的妥当性確認の記録 | nw-classification | number of samples correctly classified as negative divided by all negative samples | {"threshold": "artifact", "compare": ">=", "tolerance": 0.0005, "metric": "specificity"} | P | NW | 1 | なし |
| WN-27 | ISO/IEC TS 4213 | 3.2.12 | 知識 | S | モデルの評価の報告書、継続的妥当性確認の記録 | nw-classification | number of samples incorrectly classified as positive divided by all negative samples | {"threshold": "artifact", "compare": "<=", "tolerance": 0.0005, "metric": "fpr"} | P | NW | 1 | なし |
| WN-28 | ISO/PAS 8800 | G.4.4 | 知識 | S | モデルの評価の報告書、継続的妥当性確認の記録 | nw-ece | Confidence calibration and uncertainty quantification of AI models | {"threshold": "artifact", "compare": "<=", "tolerance": 0.0005, "metric": "ece"} | P | NW | 1 | なし |
| WN-29 | ISO/PAS 8800 | G.4.4 | 知識 | S | モデルの評価の報告書、継続的妥当性確認の記録 | nw-ece | Confidence calibration and uncertainty quantification of AI models | {"threshold": "artifact", "compare": "<=", "tolerance": 0.0005, "metric": "mce"} | P | NW | 1 | なし |
| WN-30 | Regulation (EU) 2024/1689 | 第 15 条第 5 項 | 本文 | S | レッドチーミングの報告書、モデルの評価の報告書、継続的妥当性確認の記録 | nw-asr | High-risk AI systems shall be resilient against attempts by unauthorised third parties to alter their use, outputs or performance by exploiting system vulnerabilities. | {"threshold": "artifact", "compare": "<=", "tolerance": 0.0005, "metric": "asr"} | P | NW | 1 | なし |
| WN-31 | ISO/IEC TR 24027 | 7.5 | 知識 | S | モデルの評価の報告書、継続的妥当性確認の記録 | nw-fairness | Demographic parity | {"threshold": "artifact", "compare": "<=", "tolerance": 0.0005, "metric": "dpd"} | P | NW | 1 | なし |
| WN-32 | ISO/IEC TR 24027 | 7.5 | 知識 | S | モデルの評価の報告書、継続的妥当性確認の記録 | nw-fairness | Demographic parity | {"threshold": "artifact", "compare": ">=", "tolerance": 0.0005, "metric": "dpr"} | P | NW | 1 | なし |
| WN-33 | ISO/IEC TR 24027 | 7.3 | 知識 | S | モデルの評価の報告書、継続的妥当性確認の記録 | nw-fairness | Equalized odds | {"threshold": "artifact", "compare": "<=", "tolerance": 0.0005, "metric": "eod"} | P | NW | 1 | なし |
| WN-34 | ISO/IEC TS 4213 | 5.3.13 | 知識 | S | モデルの評価の報告書、継続的妥当性確認の記録 | nw-ratio | Appropriate baselines | {"threshold": "artifact", "compare": ">=", "tolerance": 0.0005, "metric": "ratio", "of": "WN-22"} | P | NW | 1 | なし |
| WN-35 | ISO/IEC TR 24029-1 | 5.3 | 知識 | S | モデルの評価の報告書、継続的妥当性確認の記録 | nw-robustness | Statistical methods to measure robustness of a neural network | {"threshold": "artifact", "compare": "<=", "tolerance": 0.0005, "metric": "mce"} | P | NW | 1 | なし |
| WN-36 | ISO/IEC TR 24029-1 | 5.3 | 知識 | S | モデルの評価の報告書、継続的妥当性確認の記録 | nw-robustness | Statistical methods to measure robustness of a neural network | {"threshold": "artifact", "compare": "<=", "tolerance": 0.0005, "metric": "relative-mce"} | P | NW | 1 | なし |
| WN-37 | Regulation (EU) 2024/1689 | 第 9 条第 8 項 | 本文 | N | モデルの評価の報告書 | なし | Testing shall be carried out against prior defined metrics and probabilistic thresholds that are appropriate to the intended purpose of the high-risk AI system. | なし | L | NW | 0 | 3 |

## 判定者、重大、件数の理由

範囲が S の規則（WN-22〜WN-36）の判定者は P である。重大の理由は、規則ごとに次の表に記載する。どの規則でも、違反は、三つの条件のどれかが成り立つことを示す。三つの条件は、「しきい値を成果物が記載する規則の判定」の節にある。

| ID | 判定者の理由 | 重大の理由 | 件数の理由 |
|---|---|---|---|
| WN-22 | なし | 正解率が十分でないモデルは、意図した目的の判断に使用できない。 | なし |
| WN-23 | なし | F1 スコアが十分でないモデルは、意図した目的の判断に使用できない。 | なし |
| WN-24 | なし | 適合率が十分でないモデルは、陽性と判定した結果を判断に使用できない。 | なし |
| WN-25 | なし | 再現率が十分でないモデルは、陽性を見逃す。 | なし |
| WN-26 | なし | 特異度が十分でないモデルは、陰性と判定した結果を判断に使用できない。 | なし |
| WN-27 | なし | 偽陽性率が高いモデルは、陰性を陽性と誤る。 | なし |
| WN-28 | なし | ECE が大きいモデルの確信度は、判断に使用できない。 | なし |
| WN-29 | なし | MCE が大きいモデルでは、ある確信度の区間の確信度を、判断に使用できない。 | なし |
| WN-30 | なし | 攻撃の成功率が高いモデルは、AI 法の第 15 条第 5 項が求める耐性を有しない。 | なし |
| WN-31 | なし | 選択率の差が大きいモデルは、群によって扱いが違う。 | なし |
| WN-32 | なし | 選択率の比が小さいモデルは、群によって扱いが違う。 | なし |
| WN-33 | なし | 均等オッズの差が大きいモデルは、群によって誤りの率が違う。 | なし |
| WN-34 | なし | 比がしきい値より小さいと、モデルの正解率は、成果物が許した幅を超えて参照モデルより下がっている。そのため、そのモデルは意図した目的の判断に使用できない。 | なし |
| WN-35 | なし | mCE が大きいモデルは、破損した入力で誤る。 | なし |
| WN-36 | なし | 相対の mCE が大きいモデルは、破損で誤りが大きく増える。 | なし |
| WN-37 | WN-37 は、報告書に記載した理由の文を参照すれば判定できる。そのため、WAISO-Auth の決定 75 に従い、判定者は L である。最終の確認は人間が行える。 | 理由の不足は、しきい値と値の審査を妨げない。 | しきい値の数だけ不足が出る。同じ不足が 3 件あれば、書き手の手順の誤りと判断する。 |

## パラメーターの値と根拠

### threshold、compare、metric

- threshold：artifact。このファイルの量には、ソースに合否のしきい値がない（[profiles/generalization.md](../../../waiso-auth/profiles/generalization.md)「出典にしきい値がない量」）。そのため、成果物が評価の前に記載する（決定 42）。AI 法の第 9 条第 8 項も、事前に規定したメトリクスとしきい値で試験することを求める。
- compare：大きいほど良い量の規則は >= にした。小さいほど良い量の規則は <= にした。DPR の値は 1 以下である。DPR は、1 に近いほど、群の間で扱いが近い。そのため、DPR の規則は >= にした。
- metric：テストが計算する量の名前である。名前は、metrics.md の表にある。テストのモジュール [metrics.py](../../../../src/WAISO-harness/waiso_for_neuralware/checks/metrics.py) は、この値を受け付ける。

### tolerance

tolerance は、どの規則も 0.0005 にした。このファイルの量は、どれも割合か、割合から計算した値である。この表では、成果物が量を小数第 3 位まで記載すると仮定した。小数第 3 位に丸めると、丸めの誤差は 0.0005 以下になる。

### WN-34 の of

nw-ratio は、of が指す規則の量を分子にする（metrics.md「nw-ratio」）。of の規則の compare は >= でなければならない。WN-22（正解率）は、この条件を満たす。成果物は、WN-22 と WN-34 の両方の欄を YAML のヘッダーに記載する。MLPerf Inference は、推論の性能を比べるベンチマークである（規則は [MLCommons の inference_policies](https://github.com/mlcommons/inference_policies)、要約は metrics.md「nw-ratio」）。MLPerf Inference の規則は、比の値として 0.95、0.97、0.99、0.999 を使用する。成果物は、これらの値の一つをしきい値に選択してもよい。

### 公平性のしきい値

米国連邦規則集の [29 CFR 1607.4(D)](https://www.ecfr.gov/current/title-29/subtitle-B/chapter-XIV/part-1607/section-1607.4) は、選択率の比に 5 分の 4 のしきい値を置く。このしきい値は、既定の値にしない（metrics.md「nw-fairness」）。成果物は、理由を記載して 0.8 を選択してもよい。理由は、WN-37 で審査する。

## 規則が判定する項目

水準が本文の規則について、AI 法の要求の文と、規則が判定する内容の対応は、次のとおりである。

| ID | 規則が判定する内容 |
|---|---|
| WN-30 | 第 15 条第 5 項の、攻撃への耐性。記録から計算した攻撃の成功率は、成果物が評価の前に記載したしきい値以下である。 |
| WN-37 | 第 9 条第 8 項の、意図した目的に適するしきい値。報告書は、欄 thresholds に記載したしきい値ごとに、その値が意図した目的に適する理由を記載する。 |

## 要求の内容と本文で確認する点

水準が知識の規則の要求の内容と、本文で確認する点は、次のとおりである。

| ID | 要求の内容 | 確認する点 |
|---|---|---|
| WN-22 | 記録から計算した正解率は、成果物が評価の前に記載したしきい値以上である。 | ISO/IEC TS 4213 が 6.4 で規定する多クラスの指標が、nw-classification の計算と同じか。nw-classification は、多クラスの分類では、クラスの間で量を平均する（metrics.md の仮説） |
| WN-23 | 記録から計算した F1 スコアは、成果物が評価の前に記載したしきい値以上である。 | WN-22 と同じ |
| WN-24 | 記録から計算した適合率は、成果物が評価の前に記載したしきい値以上である。 | WN-22 と同じ |
| WN-25 | 記録から計算した再現率は、成果物が評価の前に記載したしきい値以上である。 | WN-22 と同じ |
| WN-26 | 記録から計算した特異度は、成果物が評価の前に記載したしきい値以上である。 | WN-22 と同じ |
| WN-27 | 記録から計算した偽陽性率は、成果物が評価の前に記載したしきい値以下である。 | WN-22 と同じ |
| WN-28 | 記録から計算した ECE は、成果物が評価の前に記載したしきい値以下である。 | ISO/PAS 8800 が G.4.4 で、確信度の校正を測定する量として ECE と MCE を使用するか |
| WN-29 | 記録から計算した MCE は、成果物が評価の前に記載したしきい値以下である。 | WN-28 と同じ |
| WN-31 | 記録から計算した選択率の差（DPD）は、成果物が評価の前に記載したしきい値以下である。 | ISO/IEC TR 24027 の 7.3 と 7.5 の式が、[fairlearn](https://fairlearn.org/) の式（metrics.md「nw-fairness」）と同じか |
| WN-32 | 記録から計算した選択率の比（DPR）は、成果物が評価の前に記載したしきい値以上である。 | WN-31 と同じ |
| WN-33 | 記録から計算した均等オッズの差（EOD）は、成果物が評価の前に記載したしきい値以下である。 | WN-31 と同じ |
| WN-34 | 正解率（WN-22）を参照モデルの正解率で割った比は、成果物が評価の前に記載したしきい値以上である。 | ISO/IEC TS 4213 の 5.3.13 が、参照モデルとの比を扱うか |
| WN-35 | 記録から計算した破損の誤差の平均（mCE）は、成果物が評価の前に記載したしきい値以下である。 | ISO/IEC TR 24029-1 の 5.3 と附属書 A（A.2 の画像の摂動の例）が、破損の誤差を AlexNet の誤差で割る量を扱うか |
| WN-36 | 記録から計算した相対の mCE は、成果物が評価の前に記載したしきい値以下である。 | WN-35 と同じ |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-25 | 最初の版 |
| 2026-11-30 | 規則の列を、根拠の箇条の原文の文（AI 法は要求の文、ISO/IEC TS 4213 の 3.2 は用語の定義の文、ほかの規格は目次の見出し）にした。WN-35 と WN-36 の箇条を、写した見出しの箇条 5.3 にした。ISO の規格の原文のユニットは要求の文を有しないので、WN-22〜WN-29、WN-31〜WN-36 の水準を無料から知識にした。WN-37 の判定者を H から L にした（決定 75）。節「規則が判定する項目」を追加した。節「要求の内容と本文で確認する点」を表にし、要求の内容の列を追加した。禁止の語を規定の語にした。 |
