# MG のレビューの決定の記録の規則の表（重大な RID、決定、JCL の理由）

## 範囲

このファイルは、MG の 4 個の規則を収録する。対象は、レビューの決定の記録（REVD）である。3 個はプログラムが判定し、1 個はエディターが判定する。表の形と記述の規則は [../README.md](../README.md) に、MG の規則の表の一覧と意図した結果は [README.md](README.md) にある。レビューの合格基準と決定の式は、[management/rules.md](../../../waiso-auth/management/rules.md)「レビューの合格基準と決定」にある。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [README.md](README.md) | MG の規則の表の一覧、意図した結果、判定者の決定の方法、略語 |
| [management/checks.md](../../../waiso-auth/management/checks.md) | テスト mg-gate と mg-jcl の $\psi_q$ |
| [management/rules.md](../../../waiso-auth/management/rules.md) | 元にした行、決定の選択肢 $\mathrm{dec}(k)$ |
| [cost-risk.md](cost-risk.md) | JCL の下限の規則 WR-14、mg-jcl の指摘の種類 |

## 規格と、規則を立てた範囲

| 規格 | 版 | 規則を立てた範囲 | 原文のユニット |
|---|---|---|---|
| ECSS-M-ST-10-01C | 2008-11-15 | 5.6 | 5.6 |
| ISO/IEC/IEEE 24748-1 | 2024（第 2 版） | 4.3.2 の表 1 | 4.3.2 |
| NPR 7120.5F | F（2021-08-03 発効、Change 4） | 2.4.4.2、2.4.4.3 | 2.4.4.2、2.4.4.3 |

版は src/WAISO-harness/data/standards.tsv の版である。24748-1 は、決定 52 で本文を入手した規格である。購入した本文のユニットは docs/md-ref/WAISO-JP/mg-planning/iso-iec-ieee-24748-1/ にあり、同じ箇条のユニットは .work/units/waiso/ にもある。ほかの 2 本の原文のユニットは .work/units/waiso/ にある。水準は、どの規則も本文である。規則の列は、根拠の箇条の原文の文である。

NID 7120.148 の 2.4.4.2 と 2.4.4.3 のユニットは、NPR 7120.5F の同じ箇条と同じ文である。そのため、規格の列には NPR 7120.5F を記載した。

## 規則を立てていない範囲

- RID の様式の内容（ECSS-M-ST-10-01C の 5.6 の c と附属書 B）。附属書 B は、原文のユニットの範囲の外にある。
- 顧客がレビューの処置を監視すること（5.6 の d）と、問題を提起した者に処置の完了を知らせること（5.6 の e）。どちらも組織の作業で、レビューの決定の記録では確認できない。

## 規則の表

| ID | 規格 | 箇条 | 水準 | 範囲 | 対象 | テスト | 規則 | パラメーター | 判定者 | 分野 | 重大 | 件数 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WR-17 | ECSS-M-ST-10-01C | 5.6 | 本文 | S | レビューの決定の記録 | mg-gate | A RID shall be considered as closed when the disposition and any associated actions have been agreed by all parties. | {"kinds": ["open-rid"]} | P | MG | 1 | なし |
| WR-18 | ISO/IEC/IEEE 24748-1 | 4.3.2 | 知識 | S | レビューの決定の記録 | mg-gate | Also shown are the principal purposes of each of these stages and the possible decision options used to manage the achievement and risk associated with progression through the life cycle. | {"kinds": ["no-decision"]} | P | MG | 1 | なし |
| WR-42 | NPR 7120.5F | 2.4.4.2、2.4.4.3 | 本文 | S | レビューの決定の記録 | mg-jcl | At KDP B and KDP C, any JCL approved by the Decision Authority at less than 70 percent shall be justified and documented in a Decision Memorandum. | {"kinds": ["jcl-reason", "parameter-late"], "parameters": ["jcl_distribution", "jcl_samples", "jcl_seed"], "target": 0.7} | P | MG | 0 | なし |
| WR-19 | NPR 7120.5F | 2.4.4.3 | 本文 | F | レビューの決定の記録 | なし | At KDP B and KDP C, any JCL approved by the Decision Authority at less than 70 percent shall be justified and documented in a Decision Memorandum. | なし | L | MG | 0 | なし |

