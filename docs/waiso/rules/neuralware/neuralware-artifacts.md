# neuralware-artifacts の規則の表（モデルのファイルと成果物の項目）

## 範囲

このファイルは、Neuralware の分野で使用する規則の表を有する。規則が確認するものは、モデルのファイルの形式と、ドキュメントの成果物が有する項目と内容である。

Neuralware の規則は、主題ごとに 4 個のファイルに分割した。

- モデルのファイルと成果物の項目：このファイル
- 大規模言語モデル（LLM）を判定者にした評価の記録：[neuralware-judges.md](neuralware-judges.md)
- モデルの性能を表す量：[neuralware-metrics.md](neuralware-metrics.md)
- 計算の精度と費用を表す量：[neuralware-compute.md](neuralware-compute.md)

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [README.md](../README.md) | 規則の表の形と、記述の規則 |
| [Neuralware の定式化](../../../waiso-auth/neuralware/formalization.md) | 成果物の型とテストの一覧 |
| [artifact-checks.md](../../../waiso-auth/neuralware/artifact-checks.md) | テスト nw-format と nw-items の式と、項目の集合 |
| [column-values.md](../column-values.md) | 判定者、分野、重大、件数の決定の方法 |
| [standards.tsv](../../../../src/WAISO-harness/data/standards.tsv) | 規格の版 |
| [EU の AI 法（Regulation (EU) 2024/1689）の和訳](../../../md-ref/WAISO-JP/ai-frameworks/regulation-eu-2024-1689/README.md) | 第 9 条、附属書 IV、附属書 XI の訳文 |
| [neuralware-standards](../../../waiso-auth/survey/neuralware-standards.md) | 規格と資料を入手した範囲の調査 |
| [waiso_auth/checks/README.md](../../../../src/WAISO-harness/waiso_auth/checks/README.md) | パラメーター kinds の意味 |

## このファイルの規則に関わる意図した結果

重大の列は、[column-values.md](../column-values.md) の「決定の方法」で決定する。違反が意図した結果を損なう規則に、1 を付ける。このファイルにある規則では、Neuralware の意図した結果のうち、次の二つで重大を決定した。

- 受け手のツールが、モデルのファイルを読み込めること
- 認証官が審査できること

## 規格と、規則を立てた範囲

このファイルでは、EU の AI 法（Regulation (EU) 2024/1689）を「AI 法」と記載する。AISI は、AI セーフティ・インスティテュートである。

| 規格 | 版 | 規則を立てた範囲 | 水準 |
|---|---|---|---|
| Regulation (EU) 2024/1689 | 2024-07-12 | 第 9 条第 2 項と第 5 項、附属書 IV（2(d)、2(g)、4）、附属書 XI | 本文 |
| ISO/IEC 42005 | 2025（第 1 版） | 6（6.2〜6.9）、6.8.3 | 知識 |
| AISI レッドチーミング手法ガイド | 第 1.10 版（2025-03-31） | 8.2、8.4、別添 2 | 知識 |
| ISO/IEC 12792 | 2025（第 1 版） | 8.5.7、9 | 知識 |
| ISO/IEC 23053 | 2022（第 1 版） | 8.6 | 知識 |
| ISO/IEC 5338 | 2023（第 1 版） | 6.4.7、6.4.14 | 知識 |

版は [standards.tsv](../../../../src/WAISO-harness/data/standards.tsv) の版である。

## 根拠にした資料と水準

- AI 法：全文が無料である。規則の列には、第 9 条と附属書 IV の原文の要求の文を写した。どの文も、規定の表現 shall を含む。水準は本文である。附属書 IV の要求の文は、「the following information」の後に番号付きの項目を列挙する。規則が判定する項目は、節「規則が判定する項目」にある。
- ISO/IEC 42005 と AISI のガイド：入手した写しは、目次と、規則の根拠でない箇条だけである。入手した範囲は、調査 neuralware-standards にある。AISI のガイドの全文は無料で公開されているが、規則の根拠にした箇条の本文は、入手した写しにない。ISO/IEC 42005 の原文のユニットは、規定の表現（shall、should、may など。[forms.md](../../../md-ref/WAISO-JP/forms.md)）を含む要求の文を有しない。AISI のガイドには、原文のユニットがない。そのため、ユーザーの決定（2026-11-30、README.md「記述の規則」）に従い、水準を知識にした。規則の列には、目次の見出しを、原文のまま写した。どちらも和訳はない。
- ISO/IEC 12792、23053、5338：目次で箇条の番号と見出しを確認した。規則の列には、目次の見出しを、原文のまま写した。水準は知識である。

