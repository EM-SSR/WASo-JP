# MG のコストとリスクの規則の表（EVM の指数、JCL の下限、受け入れないリスクの指標）

## 範囲

このファイルは、MG の 5 個の規則を収録する。対象は、次の型の成果物である。

- コストと工数の報告、日程の進捗の報告
- SEMP、コストの見積りの報告
- リスク評価の報告
- タスクの計画

どの規則も、プログラムが判定する。表の形と記述の規則は [../README.md](../README.md) に、MG の規則の表の一覧、意図した結果、略語は [README.md](README.md) にある。テストの式は [management/checks.md](../../../waiso-auth/management/checks.md)「EVM」「JCL」にある。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [README.md](README.md) | MG の規則の表の一覧、意図した結果、判定者の決定の方法、略語 |
| [management/checks.md](../../../waiso-auth/management/checks.md) | EVM の値、JCL の推定の式、テストの $\psi_q$ |
| [management/rules.md](../../../waiso-auth/management/rules.md) | 元にした行、$\Theta^{0}_{\text{MG}}$、$\Theta^{\varnothing}_{\text{MG}}$ |
| [review.md](review.md) | JCL の 0.70 と理由の規則 WR-42、WR-19 |

## 規格と、規則を立てた範囲

| 規格 | 版 | 規則を立てた範囲 | 原文のユニット |
|---|---|---|---|
| GAO-20-195G | 2020-03 | 表 23 と、その後の本文（p. 258） | table-23 |
| NPR 7120.5F | F（2021-08-03 発効、Change 4） | 2.4.4.4 | 2.4.4.4 |
| ECSS-M-ST-80C | 2008-07-31 | 5.2.1 の図 5-5、図 5-6 | 5.2.1 |

版は src/WAISO-harness/data/standards.tsv の版である。3 本とも、発行元が全文を無料で公開している。原文のユニットは .work/units/waiso/ にある。水準は、どの規則も本文である。規則の列は、根拠の箇条の原文の文である。

NID 7120.148 の 2.4.4.4 のユニットは、NPR 7120.5F の同じ箇条と同じ文である。そのため、規格の列には NPR 7120.5F を記載した（[README.md](README.md)「元にした行から変えた点」）。JCL の意味は、NPR 7120.5F の 2.4.3.1 の b にある。JCL は、残りの全ての作業を、予算の水準以下で、かつ計画した完了の日以前に完了する確率である。

## 規則を立てていない範囲

- EAC の計算の方法（GAO-20-195G の表 23 の前後）。調査した範囲に式がないので、EAC の式は成果物が記載する（management/checks.md「EVM」）。
- リスクの重大さと起こりやすさの尺度の定義（ECSS-M-ST-80C の 5.2.1.2 の e）。80C は、図 5-3 と図 5-4 の尺度を例とし、尺度はプロジェクトが決定する。

## 規則の表

| ID | 規格 | 箇条 | 水準 | 範囲 | 対象 | テスト | 規則 | パラメーター | 判定者 | 分野 | 重大 | 件数 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WR-11 | GAO-20-195G | 表 23 | 知識 | S | コストと工数の報告、タスクの計画 | mg-evm | A rule of thumb is that if the TCPI is more than 5 percentage points higher than the CPI, the EAC is too optimistic. | {"kinds": ["tcpi", "parameter-late"], "max": 0.05, "parameters": ["eac"]} | P | MG | 0 | なし |
| WR-12 | GAO-20-195G | 表 23 | 本文 | S | コストと工数の報告 | mg-evm | Using this information, management could decide to reallocate resources, where possible, from activities that might be ahead of schedule (SPI greater than 1.10) to help activities that are struggling (SPI less than 0.90) to get back on track. | {"kinds": ["spi"], "range": [0.90, 1.10]} | P | MG | 0 | 3 |
| WR-13 | GAO-20-195G | 表 23 | 本文 | S | コストと工数の報告、タスクの計画 | mg-evm | Like variances, performance indexes should be investigated. | {"threshold": "artifact", "compare": ">=", "tolerance": 0.005, "metric": "cpi"} | P | MG | 0 | なし |
| WR-14 | NPR 7120.5F | 2.4.4.4 | 本文 | S | SEMP、コストの見積りの報告、タスクの計画 | mg-jcl | At KDP C, Mission Directorates shall ensure funding for single-project programs (regardless of LCC) and projects with an estimated LCC greater than $250M is consistent with the Management Agreement and in no case less than the equivalent of a 50 percent JCL or as approved by the Decision Authority. | {"kinds": ["jcl-floor", "parameter-late"], "parameters": ["jcl_distribution", "jcl_samples", "jcl_seed"], "floor": 0.5} | P | MG | 1 | なし |
| WR-15 | ECSS-M-ST-80C | 5.2.1 | 知識 | S | リスク評価の報告 | mg-risk-index | Establishment of criteria to determine the actions to be taken on risks of various risk magnitudes and the associated risk decision levels in the project structure (as in the example in Figure 5-6). | {"unacceptable": ["E4", "E5", "D5"]} | P | MG | 1 | なし |

範囲が S の規則のテストは、MG のテストのパッケージを作成するまで、[management/checks.md](../../../waiso-auth/management/checks.md) が規定する。

## 判定者、重大、件数の理由

どの規則も、範囲が S で、[WAISO-Auth の generalization.md](../../../waiso-auth/generalization.md)「判定者の分類の方法」の P の条件を満たす。EVM の値と JCL は記録から計算でき、リスクの指標はリスク評価の報告の登録簿にある。そのため、判定者の理由の列は「なし」にした。