範囲が S の規則のテストは、MG のテストのパッケージを作成するまで、[management/checks.md](../../../waiso-auth/management/checks.md) が規定する。

WR-42 と WR-19 は、2.4.4.3 の同じ文を根拠にする。WR-42 は、理由が記録されているか（documented）を、プログラムが判定する。WR-19 は、記録された理由が JCL を正当化するか（justified）を、エディターが判定する。

## 判定者、重大、件数の理由

WR-17、WR-18、WR-42 は、範囲が S で、[WAISO-Auth の generalization.md](../../../waiso-auth/generalization.md)「判定者の分類の方法」の P の条件を満たす。RID の分類と状態、決定、理由の有無は、レビューの決定の記録の欄にある。

| ID | 判定者の理由 | 重大の理由 | 件数の理由 |
|---|---|---|---|
| WR-17 | なし | 5.6 の b は、レビューの目的に影響する問題を重大（Major）な RID とする。閉じていない重大な RID があると、レビューの目的を達成したかを決定できない。 | 1 件の重大な RID でレビューの目的が損なわれるので、件数で上げる必要がない。 |
| WR-18 | なし | 決定がない記録では、次の段階に進むかが分からない。 | 決定は記録ごとに 1 個なので、件数で上げる必要がない。 |
| WR-42 | なし | 違反しても、JCL の下限は WR-14 で審査できる。理由は、記録に追記できる。 | 理由は記録ごとに 1 個なので、件数で上げる必要がない。 |
| WR-19 | 理由が JCL を正当化するかは、レビューの決定の記録と、リスク評価の報告と、コストの見積りの報告の文を照合して判定する。エディターは、3 個のドキュメントの文字を参照できる。理由を認めるかは、2.4.4.3 の決定の権限者が最終的に決定する。この決定は、人間が確認できる。そのため、判定者は原則のとおり L にした（[README.md](README.md)「判定者の決定の方法」）。 | 理由を認めるかは、2.4.4.3 が決定の権限者に任せる判断である。理由の有無は、WR-42 が判定する。 | 理由は記録ごとに 1 個なので、件数で上げる必要がない。 |

## パラメーターの値と根拠

### kinds

management/checks.md は、mg-gate の指摘の種類を規定していない。このファイルで、次の 2 個の種類を規定する。

- rid：重大（Major）に分類した RID のうち、閉じていない RID がある（WR-17）。RID が閉じるのは、処置と付随する作業を全ての関係者が合意したときである（5.6 の f）。RID の分類は、5.6 の b の重大と軽微（Minor）である。
- decision：レビューの決定の記録に決定がないか、決定が表 1 の決定の選択肢のどれでもない（WR-18）。テストは、記録が表 1 の 5 個の決定の選択肢のうち 1 個を決定として有するかを判定する。

mg-jcl の種類 jcl-reason は、[cost-risk.md](cost-risk.md)「kinds」にある。

### 決定の選択肢

表 1 の 5 個の決定の選択肢（Decision options）は、management/rules.md の $\mathrm{dec}(k)$ の 5 個である。

- Begin subsequent stage or stages（次の段階を開始する）
- Continue this stage（この段階を継続する）
- Go to or restart another stage（ほかの段階に移行するか、再実施する）
- Hold project activity（プロジェクトの作業を停止して待機する）
- Terminate project（プロジェクトを終了する）

### WR-42 の min と parameters

min の 0.70 は、NPR 7120.5F の 2.4.4.2 の値で、$\Theta^{0}_{\text{MG}}$ の値である。テストは、人間が承認した後に、この値を使用する（決定 57）。決定 57 で、この値を規模によらず全ての計画に適用する。テストは、計画の JCL が 0.70 より小さいとき、レビューの決定の記録に理由があるかを判定する。parameters は、[cost-risk.md](cost-risk.md) の WR-14 と同じキーで、JCL を計算する分布、標本の数、乱数の種である。

## 本文で確認する点

このファイルの規則は、どれも水準が本文である。本文で確認する点はない。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-29 | 最初の版 |
| 2026-11-29 | 規則の列を、根拠の箇条の原文の文にした。WR-19 の判定者を、H から L にした |
| 2026-11-30 | パラメーターの kinds と metric を、テストの実装（src/WAISO-harness/waiso_for_management/checks/）の出力する名前に合わせた。テスト test_rule_kinds.py で照合する |