水準が知識の規則の要求の内容は、節「要求の内容と本文で確認する点」にある。水準が知識の規則の所見は、重大の値によらず、懸念事項になる（[column-values.md](../column-values.md)）。

## 規則の表

WN-1 の 3 個の形式は、どれも、ニューラルネットワークのモデルを交換するファイルの形式である。略語の元の用語は、次のとおりである。

- ONNX：Open Neural Network Exchange
- NNEF：Neural Network Exchange Format（Khronos Group の形式）
- NIR：Neuromorphic Intermediate Representation

WN-5 のデータシートの 7 項目は、次のとおりである（Gebru ら）。

- 動機
- 構成
- 収集の過程
- 前処理とクリーニングとラベル付け
- 用途
- 配布
- 保守

WN-49 の欄 model-index は、Hugging Face のモデルカードで評価の結果を記載する欄である。WN-49 は、ほかのファイルの規則より後に追加した規則なので、ID の番号は、ほかのファイルの規則の後の番号である。

WN-8 の欄 hai は、成果物の YAML のヘッダーにある。指針 G1〜G18 は、人と AI が関わり合うとき（Human-AI Interaction）の設計の指針である（Amershi ら 2019）。

| ID | 規格 | 箇条 | 水準 | 範囲 | 対象 | テスト | 規則 | パラメーター | 判定者 | 分野 | 重大 | 件数 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WN-1 | ISO/IEC 23053 | 8.6 | 知識 | S | モデル | nw-format | Model deployment | {} | P | NW | 1 | なし |
| WN-2 | Regulation (EU) 2024/1689 | 附属書 IV | 本文 | S | 技術ドキュメント | nw-items | The technical documentation referred to in Article 11(1) shall contain at least the following information, as applicable to the relevant AI system: | {"type": "技術ドキュメント", "kinds": ["missing-item", "missing-heading", "empty-section"]} | P | NW | 1 | なし |
| WN-3 | ISO/IEC 42005 | 6 | 知識 | S | 影響評価 | nw-items | Documenting the AI system impact assessment | {"type": "影響評価", "kinds": ["missing-item", "missing-heading", "empty-section"]} | P | NW | 1 | なし |
| WN-4 | ISO/IEC 12792 | 9 | 知識 | S | モデルカード | nw-items | Model-level taxonomy | {"type": "モデルカード", "kinds": ["missing-item", "missing-heading", "empty-section"]} | P | NW | 1 | なし |
| WN-5 | Regulation (EU) 2024/1689 | 附属書 IV | 本文 | S | データの記録 | nw-items | The technical documentation referred to in Article 11(1) shall contain at least the following information, as applicable to the relevant AI system: | {"type": "データの記録", "kinds": ["missing-item", "missing-heading", "empty-section"]} | P | NW | 1 | なし |
| WN-6 | AISI レッドチーミング手法ガイド | 8.2 | 知識 | S | レッドチーミングの報告書 | nw-items | （STEP 12）レッドチーミング実施結果報告書の作成と関係者レビュー | {"type": "レッドチーミングの報告書", "kinds": ["missing-item", "missing-heading", "empty-section"]} | P | NW | 1 | なし |
| WN-7 | Regulation (EU) 2024/1689 | 附属書 IV | 本文 | S | モデルの評価の報告書 | nw-items | The technical documentation referred to in Article 11(1) shall contain at least the following information, as applicable to the relevant AI system: | {"type": "モデルの評価の報告書", "kinds": ["missing-item", "missing-heading", "empty-section"]} | P | NW | 1 | なし |
| WN-8 | ISO/IEC 12792 | 8.5.7 | 知識 | S | モデルの評価の報告書 | nw-items | Human factors | {"kinds": ["guideline-value"]} | P | NW | 0 | 3 |
| WN-9 | Regulation (EU) 2024/1689 | 附属書 IV | 本文 | W' | モデルの評価の報告書 | なし | The technical documentation referred to in Article 11(1) shall contain at least the following information, as applicable to the relevant AI system: | なし | L | NW | 1 | なし |
| WN-10 | Regulation (EU) 2024/1689 | 附属書 IV | 本文 | N | 技術ドキュメント | なし | The technical documentation referred to in Article 11(1) shall contain at least the following information, as applicable to the relevant AI system: | なし | L | NW | 0 | なし |
| WN-11 | Regulation (EU) 2024/1689 | 第 9 条第 2 項 | 本文 | F | リスク管理の記述 | なし | The risk management system shall be understood as a continuous iterative process planned and run throughout the entire lifecycle of a high-risk AI system, requiring regular systematic review and updating. It shall comprise the following steps: | なし | L | NW | 1 | なし |
| WN-12 | Regulation (EU) 2024/1689 | 第 9 条第 5 項 | 本文 | N | リスク管理の記述 | なし | The risk management measures referred to in paragraph 2, point (d), shall be such that the relevant residual risk associated with each hazard, as well as the overall residual risk of the high-risk AI systems is judged to be acceptable. | なし | L | NW | 0 | 3 |
| WN-13 | ISO/IEC 42005 | 6.8.3 | 知識 | N | 影響評価 | なし | AI system failures and reasonably foreseeable misuse | なし | L | NW | 0 | なし |
| WN-14 | ISO/IEC 5338 | 6.4.7 | 知識 | N | 獲得した知識の記述 | なし | Knowledge acquisition process | なし | L | NW | 0 | 3 |
| WN-15 | ISO/IEC 5338 | 6.4.14 | 知識 | N | 継続的妥当性確認の記録 | なし | Continuous validation process | なし | L | NW | 0 | 3 |
| WN-16 | AISI レッドチーミング手法ガイド | 8.4 | 知識 | N | レッドチーミングの報告書 | なし | （STEP 14）改善計画の策定と実施 | なし | L | NW | 0 | 3 |
| WN-49 | ISO/IEC 12792 | 9 | 知識 | S | モデルカード | nw-items | Model-level taxonomy | {"kinds": ["missing-field"]} | P | NW | 0 | なし |