| ID | 判定者の理由 | 重大の理由 | 件数の理由 |
|---|---|---|---|
| WR-11 | なし | GAO-20-195G の経験則（rule of thumb）では、TCPI が CPI より 0.05 を超えて高い EAC は楽観的である。違反しても、コストの予測は計算できる。 | TCPI と CPI は、成果物ごとに 1 組の値なので、件数で上げる必要がない。 |
| WR-12 | なし | 違反しても、SPI の値は報告にあり、遅延した作業を特定できる。 | 範囲の外の作業は、報告の作業ごとに 1 件出る。3 件以上の記載漏れは、報告を作成する手順の誤りと判断する。 |
| WR-13 | なし | CPI の低さは、作業の実績の状態を表す。報告は審査でき、処置はマネジメントが取る。 | テストは、成果物ごとに 1 個の値を返すので、件数で上げる必要がない。 |
| WR-14 | なし | 2.4.4.4 は、資金を、どの場合も 50 パーセントの JCL に相当する額以上にするか、決定の権限者が承認した額にすることを求める。JCL が 0.50 未満の計画では、予算の中で、かつ計画した期日までに、残りの作業を完了する確率が 0.50 に満たない。 | JCL は、計画ごとに 1 個の値なので、件数で上げる必要がない。 |
| WR-15 | なし | 図 5-6 は、この 3 個の指標のリスクを受け入れられないとする。これらのリスクを受け入れた計画は、プロジェクトの中止に至る結果を管理しない。 | 1 件の受入れで計画の結果を損なうので、件数で上げる必要がない。 |

## パラメーターの値と根拠

### kinds

management/checks.md は、mg-evm と mg-jcl の指摘の種類を規定していない。このファイルと [review.md](review.md) で、次の種類を規定する。

- tcpi：TCPI から CPI を引いた差が max を超える（WR-11）。
- spi：SPI が range の外にある作業について、同じ報告期間の日程の進捗の報告に、それらの作業の間で資源を移す対策の案も、移さない理由もない（WR-12）。対策の案は、ECSS-M-ST-60C の C.2.1 の項目「proposal of remedy actions」に該当する。
- jcl-floor：JCL が min より小さい（WR-14）。
- jcl-reason：JCL が 0.70 より小さく、レビューの決定の記録に理由がない（review.md の WR-42）。

### 既定の値

次の値は、$\Theta^{0}_{\text{MG}}$ の値である。人間が承認した後に、テストが使用する（決定 57）。

- WR-11 の max の 0.05：GAO-20-195G の p. 258 の、5 ポイントの経験則。
- WR-12 の range の 0.90 と 1.10：同じページの、資源を移す例の値。GAO-20-195G は、資源を移すかを、マネジメントが決定できるとする。そのため、テストは、資源を移す対策の案か、移さない理由のどちらかを求める。
- WR-14 の min の 0.50：NPR 7120.5F の 2.4.4.4。NPR 7120.5F は、2.4.4.4 の値を、単一プロジェクトのプログラムと、推定のライフサイクルコストが 2.5 億ドルを超えるプロジェクトに適用する。単一プロジェクトのプログラムには、ライフサイクルコストによらず適用する。決定 57 で、この値を規模によらず全ての計画に適用する。
- WR-15 の unacceptable の E4、E5、D5：ECSS-M-ST-80C の図 5-6 の、受け入れられないリスクの例。80C は、図の指標を例とする。決定 57 で、この 3 個を既定の値にした。テストは、受け入れたリスクの指標が、この 3 個のどれでもないかを判定する。

### WR-13 の threshold、compare、tolerance、metric

- threshold：artifact。GAO-20-195G は、1.0 を下回る CPI の調査を求めるが、合否のしきい値を規定しない（management/rules.md の $\Theta^{\varnothing}_{\theta}$）。そのため、成果物が評価の前に記載する（決定 57）。テストは、記録から計算した CPI が、このしきい値以上かを判定する。
- compare：CPI は大きいほど良いので、>= にした。
- tolerance：0.005。GAO-20-195G は、CPI と SPI を小数点以下 2 桁の値で示す。成果物が CPI を 2 桁に丸めて記載するとき、記録から計算した値との差は 0.005 以下である。
- metric：cpi は、出来高（BCWP）を実コスト（ACWP）で割った値である（表 23）。

### parameters

- WR-11 の eac：EAC の式の文字列。コストと工数の報告とタスクの計画が記載する（management/rules.md の、成果物が記載する計算の値の節）。TCPI の分母に使用する。
- WR-14 の jcl_distribution、jcl_samples、jcl_seed：JCL は、三点の見積り（楽観、最頻、悲観の値）から所要時間とコストの標本を作成し、標本のうち予算と期日を共に満たす割合で推定する（management/checks.md「JCL」）。jcl_distribution は標本を作成する分布、jcl_samples は標本の数、jcl_seed は乱数の種である。SEMP、コストの見積りの報告、タスクの計画が記載する。

## 本文で確認する点

このファイルの規則は、どれも水準が本文である。本文で確認する点はない。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-29 | 最初の版 |
| 2026-11-29 | 規則の列を、根拠の箇条の原文の文にした。規則を立てた範囲から、規則のない 2.4.3.1 を除いた |
| 2026-11-30 | パラメーターの kinds と metric を、テストの実装（src/WAISO-harness/waiso_for_management/checks/）の出力する名前に合わせた。テスト test_rule_kinds.py で照合する |
