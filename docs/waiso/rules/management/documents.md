# MG の段階の成果、PMP、SEMP、ConOps に必須の項目の規則の表

## 範囲

このファイルは、MG の 17 個の規則を収録する。対象は、次の型の成果物である。

- SEMP、PMP、ConOps
- リスク評価の報告（段階に共通の成果の記録）

16 個はプログラムが判定し、1 個はエディターが判定する。表の形と記述の規則は [../README.md](../README.md) に、MG の規則の表の一覧と意図した結果は [README.md](README.md) にある。WBS、WPD、日程、コストの見積りの報告の項目の規則は [documents-schedule-cost.md](documents-schedule-cost.md) に、リスク管理の計画とリスク評価の報告の項目の規則は [documents-risk.md](documents-risk.md) にある。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [README.md](README.md) | MG の規則の表の一覧、意図した結果、判定者の決定の方法、略語 |
| [management/checks.md](../../../waiso-auth/management/checks.md) | テスト mg-items の $\psi_q$ |
| [management/formalization.md](../../../waiso-auth/management/formalization.md) | MG の型、成果物の表の記号 |
| [../document-items.md](../document-items.md) | 内容の近い規則 WD-13、WD-14 |

## 規格と、規則を立てた範囲

| 規格 | 版 | 規則を立てた範囲 | 原文のユニット |
|---|---|---|---|
| ISO/IEC/IEEE 24748-1 | 2024（第 2 版） | 5.1 | 5.1 |
| ECSS-M-ST-10C Rev.1 | 2009-03-06（Rev.1） | 附属書 A.2.1 | A.2.1 |
| ISO/IEC/IEEE 24748-4 | 2026（第 2 版） | 1、6.3.1〜6.3.11 | 1、toc |
| ISO/IEC/IEEE 16326 | 2019（第 2 版） | 1.1、7.2〜7.10 | 1、toc |
| ISO/IEC/IEEE 29148 | 2018（第 2 版） | 1、附属書 B.2 | 1、toc |

版は src/WAISO-harness/data/standards.tsv の版である。24748-1 は、決定 52 で本文を入手した規格である。購入した本文のユニットは docs/md-ref/WAISO-JP/mg-planning/iso-iec-ieee-24748-1/ にあり、同じ箇条のユニットは .work/units/waiso/ にもある。ほかの規格のユニットは .work/units/waiso/ にある。

規則の水準は、ECSS-M-ST-10C Rev.1 の規則が本文で、ほかの規格の規則が知識である。24748-1 の 5.1 の文は、規定の表現（shall など）を含まないので、水準を知識にした。24748-4、16326、29148 の箇条 6.3、7、附属書 B.2 の本文は、入手したプレビューにない（[translation-docs-management-math.md](../../translation-docs-management-math.md)「ユニットにできなかった節」）。この 3 本の規則の列は、節「根拠にした資料」の資料の文である。規則の節の一覧は、目次の節の題名による。

## 規則の表