範囲の列の値は、README.md の「表の形」が規定する。このファイルの値は、次の 4 個である。

- S（強い）：プログラムで判定する規則
- W'（弱い）：語と、隣り合う語のつながりを参照して判定する規則。WN-9 は、責任者の名前と署名した日付の語を参照して判定する
- N（近い）：文と段落を参照して判定する規則
- F（遠い）：ドキュメント、ファイル、ディレクトリーを参照して判定する規則

項目の名前は、[artifact-checks.md](../../../waiso-auth/neuralware/artifact-checks.md)「項目の集合」の表にある。範囲が S でない規則では、エディターが成果物のファイルを参照して判定する。最終の確認は人間が行える。

## 判定者、重大、件数の理由

範囲が S でない規則は、どれも、成果物に記載した文字を参照すれば判定できる。そのため、WAISO-Auth の決定 75 に従い、判定者は L である。

| ID | 判定者の理由 | 重大の理由 | 件数の理由 |
|---|---|---|---|
| WN-1 | なし | 誤りのあるファイルは、受け手のツールが読み込めない。 | なし |
| WN-2 | なし | 項目がないと、認証官は、AI 法が求める情報を審査できない。 | なし |
| WN-3 | なし | 項目がないと、認証官は、その項目の影響を審査できない。 | なし |
| WN-4 | なし | 項目がないと、認証官は、モデルの用途と限界を審査できない。 | なし |
| WN-5 | なし | 項目がないと、認証官は、データの由来と処理を審査できない。 | なし |
| WN-6 | なし | 項目がないと、認証官は、攻撃の範囲と結果を審査できない。 | なし |
| WN-7 | なし | 項目がないと、認証官は、試験の手順と結果を審査できない。 | なし |
| WN-8 | なし | 欄 hai の値が誤っていても、ほかの項目の審査はできる。 | 18 個の指針のそれぞれで誤りが出る。同じ誤りが 3 件あれば、書き手の手順の誤りと判断する。 |
| WN-9 | 責任者の名前と署名した日付は、報告書の文字として参照できる。 | 責任者の名前と署名した日付がないと、認証官は、試験の結果の責任者と時期を確認できない。 | なし |
| WN-10 | 理由の文は、技術ドキュメントの節として参照できる。 | メトリクスの値は、[neuralware-metrics.md](neuralware-metrics.md) の規則で審査できる。理由の不足は、値の審査を妨げない。 | なし |
| WN-11 | 4 個のステップは、リスク管理の記述の全体を参照すれば判定できる。 | ステップが欠けると、認証官は、リスクを特定してから措置を講じるまでの流れを審査できない。 | なし |
| WN-12 | 理由の文は、ハザードごとの節として参照できる。 | 理由の不足は、残留リスクの値と措置の審査を妨げない。 | ハザードの数だけ不足が出る。 |
| WN-13 | 影響の記述は、影響評価の節として参照できる。 | 故障と誤用の影響の不足は、ほかの影響の審査を妨げない。 | なし |
| WN-14 | 知識を得た文献か専門家と、確認の方法は、知識ごとの文として参照できる。 | 不足は、知識の内容の審査を妨げない。 | 知識の数だけ不足が出る。 |
| WN-15 | 日付、結果、処置は、記録の文として参照できる。 | 再測定した値は、[neuralware-metrics.md](neuralware-metrics.md) と [neuralware-compute.md](neuralware-compute.md) の規則で審査できる。 | 再測定した回の数だけ不足が出る。 |
| WN-16 | 改善策と実施結果の対応は、報告書の文として参照できる。 | 対応の不足は、実施結果の審査を妨げない。 | 改善策の数だけ不足が出る。 |
| WN-49 | なし | 欄がなくても、モデルカードの本文の 9 項目は審査できる。 | 欄は 2 個だけなので、不足は 2 件までしか出ない。 |

