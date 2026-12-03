# MG の WBS、WPD、日程、コストの見積りの報告の項目の規則の表

## 範囲

このファイルは、MG の 19 個の規則を収録する。対象は、次の型の成果物である。

- WBS、WPD
- 日程、日程の進捗の報告
- コストの見積りの報告

14 個はプログラムが判定し、5 個はエディターが判定する。表の形と記述の規則は [../README.md](../README.md) に、MG の規則の表の一覧と意図した結果は [README.md](README.md) にある。SEMP、PMP、ConOps の項目の規則は [documents.md](documents.md) にある。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [README.md](README.md) | MG の規則の表の一覧、意図した結果、判定者の決定の方法、略語 |
| [management/checks.md](../../../waiso-auth/management/checks.md) | テスト mg-items の $\psi_q$ |
| [management/formalization.md](../../../waiso-auth/management/formalization.md) | MG の型、成果物の表の記号 |
| [schedule.md](schedule.md) | 日程の論理とクリティカルパスの規則 WR-1〜WR-4、WBS の規則 WR-10、WR-43 |

## 規格と、規則を立てた範囲

| 規格 | 版 | 規則を立てた範囲 | 原文のユニット |
|---|---|---|---|
| ECSS-M-ST-10C Rev.1 | 2009-03-06（Rev.1） | 附属書 C.2.1、D.2.1 | C.2.1、D.2.1 |
| ECSS-M-ST-60C | 2008-07-31 | 5.2.3、附属書 B.2.1、C.2.1、G.2.1 | 5.2、B.2.1、C.2.1、annex-g |

版は src/WAISO-harness/data/standards.tsv の版である。どちらの規格も、発行元が全文を無料で公開している。原文のユニットは .work/units/waiso/ にある。水準は、WR-28 と WR-29 が知識で、ほかの規則が本文である。WR-28 と WR-29 の文は、規定の表現（shall など）を含まないので、水準を知識にした。規則の列は、根拠の箇条の原文の文である。

## 規則を立てていない範囲

- ECSS-M-ST-60C の G.2.1 の 6（Cost breakdown tables）。この項目の文は、顧客と供給者が様式と詳細さの水準を事前に合意することを求める。合意は組織の作業で、コストの見積りの報告では確認できない。
- G.2.1 の 8 の a、c〜e と、9 の a（要求の文）。テスト mg-items は、節ごとに 1 個の項目の有無を判定する。8 と 9 の節の有無は、WR-65 と WR-66 が判定する。
- C.2.1 の d と f（ECSS-M-ST-10C の WBS の、許容の文と表し方の文）。WBS の作業の範囲は、WR-10 が判定する。
- G.2.2 の特記事項（4〜8 の節を選択肢ごとに繰り返すこと）。management/checks.md のテストに判定がない。

## 規則の表