| ID | 規格 | 箇条 | 水準 | 範囲 | 対象 | テスト | 規則 | パラメーター | 判定者 | 分野 | 重大 | 件数 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WR-20 | ISO/IEC/IEEE 24748-1 | 5.1 | 知識 | S | SEMP | mg-items | Plans and exit criteria for the stage are provided for common use by stakeholders, including records of their preliminary and revised versions. | {"names": {"stage_plans": ["段階の計画"], "exit_criteria": ["出口の条件"], "history": ["変更の履歴"]}} | P | MG | 0 | 3 |
| WR-21 | ISO/IEC/IEEE 24748-1 | 5.1 | 知識 | S | リスク評価の報告 | mg-items | Risks and mitigating actions are identified for common use by stakeholders, including records of their preliminary and revised versions. | {"yaml": ["risks"], "names": {"mitigations": ["低減の処置"], "history": ["変更の履歴"]}} | P | MG | 0 | なし |
| WR-22 | ISO/IEC/IEEE 24748-1 | 5.1 | 知識 | F | SEMP | なし | Technical debt and its implications for other stages are assessed. | なし | L | MG | 0 | なし |
| WR-23 | ECSS-M-ST-10C Rev.1 | A.2.1 | 本文 | S | PMP | mg-items | The PMP shall contain a description of the purpose, objective and the reason prompting its preparation (e.g. program or project reference and phase). | {"names": {"purpose": ["目的"], "objective": ["目標"], "reason": ["作成の理由"]}} | P | MG | 0 | なし |
| WR-45 | ECSS-M-ST-10C Rev.1 | A.2.1 | 本文 | S | PMP | mg-items | The PMP shall list the applicable and reference documents used in support of the generation of the document. | {"names": {"references": ["参照するドキュメント"]}} | P | MG | 0 | なし |
| WR-46 | ECSS-M-ST-10C Rev.1 | A.2.1 | 本文 | S | PMP | mg-items | The PMP shall briefly describe the objective and constraints of the project in conformance with the project requirements documents. | {"names": {"project_objective": ["プロジェクトの目標"], "project_constraints": ["プロジェクトの制約"]}} | P | MG | 0 | なし |
| WR-47 | ECSS-M-ST-10C Rev.1 | A.2.1 | 本文 | S | PMP | mg-items | The PMP shall describe the project organization approach in conformance with the requirements as defined in clause 5.2. | {"names": {"organization": ["プロジェクトの組織"]}} | P | MG | 0 | なし |
| WR-48 | ECSS-M-ST-10C Rev.1 | A.2.1 | 本文 | S | PMP | mg-items | The PMP shall describe the project breakdown structures approach in conformance with the project breakdown structure requirements as defined in clause 5.3 and identify the title of individual documents called up by these requirements. | {"names": {"breakdown": ["プロジェクトの分解構成"], "breakdown_documents": ["分解構成のドキュメントの題名"]}} | P | MG | 0 | なし |
| WR-49 | ECSS-M-ST-10C Rev.1 | A.2.1 | 本文 | S | PMP | mg-items | The PMP shall describe the configuration, information and documentation management approach, as defined in ECSS-M-ST-40, Annex A. | {"names": {"configuration_management": ["構成の管理"], "information_management": ["情報の管理"], "documentation_management": ["ドキュメントの管理"]}} | P | MG | 0 | なし |
| WR-50 | ECSS-M-ST-10C Rev.1 | A.2.1 | 本文 | S | PMP | mg-items | The PMP shall describe the cost and schedule management approach, as defined in ECSS-M-ST-60. | {"names": {"cost_management": ["コストの管理"], "schedule_management": ["日程の管理"]}} | P | MG | 0 | なし |
| WR-51 | ECSS-M-ST-10C Rev.1 | A.2.1 | 本文 | S | PMP | mg-items | The PMP shall describe the integrated logistic support approach, as defined in ECSS-M-ST-70. | {"names": {"logistic_support": ["統合ロジスティクス支援"]}} | P | MG | 0 | なし |
| WR-52 | ECSS-M-ST-10C Rev.1 | A.2.1 | 本文 | S | PMP | mg-items | The PMP shall briefly describe the risk management approach which is described in more detail in a rolled-out risk management policy and plan, as defined in ECSS-M-ST-80, Annexes A and B. | {"names": {"risk_management": ["リスク管理"]}} | P | MG | 0 | なし |
| WR-53 | ECSS-M-ST-10C Rev.1 | A.2.1 | 本文 | S | PMP | mg-items | The PMP shall describe the product assurance management approach, including the proposed breakdown into PA disciplines and the interfaces between these disciplines, as defined in ECSS-Q-ST-10, Annex A. | {"names": {"product_assurance": ["製品保証の管理"], "product_assurance_disciplines": ["製品保証の専門分野"], "product_assurance_interfaces": ["製品保証の専門分野の間のインターフェース"]}} | P | MG | 0 | なし |
| WR-54 | ECSS-M-ST-10C Rev.1 | A.2.1 | 本文 | S | PMP | mg-items | The PMP shall describe the engineering management approach, including the proposed breakdown into engineering disciplines and the interfaces between these disciplines, as defined in ECSS-E-ST-10, Annex D. | {"names": {"engineering": ["エンジニアリングの管理"], "engineering_disciplines": ["エンジニアリングの専門分野"], "engineering_interfaces": ["エンジニアリングの専門分野の間のインターフェース"]}} | P | MG | 0 | なし |
| WR-30 | ISO/IEC/IEEE 24748-4 | 1、6.3.1〜6.3.11 | 知識 | S | SEMP | mg-items | provides requirements and guidance for the content of the required information item. | {"names": {"scope_objectives": ["目的、範囲、目標"], "assumptions": ["前提、依存関係、制約"], "schedule_budget": ["日程と予算の要約"], "references": ["参照するドキュメント"], "definitions": ["定義", "用語と定義"], "technical_organization": ["技術の組織"], "life_cycle_model": ["ライフサイクルモデルの選択と適応"], "process_model": ["プロセスモデルの選択とテーラリング"], "infrastructure": ["必要な基盤とサービス"], "communications": ["コミュニケーション"], "tools_methods": ["ツール、方法、技法"]}} | P | MG | 0 | 3 |
| WR-31 | ISO/IEC/IEEE 16326 | 1.1、7.2〜7.10 | 知識 | S | PMP | mg-items | This document specifies the required content of the project management plan (PMP). | {"names": {"front_matter": ["前付け"], "project_overview": ["プロジェクトの概要"], "references": ["参照するドキュメント"], "definitions": ["定義", "用語と定義"], "project_context": ["プロジェクトの背景"], "project_planning": ["プロジェクトの計画"], "assessment_control": ["プロジェクトの評価と制御"], "product_delivery": ["製品の納品"], "supporting_processes": ["支援のプロセス"]}} | P | MG | 0 | 3 |
| WR-32 | ISO/IEC/IEEE 29148 | 1、B.2 | 知識 | S | ConOps | mg-items | specifies the required contents of the required information items | {"names": {"purpose": ["目的"], "scope": ["範囲"], "strategic_plan": ["戦略の計画"], "effectiveness": ["有効性"], "overall_operation": ["運用の全体"], "governance": ["ガバナンス"]}} | P | MG | 0 | 3 |