## パラメーターの値と根拠

### nw-items の kinds

テスト nw-items は、成果物が型ごとに有すべき項目があるかを確認する。例えば、type が「モデルカード」の成果物では、モデルの詳細から注意と推奨までの 9 項目の節があるかを確認する。欄 type は、成果物の YAML のヘッダーにある。type に型を 2 個以上記載した成果物では、nw-items は、全ての型の項目をテストする。欄 interactive が true の成果物では、nw-items は、欄 hai の値もテストする。

パラメーターの kinds は、規則が担当する指摘の種類を選択する（[waiso_auth/checks/README.md](../../../../src/WAISO-harness/waiso_auth/checks/README.md)）。WN-2〜WN-7 は、項目についての、次の 3 種類の指摘を担当する。

- missing-item：項目がない
- missing-heading：項目の見出しが本文にない
- empty-section：項目の節に本文がない

WN-49 は、YAML の欄がないという指摘（missing-field）を担当する。WN-8 は、欄 hai の値の指摘（guideline-value）を担当する。kinds でこのように指摘の種類を分割したので、欄の指摘は WN-49 と WN-8 だけに出て、WN-2〜WN-7 には出ない。

WN-2〜WN-7 のパラメーターの type は、規則の対象の型である。nw-items は、type を受け取ると、その型の項目だけをテストする。例えば、type が「モデルカード、データの記録」の成果物には、WN-4 と WN-5 が適用される。データの記録の項目がないという指摘は、WN-5 だけに出る。

### nw-format

nw-format は、パラメーターを使用しない。形式は、ファイルの拡張子で決定される。

## 規則が判定する項目

AI 法の要求の文と、規則が判定する内容の対応は、次のとおりである。

