# MG のリスク管理の計画とリスク評価の報告に必須の項目の規則の表

## 範囲

このファイルは、MG の 20 個の規則を収録する。対象は、リスク管理の計画とリスク評価の報告である。どの規則も、プログラムが判定する。表の形と記述の規則は [../README.md](../README.md) に、MG の規則の表の一覧と意図した結果は [README.md](README.md) にある。リスクの指標の規則 WR-15 は [cost-risk.md](cost-risk.md) に、段階に共通のリスクの記録の規則 WR-21 は [documents.md](documents.md) にある。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [README.md](README.md) | MG の規則の表の一覧、意図した結果、判定者の決定の方法、略語 |
| [management/checks.md](../../../waiso-auth/management/checks.md) | テスト mg-items の $\psi_q$ |
| [management/formalization.md](../../../waiso-auth/management/formalization.md) | MG の型、成果物の表の記号 |

## 規格と、規則を立てた範囲

| 規格 | 版 | 規則を立てた範囲 | 原文のユニット |
|---|---|---|---|
| ECSS-M-ST-80C | 2008-07-31 | 附属書 B.2.1、C.2.1 | annex-b、annex-c |

版は src/WAISO-harness/data/standards.tsv の版である。発行元が全文を無料で公開している。原文のユニットは .work/units/waiso/ にある。水準は、どの規則も本文である。規則の列は、根拠の箇条の原文の文である。

## 規則を立てていない範囲

テスト mg-items は、節ごとに 1 個の項目の有無を判定する。そのため、規則は各節の最初の要求の文に立てた。次に列挙する文には、規則を立てていない。

- B.2.1 の 3 の b と 8 の b（要求の文）。それぞれの節の有無は、WR-68 と WR-73 が判定する。
- B.2.1 の 8 の c、9 の b と c、10 の b と c（推奨の文）と、8 の d（許容の文）
- B.2.2 の特記事項（許容の文）
- C.2.1 の 6 の b（要求の文）。節の有無は、WR-80 が判定する。

## 規則の表