| ID | 規格 | 箇条 | 水準 | 範囲 | 対象 | テスト | 規則 | パラメーター | 判定者 | 分野 | 重大 | 件数 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WR-24 | ECSS-M-ST-10C Rev.1 | C.2.1 | 本文 | S | WBS | mg-items | The WBS shall contain a description of the purpose, objective and the reason prompting its preparation (e.g. program or project reference and phase). | {"names": {"purpose": ["目的"], "objective": ["目標"], "reason": ["作成の理由"]}} | P | MG | 0 | なし |
| WR-55 | ECSS-M-ST-10C Rev.1 | C.2.1 | 本文 | S | WBS | mg-items | The WBS shall list the applicable and reference documents used in support of the generation of the document. | {"names": {"references": ["参照するドキュメント"]}} | P | MG | 0 | なし |
| WR-56 | ECSS-M-ST-10C Rev.1 | C.2.1 | 本文 | S | WBS | mg-items | The WBS shall provide a logical and exhaustive breakdown of the product tree elements, that includes the customer's defined support functions (e.g. project management, engineering, product assurance support) necessary to produce the end item deliverables (development and flight models) and the necessary services as appropriate for the project. | {"yaml": ["elements"]} | P | MG | 0 | なし |
| WR-57 | ECSS-M-ST-10C Rev.1 | C.2.1 | 本文 | F | WBS | なし | A coding scheme for WBS elements that represents the hierarchical structure when viewed in text format shall be used. | なし | L | MG | 0 | 3 |
| WR-58 | ECSS-M-ST-10C Rev.1 | C.2.1 | 本文 | S | WBS | mg-items | The WBS shall identify all control work-packages. | {"names": {"control_work_packages": ["管理の作業パッケージ"]}} | P | MG | 0 | なし |
| WR-25 | ECSS-M-ST-10C Rev.1 | D.2.1 | 本文 | S | WPD | mg-items | The WP description shall contain the following elements: | {"yaml": ["project", "work_package_title", "identification_number", "revision_index", "supplier", "manager", "supplier_country", "product", "start_event", "end_event"], "names": {"objective": ["目標"], "tasks": ["作業"], "inputs": ["入力"], "interfaces": ["ほかの作業との関係"], "constraints": ["制約、要求、規格、法規"], "outputs": ["期待する出力"], "deliverables": ["納品物"], "delivery_location": ["納品の場所"], "excluded_tasks": ["除く作業"]}} | P | MG | 0 | 3 |
| WR-28 | ECSS-M-ST-10C Rev.1 | D.2.1 | 知識 | F | WPD | なし | list of the inputs necessary to achieve the tasks | なし | L | MG | 0 | なし |
| WR-26 | ECSS-M-ST-60C | B.2.1 | 本文 | F | 日程 | なし | The schedule shall provide the following information, for both the baseline and current working schedules: | なし | L | MG | 0 | 3 |
| WR-59 | ECSS-M-ST-60C | B.2.1 | 本文 | F | 日程 | なし | When defining the schedule, the total float for each activity with respect to the agreed milestones shall be available. | なし | L | MG | 0 | 3 |
| WR-27 | ECSS-M-ST-60C | C.2.1 | 本文 | S | 日程の進捗の報告 | mg-items | The schedule progress report shall provide following information: | {"names": {"baseline_schedule": ["基準の日程と主要なマイルストーン"], "current_schedule": ["現行の日程"], "trend_analysis": ["マイルストーンの傾向の解析"], "deviations": ["基準の日程からの差の説明と理由"], "remedies": ["対策の案"], "validity": ["作業の順序、関係、制約の妥当性の評価"], "deliverable_status": ["納品物の状態"]}} | P | MG | 0 | 3 |
| WR-29 | ECSS-M-ST-60C | 5.2.3 | 知識 | S | 日程の進捗の報告 | mg-items | The slope of the graph indicates whether the considered milestone progresses consistently (zero slope), is delayed (positive slope) or accelerated (negative slope). | {"yaml": ["milestones"]} | P | MG | 0 | 3 |
| WR-33 | ECSS-M-ST-60C | G.2.1 | 本文 | S | コストの見積りの報告 | mg-items | The cost estimate report shall introduce the following items: | {"names": {"purpose": ["目的"], "objective": ["目標"], "work_done": ["実施した作業"], "results": ["結果"], "contributors": ["作成に寄与した組織"]}} | P | MG | 0 | 3 |
| WR-60 | ECSS-M-ST-60C | G.2.1 | 本文 | S | コストの見積りの報告 | mg-items | The cost estimate report shall contain the list of applicable and reference documents, used in support to the generation of the document. | {"names": {"references": ["参照するドキュメント"]}} | P | MG | 0 | なし |
| WR-61 | ECSS-M-ST-60C | G.2.1 | 本文 | S | コストの見積りの報告 | mg-items | The cost estimate report shall characterize the expected quality level and features of the estimate. | {"names": {"estimate_quality": ["見積りの質の水準"], "estimate_features": ["見積りの特徴"]}} | P | MG | 0 | なし |
| WR-62 | ECSS-M-ST-60C | G.2.1 | 本文 | S | コストの見積りの報告 | mg-items | The cost estimate report shall describe what the hypothesis were made to perform the cost estimating analysis, including: | {"names": {"economic_conditions": ["経済の条件"], "currency": ["通貨"], "inclusions": ["含むものと除くもの"], "heritage": ["継承と技術成熟度"], "design_status": ["設計の状態"], "engineering_difficulty": ["エンジニアリングの難しさ"], "hardware_matrix": ["ハードウェアの行列"], "spares": ["予備品の方針"], "cost_drivers": ["主なコストの要因"], "market": ["市場の状況"], "cost_sharing": ["コストの分担"]}} | P | MG | 0 | 3 |
| WR-63 | ECSS-M-ST-60C | G.2.1 | 本文 | F | コストの見積りの報告 | なし | The supplier shall indicate for each of the cost items which method has been used. | なし | L | MG | 0 | 3 |
| WR-64 | ECSS-M-ST-60C | G.2.1 | 本文 | S | コストの見積りの報告 | mg-items | The cost estimate report shall identify, rank and describe how the main cost drivers influence the global cost. | {"names": {"cost_sensitivity": ["コストの感度の解析"]}} | P | MG | 0 | なし |
| WR-65 | ECSS-M-ST-60C | G.2.1 | 本文 | S | コストの見積りの報告 | mg-items | The cost estimate report shall identify the main cost risk items and the associated mitigations proposed. | {"names": {"cost_risk_items": ["主なコストのリスクの項目"], "mitigations": ["低減の処置"]}} | P | MG | 0 | なし |
| WR-66 | ECSS-M-ST-60C | G.2.1 | 本文 | S | コストの見積りの報告 | mg-items | Based on the cost sensitivity analysis and the identified risk drivers, the cost estimating report shall identify any recommendation that need to be taken into consideration at project or programme management level. | {"names": {"recommendations": ["推奨"]}} | P | MG | 0 | なし |