| ID | 規則が判定する内容 |
|---|---|
| WN-2 | 附属書 IV の項目 1〜9。欄 ai_act で附属書 XI を選択した成果物では、附属書 XI の第 1 節の要求の文（The technical documentation referred to in Article 53(1), point (a) shall contain at least the following information）の項目。技術ドキュメントは、欄 ai_act の値で選択した附属書 IV か附属書 XI の項目ごとに、本文のある節を有する。 |
| WN-5 | 附属書 IV の項目 2(d) の datasheets。データの記録は、表の前に挙げたデータシートの 7 項目ごとに、本文のある節を有する。 |
| WN-7 | 附属書 IV の項目 2(g)。モデルの評価の報告書は、2(g) の 5 項目ごとに、本文のある節を有する。 |
| WN-9 | 附属書 IV の項目 2(g) の test reports dated and signed by the responsible persons。モデルの評価の報告書に含む各試験の報告書は、試験の責任者の名前と、その責任者が署名した日付を有する。 |
| WN-10 | 附属書 IV の項目 4（appropriateness of the performance metrics）。高リスクの AI システムを記述するとき、技術ドキュメントは、性能のメトリクスごとに、AI システムの意図した目的に適する理由を記載する。 |
| WN-11 | 第 9 条第 2 項の (a)〜(d)。リスク管理の記述は、第 2 項が (a)〜(d) で規定する 4 個のステップを全て記載する。 |
| WN-12 | リスク管理の記述は、ハザードごとに、残留リスクを許容できると判断した理由を記載する。 |

## 要求の内容と本文で確認する点

水準が知識の規則の要求の内容と、本文で確認する点は、次のとおりである。

| ID | 要求の内容 | 確認する点 |
|---|---|---|
| WN-1 | モデルのファイルは、形式（ONNX、NNEF、NIR）ごとのテストのツールで、誤りなく読み込める。 | ISO/IEC 23053 の 8.6 が、配備するモデルの形式を規定するか |
| WN-3 | 影響評価は、箇条 6.2〜6.9 の 8 項目ごとに、本文のある節を有する。 | ISO/IEC 42005 の 6.2〜6.9 が、影響評価に記載することを求める事項 |
| WN-4 | モデルカードは、9 項目ごとに、本文のある節を有する。 | ISO/IEC 12792 が 9.2〜9.6 で開示を求める事項と、モデルカードが有する 9 項目（Mitchell ら 2019）との対応 |
| WN-6 | レッドチーミングの報告書は、別添 2 の目次の 8 項目ごとに、本文のある節を有する。 | AISI のガイドの 8.2 と別添 2 の本文が、報告書の各項目に求める事項 |
| WN-8 | 人と対話するシステムを評価した報告書は、指針 G1〜G18 ごとに、欄 hai に「適用」「違反」「対象外」のどれかを記載する。 | ISO/IEC 12792 の 8.5.7 が、人と AI が関わり合うときの設計の指針（Amershi ら 2019）を扱うか |
| WN-13 | 影響評価は、AI システムの故障と、合理的に予見できる誤用の、それぞれの影響を記載する。 | ISO/IEC 42005 の 6.8.3 が、影響評価に記載することを求める事項 |
| WN-14 | 獲得した知識の記述は、知識ごとに、その知識を得た文献か専門家と、知識を確認した方法を記載する。 | ISO/IEC 5338 の 6.4.7 の成果（Outcomes）と活動 |
| WN-15 | 継続的妥当性確認の記録は、運用のデータで性能を再測定するごとに、日付、結果、結果から決定した処置を記載する。 | ISO/IEC 5338 の 6.4.14 の成果（Outcomes）と活動 |
| WN-16 | レッドチーミングの報告書は、改善策の候補ごとに、どの実施結果に対する策かを記載する。 | AISI のガイドの 8.4 と別添 2 の 7 の本文が、改善策の候補に求める事項 |
| WN-49 | モデルカードは、YAML のヘッダーに欄 license と欄 model-index を有する。 | ISO/IEC 12792 の 9 が、モデルカードのライセンスと評価の結果の開示を求めるか |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-25 | 最初の版 |
| 2026-11-30 | 規則の列を、根拠の箇条の原文の文（AI 法は要求の文、ほかの規格と資料は目次の見出し）にした。箇条の列を、写した文の箇条にした。ISO/IEC 42005 と AISI のガイドの原文のユニットは要求の文を有しないので、WN-3、WN-6、WN-13、WN-16 の水準を無料から知識にした。WN-9〜WN-16 の判定者を H から L にした（決定 75）。節「規則が判定する項目」を追加し、節「要求の内容と本文で確認する点」を表にして要求の内容の列を追加した。禁止の語を規定の語にした。 |