| ID | 規格 | 箇条 | 水準 | 範囲 | 対象 | テスト | 規則 | パラメーター | 判定者 | 分野 | 重大 | 件数 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WR-34 | ECSS-M-ST-80C | B.2.1 | 本文 | S | リスク管理の計画 | mg-items | The introduction shall describe the purpose and objective of the risk management plan. | {"names": {"purpose": ["目的"], "objective": ["目標"]}} | P | MG | 0 | なし |
| WR-67 | ECSS-M-ST-80C | B.2.1 | 本文 | S | リスク管理の計画 | mg-items | The risk management plan shall contain the list of applicable and reference documents, used to support the generation of the document. | {"names": {"references": ["参照するドキュメント"]}} | P | MG | 0 | なし |
| WR-68 | ECSS-M-ST-80C | B.2.1 | 本文 | S | リスク管理の計画 | mg-items | The risk management plan shall describe the risk management organization of the project | {"names": {"risk_organization": ["リスク管理の組織"]}} | P | MG | 0 | なし |
| WR-69 | ECSS-M-ST-80C | B.2.1 | 本文 | S | リスク管理の計画 | mg-items | The risk management plan shall contain a link to the applicable risk management policy document. | {"names": {"risk_policy": ["リスク管理の方針"]}} | P | MG | 0 | なし |
| WR-70 | ECSS-M-ST-80C | B.2.1 | 本文 | S | リスク管理の計画 | mg-items | The risk management plan shall describe the structure, the rules and the procedures used to document the results of the risk management and the follow-up process. | {"names": {"record_structure": ["記録の構造"], "record_rules": ["記録の規則"], "record_procedures": ["記録と追跡の手順"]}} | P | MG | 0 | なし |
| WR-71 | ECSS-M-ST-80C | B.2.1 | 本文 | S | リスク管理の計画 | mg-items | The risk management plan shall contain a brief description of the project, including the project management approach. | {"names": {"project_summary": ["プロジェクトの要約"], "management_approach": ["プロジェクトの管理の方法"]}} | P | MG | 0 | なし |
| WR-72 | ECSS-M-ST-80C | B.2.1 | 本文 | S | リスク管理の計画 | mg-items | The risk management plan shall describe how the risk management process is implemented. | {"names": {"risk_implementation": ["リスク管理の実施の方法"]}} | P | MG | 0 | なし |
| WR-73 | ECSS-M-ST-80C | B.2.1 | 本文 | S | リスク管理の計画 | mg-items | The risk management plan shall describe the identification and assessment process and procedures for examining the critical risk items and domains, and processes to identify and document the associated risks. | {"names": {"assessment_process": ["識別と評価のプロセスと手順"], "risk_documentation": ["リスクを識別して記録するプロセス"]}} | P | MG | 0 | なし |
| WR-74 | ECSS-M-ST-80C | B.2.1 | 本文 | S | リスク管理の計画 | mg-items | The risk management plan shall describe the risk treatment, which uses the risk assessment report as input. | {"names": {"risk_treatment": ["リスクの処置"]}} | P | MG | 0 | なし |
| WR-75 | ECSS-M-ST-80C | B.2.1 | 本文 | S | リスク管理の計画 | mg-items | The risk management plan shall describe the operational approach that is followed to track, monitor update iterate and communicate the status of the various risks identified. | {"names": {"risk_monitoring": ["リスクの監視と伝達"]}} | P | MG | 0 | なし |
| WR-35 | ECSS-M-ST-80C | C.2.1 | 本文 | S | リスク評価の報告 | mg-items | The assessment report shall introduce the following items: | {"names": {"purpose": ["目的"], "objective": ["目標"], "work_done": ["実施した作業"], "results": ["結果"], "contributors": ["作成に寄与した組織"]}} | P | MG | 0 | 3 |
| WR-76 | ECSS-M-ST-80C | C.2.1 | 本文 | S | リスク評価の報告 | mg-items | The risk assessment report shall contain the list of applicable and reference documents, used to support the generation of the document. | {"names": {"references": ["参照するドキュメント"]}} | P | MG | 0 | なし |
| WR-77 | ECSS-M-ST-80C | C.2.1 | 本文 | S | リスク評価の報告 | mg-items | The assessment report shall briefly describe what was done during the identification and assessment exercise. | {"names": {"overview": ["概要"]}} | P | MG | 0 | なし |
| WR-78 | ECSS-M-ST-80C | C.2.1 | 本文 | S | リスク評価の報告 | mg-items | The assessment report shall describe how the risks in question were identified, which inputs, method, tool(s) were used, and which people were involved. | {"names": {"assessment_inputs": ["識別と評価の入力"], "assessment_methods": ["識別と評価の方法"], "assessment_tools": ["識別と評価のツール"], "assessment_people": ["識別と評価の参加者"]}} | P | MG | 0 | なし |
| WR-79 | ECSS-M-ST-80C | C.2.1 | 本文 | S | リスク評価の報告 | mg-items | The assessment report shall describe the basics of the identification and assessment method (e.g. interviewing method), including the justification for the method(s) selected. | {"names": {"method_basics": ["方法の原理"], "method_justification": ["方法を選択した理由"]}} | P | MG | 0 | なし |
| WR-80 | ECSS-M-ST-80C | C.2.1 | 本文 | S | リスク評価の報告 | mg-items | The assessment report shall describe the consolidation approach for the overall risk assessment. | {"names": {"consolidation": ["統合の方法"]}} | P | MG | 0 | なし |
| WR-81 | ECSS-M-ST-80C | C.2.1 | 本文 | S | リスク評価の報告 | mg-items | The assessment report shall give an appraisal of identified individual risks and the overall project risk. | {"names": {"individual_risks": ["個々のリスクの評価"], "overall_risk": ["プロジェクトの全体のリスクの評価"]}} | P | MG | 0 | なし |
| WR-82 | ECSS-M-ST-80C | C.2.1 | 本文 | S | リスク評価の報告 | mg-items | The assessment report shall describe results of the follow-up actions that were taken in comparison with earlier assessment(s). | {"names": {"comparison": ["前の評価との比較"]}} | P | MG | 0 | なし |
| WR-83 | ECSS-M-ST-80C | C.2.1 | 本文 | S | リスク評価の報告 | mg-items | The assessment report shall describe the conclusions drawn from the identification and assessment, including any statements for future assessments and follow-up actions. | {"names": {"conclusion": ["結論"], "future_actions": ["次の評価と追跡の処置"]}} | P | MG | 0 | なし |
| WR-84 | ECSS-M-ST-80C | C.2.1 | 本文 | S | リスク評価の報告 | mg-items | The assessment report shall contain the following information: | {"yaml": ["risks"], "names": {"ranked_log": ["順位を付けたリスクの記録"], "rating_scheme": ["評定の方式"], "overall_rating": ["全体のリスクの評定"], "other_analysis": ["ほかの解析"]}} | P | MG | 0 | 3 |