範囲が S の規則のテストは、MG のテストのパッケージを作成するまで、[management/checks.md](../../../waiso-auth/management/checks.md) が規定する。WR-28 は、D.2.1 の 18 個の要素のうち、10 個目の要素の文を根拠にする。

## 判定者、重大、件数の理由

範囲が S の 14 個の規則は、[WAISO-Auth の generalization.md](../../../waiso-auth/generalization.md)「判定者の分類の方法」の P の条件を満たす。節と欄の有無は、YAML の欄と見出しの木で判定できる。項目の節がなくても、ほかの項目は審査できる。そのため、項目の規則の重大は 0 にした。件数を「なし」にした規則の理由は、次の表の件数の理由の列にある。

| ID | 判定者の理由 | 重大の理由 | 件数の理由 |
|---|---|---|---|
| WR-24 | なし | 節が欠けても、ほかの項目は審査できる。作業の範囲の全体を覆うかは、WR-10 が判定する。 | 節は WBS ごとに 1 個なので、件数で上げる必要がない。 |
| WR-55、WR-56、WR-58 | なし | 理由は WR-24 と同じである。 | 理由は WR-24 と同じである。 |
| WR-57 | 原文の文は、節の項目でなく、全ての要素のコードの性質を求める。要素の数は WBS ごとに違うので、主題から項目が一つに決定されない。エディターは、欄 elements の id と parent を照合して判定する。 | 理由は WR-24 と同じである。 | コードの欠けは要素ごとに出る。3 件以上の欠けは、WBS を作成する手順の誤りと判断する。 |
| WR-25 | なし | 要素が欠けても、ほかの要素は審査できる。 | 要素は 18 個ある。WPD の数は、作業パッケージの数と同じである。3 件以上の欠けは、手順の誤りと判断する。 |
| WR-28 | 入力が作業の達成に必要なものかは、WPD の作業と入力の文を照合して判定する。エディターは、WPD の文字を参照できる。人間を判定者にする理由はない。 | 違反しても、作業パッケージの日程は WR-9 と WR-10 で、予算は WR-44 で審査できる。 | 判定は WPD ごとに 1 個なので、件数で上げる必要がない。 |
| WR-26 | 日程のファイルの形式は、MSPDI（Microsoft Project Data Interchange。Microsoft Project の XML の形式）、XER（Primavera P6 のテキストの交換の形式）、PMXML（Primavera P6 の XML の形式）のどれかである。どの形式にも、YAML の欄と見出しがない。そのため、テスト mg-items の yaml と names は、項目を表せない。エディターは、日程のファイルの文字を参照して判定する。 | 論理の辺とクリティカルパスの判定は、WR-1〜WR-4 が担当する。この規則は、項目の有無を判定する。 | 項目は 2 個の日程に 8 個ずつある。3 件以上の欠けは、日程を出力する手順の誤りと判断する。 |
| WR-59 | 理由は WR-26 と同じである。また、原文の文は、全ての作業の総余裕を求める。作業の数は日程ごとに違う。 | 理由は WR-26 と同じである。 | 総余裕の欠けは作業ごとに出る。3 件以上の欠けは、日程を出力する手順の誤りと判断する。 |
| WR-27 | なし | 理由は WR-25 と同じである。 | 項目は 7 個ある。3 件以上の欠けは、報告を作成する手順の誤りと判断する。 |
| WR-29 | なし | 5.2 は傾向の解析の方法を説明し、要求（shall）を有しない。1 個のマイルストーンの不一致は、解釈の誤りのことがある。 | マイルストーンは複数ある。3 件以上の不一致は、傾向の解析の手順の誤りと判断する。 |
| WR-33 | なし | 理由は WR-24 と同じである。 | 項目は 5 個ある。3 件以上の欠けは、報告を作成する手順の誤りと判断する。 |
| WR-60、WR-61、WR-64〜WR-66 | なし | 理由は WR-24 と同じである。 | 節は報告ごとに 1 個なので、件数で上げる必要がない。 |
| WR-62 | なし | 理由は WR-24 と同じである。 | 前提の項目は 11 個ある。3 件以上の欠けは、報告を作成する手順の誤りと判断する。 |
| WR-63 | 原文の文は、全てのコストの項目の方法を求める。コストの項目の数は報告ごとに違うので、主題から項目が一つに決定されない。エディターは、コストの項目と方法の記述を照合して判定する。 | 理由は WR-24 と同じである。 | 方法の欠けはコストの項目ごとに出る。3 件以上の欠けは、報告を作成する手順の誤りと判断する。 |