範囲が S の規則のテストは、MG のテストのパッケージを作成するまで、[management/checks.md](../../../waiso-auth/management/checks.md) が規定する。

## 根拠にした資料

水準が知識の規則の文は、次の資料の文である。どの資料も、.work/units/waiso/units.jsonl のユニットである。

| ID | 資料 | 資料の文の場所 |
|---|---|---|
| WR-30 | ISO/IEC/IEEE 24748-4:2026 の適用範囲（ユニット 1）と目次（ユニット toc） | 適用範囲の 3 個目の項目。節の一覧は、目次の 6.3.1〜6.3.11 |
| WR-31 | ISO/IEC/IEEE 16326:2019 の適用範囲（ユニット 1）と目次（ユニット toc） | 1.1 の 2 個目の段落の最初の文。節の一覧は、目次の 7.2〜7.10 |
| WR-32 | ISO/IEC/IEEE 29148:2018 の適用範囲（ユニット 1）と目次（ユニット toc） | 適用範囲の 4 個目の項目。節の一覧は、目次の B.2.1〜B.2.6 |

## 判定者、重大、件数の理由

範囲が S の 16 個の規則は、[WAISO-Auth の generalization.md](../../../waiso-auth/generalization.md)「判定者の分類の方法」の P の条件を満たす。節と欄の有無は、YAML の欄と見出しの木で判定できる。項目の節がなくても、ほかの項目は審査できる。そのため、項目の規則の重大は 0 にした。PMP の A.2.1 の規則は、1 個の規則が 1 個の節の項目を求める。項目は規則ごとに 3 個以下なので、件数は「なし」にした。

| ID | 判定者の理由 | 重大の理由 | 件数の理由 |
|---|---|---|---|
| WR-20 | なし | 24748-1 は指針で、5.1 は段階に共通の成果を列挙する。出口の条件の節がなくても、ほかの段階の節は審査できる。 | 項目は 3 個ある。3 件の欠けは、SEMP を作成する手順の誤りと判断する。 |
| WR-21 | なし | 違反しても、今の版のリスクと処置は審査できる。 | 改訂の記録は報告ごとに 1 個なので、件数で上げる必要がない。 |
| WR-22 | 影響の評価があるかは、SEMP と段階の計画の文を照合して判定する。エディターは、2 個のドキュメントの文字を参照できる。人間を判定者にする理由はない。 | 24748-1 は指針で、5.1 は段階に共通の成果を列挙する。違反しても、SEMP のほかの節は審査できる。 | 評価は SEMP ごとに 1 個なので、件数で上げる必要がない。 |
| WR-23 | なし | 節が欠けても、ほかの管理の方針は審査できる。 | 節は PMP ごとに 1 個なので、件数で上げる必要がない。 |
| WR-45〜WR-54 | なし | 理由は WR-23 と同じである。 | 理由は WR-23 と同じである。 |
| WR-30 | なし | 理由は WR-23 と同じである。水準が知識なので、所見は懸念事項になる。 | 節は 11 個ある。3 件以上の欠けは、SEMP を作成する手順の誤りと判断する。 |
| WR-31 | なし | 理由は WR-30 と同じである。 | 節は 9 個ある。3 件以上の欠けは、PMP を作成する手順の誤りと判断する。 |
| WR-32 | なし | 理由は WR-30 と同じである。 | 節は 6 個ある。3 件以上の欠けは、ConOps を作成する手順の誤りと判断する。 |