範囲が S の規則のテストは、MG のテストのパッケージを作成するまで、[management/checks.md](../../../waiso-auth/management/checks.md) が規定する。WR-68 の原文の文は、原文のユニットで句点がない。

## 判定者、重大、件数の理由

どの規則も、範囲が S で、[WAISO-Auth の generalization.md](../../../waiso-auth/generalization.md)「判定者の分類の方法」の P の条件を満たす。節と欄の有無は、YAML の欄と見出しの木で判定できる。項目の節がなくても、ほかの項目は審査できる。そのため、どの規則も重大は 0 にした。

| ID | 判定者の理由 | 重大の理由 | 件数の理由 |
|---|---|---|---|
| WR-34 | なし | 節が欠けても、ほかの項目は審査できる。 | 節は計画ごとに 1 個なので、件数で上げる必要がない。 |
| WR-67〜WR-75 | なし | 理由は WR-34 と同じである。 | 理由は WR-34 と同じである。 |
| WR-35 | なし | 理由は WR-34 と同じである。 | 項目は 5 個ある。3 件以上の欠けは、報告を作成する手順の誤りと判断する。 |
| WR-76〜WR-83 | なし | 理由は WR-34 と同じである。 | 節は報告ごとに 1 個なので、件数で上げる必要がない。 |
| WR-84 | なし | 理由は WR-34 と同じである。 | 項目は 5 個ある。3 件以上の欠けは、報告を作成する手順の誤りと判断する。 |

## 必須の項目

テスト mg-items は、規則の ID ごとに、パラメーターの yaml の欄と names の見出しの有無を判定する。項目は、規則の列の原文の文が求める項目である。原文の文が列挙する名詞句を、1 個ずつ項目にした。同じ内容の項目には、型によらず、同じキーと見出しの名前を使用する（[documents.md](documents.md)「必須の項目」）。括弧の中は、原文の項目の番号である。

- WR-34：目的、目標（B.2.1 の 1）
- WR-67：参照するドキュメント（2）
- WR-68：リスク管理の組織（3 の a）
- WR-69：リスク管理の方針（4）
- WR-70：記録の構造、記録の規則、記録と追跡の手順（5）
- WR-71：プロジェクトの要約、プロジェクトの管理の方法（6）
- WR-72：リスク管理の実施の方法（7）
- WR-73：識別と評価のプロセスと手順、リスクを識別して記録するプロセス（8 の a）
- WR-74：リスクの処置（9 の a）
- WR-75：リスクの監視と伝達（10 の a）
- WR-35：目的、目標、実施した作業、結果、作成に寄与した組織（C.2.1 の 1 の 1〜3）
- WR-76：参照するドキュメント（2）
- WR-77：概要（3）
- WR-78：識別と評価の入力、方法、ツール、参加者（4）
- WR-79：方法の原理、方法を選択した理由（5）
- WR-80：統合の方法（6 の a）
- WR-81：個々のリスクの評価、プロジェクトの全体のリスクの評価（7）
- WR-82：前の評価との比較（8）
- WR-83：結論、次の評価と追跡の処置（9）
- WR-84：欄 risks、順位を付けたリスクの記録、評定の方式、全体のリスクの評定、ほかの解析（10 の 1〜5）

## パラメーターの値と根拠

パラメーターの yaml は、YAML の欄の名前の列である。names は、項目のキーから見出しの名前の列への対応である。見出しの名前は、原文の項目の名前の和訳である。値の根拠は、各規則の規則の列の原文の文である。WR-84 の 1 個目の項目は、リスクの登録簿（risk register）である。この項目は、テスト mg-risk-index が読み込む欄 risks である。WR-21（[documents.md](documents.md)）も、同じ欄を項目にする。人間が承認するまで、パラメーターの値はテストに使用されない。

## 本文で確認する点

このファイルの規則は、どれも水準が本文である。本文で確認する点はない。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-29 | 最初の版。documents.md の WR-34、WR-35 を移した。規則の列を、根拠の箇条の原文の文にした。WR-34 を WR-34、WR-67〜WR-75 に、WR-35 を WR-35、WR-76〜WR-84 に分割した |
| 2026-11-30 | テスト mg-items の 20 個の規則のパラメーターに、原文の文が求める項目を yaml と names で記載した。節「必須の項目」と「パラメーターの値と根拠」を、パラメーターに合わせて改めた。題名を改めた |