## 必須の項目

テスト mg-items は、規則の ID ごとに、パラメーターの yaml の欄と names の見出しの有無を判定する。項目は、規則の列の原文の文が求める項目である。原文の文が列挙する名詞句を、1 個ずつ項目にした。同じ内容の項目には、型によらず、同じキーと見出しの名前を使用する（[documents.md](documents.md)「必須の項目」）。括弧の中は、原文の項目の番号である。

- WR-24：目的、目標、作成の理由（C.2.1 の 1）
- WR-55：参照するドキュメント（2）
- WR-56：欄 elements（3 の a）
- WR-58：管理の作業パッケージ（3 の c）
- WR-25：D.2.1 の 1〜18 の要素。名前、識別番号、日付の要素（1〜7、16、17）は YAML の欄にし、記述と一覧の要素（8〜15、18）は見出しにした。3 の識別番号と版は、Docs の欄 identification_number と revision_index である。
- WR-27：C.2.1 の 1〜7 の項目
- WR-29：欄 milestones（5.2.3）
- WR-33：目的、目標、実施した作業、結果、作成に寄与した組織（G.2.1 の 1 の 1〜3）
- WR-60：参照するドキュメント（2）
- WR-61：見積りの質の水準、見積りの特徴（3）
- WR-62：前提の 11 個の項目（4 の 1〜11）
- WR-64：コストの感度の解析（7）
- WR-65：主なコストのリスクの項目、低減の処置（8 の b）
- WR-66：推奨（9 の b）

## パラメーターの値と根拠

パラメーターの yaml は、YAML の欄の名前の列である。names は、項目のキーから見出しの名前の列への対応である。見出しの名前は、原文の項目の名前の和訳である。値の根拠は、各規則の規則の列の原文の文である。WR-56 の欄 elements は、テスト mg-wbs-cover と mg-split が読み込む WBS の要素の欄である。人間が承認するまで、パラメーターの値はテストに使用されない。

WR-29 の欄 milestones は、主要なマイルストーンごとに、報告日と計画日の組の列 reports と、状態 trend を有する。主要なマイルストーンは、日程のファイルが key milestone とするマイルストーンである。状態は、遅延、前倒し、予定どおりの 3 個の値である。テスト mg-items は、欄 milestones がないときに指摘 missing-field を出力する。記載した状態が、記録から計算した傾き $\beta$ の符号に一致しないときは、指摘 trend を出力する。$\beta$ は、マイルストーンの計画日を報告日に対して回帰した傾きで、正は遅延、負は前倒し、0 は予定どおりを表す（ECSS-M-ST-60C の 5.2.3）。

## 本文で確認する点

水準が知識の WR-28 と WR-29 も、原文のユニットに本文がある。本文で確認する点はない。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-29 | 最初の版。documents.md の WR-24〜WR-29、WR-33 を移した。規則の列を、根拠の箇条の原文の文にした。WR-24 を WR-24、WR-55〜WR-58 に、WR-26 を WR-26、WR-59 に、WR-33 を WR-33、WR-60〜WR-66 に分割した。WR-28 の判定者を、H から L にした |
| 2026-11-30 | テスト mg-items の 14 個の規則のパラメーターに、原文の文が求める項目を yaml と names で記載した。WR-29 のパラメーターを、kinds から欄 milestones にした。WR-26、WR-57、WR-59、WR-63 の判定者を L に、範囲を F にした。節「必須の項目」と「パラメーターの値と根拠」を、パラメーターに合わせて改めた。規則の水準の文を表に合わせた |