## 必須の項目

テスト mg-items は、規則の ID ごとに、パラメーターの yaml の欄と names の見出しの有無を判定する。項目は、規則の列の原文の文が求める項目である。原文の文が列挙する名詞句を、1 個ずつ項目にした。同じ内容の項目には、型によらず、同じキーと見出しの名前を使用する。例えば、目的は purpose、参照するドキュメントは references である。括弧の中は、原文の項目の番号か節の番号である。

- WR-20：段階の計画、出口の条件、変更の履歴（5.1）
- WR-21：欄 risks、低減の処置、変更の履歴（5.1）
- WR-23：目的、目標、作成の理由（A.2.1 の 1）
- WR-45：参照するドキュメント（2）
- WR-46：プロジェクトの目標、プロジェクトの制約（3）
- WR-47：プロジェクトの組織（4）
- WR-48：プロジェクトの分解構成、分解構成のドキュメントの題名（5）
- WR-49：構成の管理、情報の管理、ドキュメントの管理（6）
- WR-50：コストの管理、日程の管理（7）
- WR-51：統合ロジスティクス支援（8）
- WR-52：リスク管理（9）
- WR-53：製品保証の管理、製品保証の専門分野、製品保証の専門分野の間のインターフェース（10）
- WR-54：エンジニアリングの管理、エンジニアリングの専門分野、エンジニアリングの専門分野の間のインターフェース（11）
- WR-30：目次の 11 個の節の題名（6.3.1〜6.3.11）
- WR-31：目次の 9 個の節の題名（7.2〜7.10）
- WR-32：目次の 6 個の節の題名（B.2.1〜B.2.6）

## パラメーターの値と根拠

パラメーターの yaml は、YAML の欄の名前の列である。names は、項目のキーから見出しの名前の列への対応である。見出しの名前は、原文の項目の名前の和訳である。値の根拠は、各規則の規則の列の原文の文と、節「根拠にした資料」の目次の節の題名である。WR-21 の欄 risks は、テスト mg-risk-index が読み込むリスクの登録簿の欄である。WR-20 と WR-21 の「records of their preliminary and revised versions」は、変更の履歴の見出しで判定する。人間が承認するまで、パラメーターの値はテストに使用されない。

## 既にある規則との統合

このファイルの規則と内容の近い既にある規則は、WD-13 と WD-14 である。統合した行は 0 個である。統合しなかった理由は、[README.md](README.md)「既にある規則との統合」にある。

## 本文で確認する点

水準が知識の WR-30〜WR-32 は、本文を入手した後に、次の点を確認する。

- WR-30：24748-4 の 6.3.1〜6.3.11 が、SEMP の節として要求（shall）か推奨（should）か。
- WR-31：16326 の 7.2〜7.10 の各節が、PMP の必須の節か。7.3 と 7.6〜7.8 の下の節を、項目に追加するか。
- WR-32：29148 の B.2.1〜B.2.6 が、ConOps の必須の節か。B.2.5 と B.2.6 の下の節を、項目に追加するか。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-29 | 最初の版 |
| 2026-11-29 | 規則の列を、根拠の箇条の原文の文と、根拠にした資料の文にした。WR-23 を、A.2.1 の 11 個の文ごとに、WR-23 と WR-45〜WR-54 に分割した。WR-22 の判定者を、H から L にした。WBS、WPD、日程、コストの見積りの報告の規則を documents-schedule-cost.md に、リスク管理の計画とリスク評価の報告の規則を documents-risk.md に移した |
| 2026-11-30 | テスト mg-items の 16 個の規則のパラメーターに、原文の文が求める項目を yaml と names で記載した。節「必須の項目」と「パラメーターの値と根拠」を、パラメーターに合わせて改めた。題名を改め、規則の水準の文と PMP の件数の理由を表に合わせた |
