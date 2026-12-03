# software-testing の規則の表（試験と網羅率）

## 範囲

このファイルは、ソフトウェアの次の成果物について立てた規則の表を有する。

- 試験の結果
- 網羅率の記録
- 試験と検証のドキュメント

表の形と記述の規則は [README.md](../README.md) にある。参照するドキュメントは、節「参照するドキュメント」にある。

Software の規則は、3 個のファイルに分割した。

- 試験の結果、網羅率、試験のドキュメント：このファイル
- 静的解析、型チェック、循環的複雑度、ISO/IEC 5055 の弱点、証明：[software-static-analysis.md](software-static-analysis.md)
- 重要度の分類の記録とトレース行列：[software-criticality-trace.md](software-criticality-trace.md)

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [README.md](../README.md) | 規則の表の形と記述の規則 |
| [column-values.md](../column-values.md) | 判定者、分野、重大、件数の決定の方法 |
| [WAISO-Auth の software/formalization.md](../../../waiso-auth/software/formalization.md) | Software のテストの式。節「検査」 |
| [checks/README.md](../../../../src/WAISO-harness/waiso_for_software/checks/README.md) | 範囲が S の規則のテストと、そのパラメーター |
| [standards.tsv](../../../../src/WAISO-harness/data/standards.tsv) | 規格の版 |

## このファイルの規則に関わる意図した結果

重大の列は、[column-values.md](../column-values.md) の「決定の方法」で決定する。このファイルでは、Software の成果物が目指す次の三つの結果から、規則の重大を決定した。

- ソフトウェアが、要求のとおりに動くこと（ECSS-E-ST-40C Rev.1 の 5.8.3.5a）
- 各コンポーネントが、重要度の分類が求める検証を受けたこと（ECSS-E-ST-40C Rev.1 の 5.8.3.5b、附属書 R）
- 認証官が審査できること

## 規格と、規則を立てた範囲

| 規格 | 版 | 規則を立てた範囲 |
|---|---|---|
| ECSS-E-ST-40C Rev.1 | 2025-04-30（Rev.1） | コードの検証の網羅率（5.8.3.5b〜5.8.3.5e）、単体試験の検証（5.8.3.6a） |
| ISO/IEC/IEEE 29119-1 | 2022（第 2 版） | 試験ケースの定義（3.85） |

版は [standards.tsv](../../../../src/WAISO-harness/data/standards.tsv) の版である。

## 規則を立てていない範囲

次の範囲には、規則を立てていない。

- 結合試験と妥当性確認の試験の検証（ECSS-E-ST-40C の 5.8.3.7 以降）。docs/sources/standards/software/ の原文の抜粋が、この範囲を含まない。
- ISO/IEC/IEEE 29119-2〜ISO/IEC/IEEE 29119-5。手元の原文は、ISO の試し読みのサイト OBP（Online Browsing Platform）で参照できる範囲だけである。試し読みに、試験の結果を確認できる箇条がない。

## 根拠にした資料と水準

このファイルの規則は、次の原文を参照して立てた。

- ECSS-E-ST-40C Rev.1：欧州宇宙標準化協力機構（ECSS。European Cooperation for Space Standardization）が、全文を無料で公開している。和訳はないので、英語の原文（docs/sources/standards/software/process/ecss-2025-e-st-40c-rev1-software-3.md と -4.md）を参照した。
- ISO/IEC/IEEE 29119-1：ユーザーが入手した全文の原文（docs/sources/standards/software/testing/iso-iec-ieee-2022-29119-1-general-concepts-3.md）を参照した。

どちらも全文を参照できる。規則の列には、根拠の箇条の原文の文を写した。ECSS-E-ST-40C Rev.1 の文は、規定の表現 shall を含む。そのため、WF-1〜WF-8 の水準は本文である。ISO/IEC/IEEE 29119-1 の 3.85 は、用語の定義で、規定の表現（shall、should、may など。[forms.md](../../../md-ref/WAISO-JP/forms.md)）を含まない。そのため、ユーザーの決定（2026-11-30、README.md「記述の規則」）に従い、WF-9 の水準を知識にした。箇条の番号は、原文の目次と本文の番号で確認した。

5.8.3.5b と 5.8.3.6a のように、要求の文の後に表か番号付きの項目がある箇条では、規則の列に要求の文を写した。規則が判定する表の行と項目は、節「規則が判定する項目」にある。

## 規則の表

| ID | 規格 | 箇条 | 水準 | 範囲 | 対象 | テスト | 規則 | パラメーター | 判定者 | 分野 | 重大 | 件数 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WF-1 | ECSS-E-ST-40C Rev.1 | 5.8.3.6a | 本文 | S | 試験の結果 | sw-test | The supplier shall verify the unit tests results ensuring that: | {} | P | SW | 1 | なし |
| WF-2 | ECSS-E-ST-40C Rev.1 | 5.8.3.5b | 本文 | S | 網羅率の記録 | sw-cov-stmt | The supplier shall verify that the following code coverage is achieved | {"defaults": {"A": 1, "B": 1}} | P | SW | 1 | なし |
| WF-3 | ECSS-E-ST-40C Rev.1 | 5.8.3.5b | 本文 | S | 網羅率の記録 | sw-cov-dec | The supplier shall verify that the following code coverage is achieved | {"defaults": {"A": 1, "B": 1}} | P | SW | 1 | なし |
| WF-4 | ECSS-E-ST-40C Rev.1 | 5.8.3.5b | 本文 | S | 網羅率の記録 | sw-cov-mcdc | The supplier shall verify that the following code coverage is achieved | {"defaults": {"A": 1}} | P | SW | 1 | なし |
| WF-5 | ECSS-E-ST-40C Rev.1 | 5.8.3.5d | 本文 | N | 検証報告 | なし | If it can be justified that the required percentage cannot be achieved by test execution, then analysis, inspection or review of design shall be applied to the non-covered code. | なし | L | SW | 1 | なし |
| WF-6 | ECSS-E-ST-40C Rev.1 | 5.8.3.5c | 本文 | N | 検証報告 | なし | The supplier shall measure code coverage by analysis of the results of the execution of tests. | なし | L | SW | 0 | なし |
| WF-7 | ECSS-E-ST-40C Rev.1 | 5.8.3.5e | 本文 | F | 検証報告 | なし | In case the traceability between source code and object code cannot be verified, the supplier shall perform additional code coverage analysis on object code level as follows: | なし | L | SW | 1 | なし |
| WF-8 | ECSS-E-ST-40C Rev.1 | 5.8.3.6a | 本文 | N | 試験報告 | なし | The supplier shall verify the unit tests results ensuring that: | なし | L | SW | 0 | なし |
| WF-9 | ISO/IEC/IEEE 29119-1 | 3.85 | 知識 | N | 試験計画 | なし | set of preconditions, inputs and expected results (3.35), developed to drive the execution of a test item (3.107) to meet test objectives (3.114) | なし | L | SW | 0 | 3 |

範囲が S の規則のテストは、[checks/README.md](../../../../src/WAISO-harness/waiso_for_software/checks/README.md) にある。同じ README は、網羅できなかった箇所に付けた理由の判定を、sw-cov-just と呼ぶ。README では、sw-cov-just はエディターが判定する。WF-5 は、この判定の規則である。範囲が N なので、WF-5 のテストの列は「なし」である。

## 判定者、重大、件数の理由

| ID | 判定者の理由 | 重大の理由 | 件数の理由 |
|---|---|---|---|
| WF-1 | なし | 失敗した試験は、ソフトウェアが要求のとおりに動かないことを示す。 | なし |
| WF-2 | なし | 網羅率の不足は、コンポーネントが分類の求める検証を受けていないことを示す。 | なし |
| WF-3 | なし | 同上 | なし |
| WF-4 | なし | 同上 | なし |
| WF-5 | 網羅できなかった箇所の振る舞いを、分析か、検査か、設計のレビューが示すかは、検証報告の文を参照すれば判定できる。最終の確認は人間が行える。 | 理由のない未網羅の箇所は、検証を受けていないコードである。 | なし |
| WF-6 | 測定の方法は、検証報告の文を参照すれば判定できる。 | 測定の方法の記述が欠けても、網羅率の値は WF-2〜WF-4 で判定できる。 | なし |
| WF-7 | 対応を確認できるかは、コンパイラーの最適化の設定と検証報告を参照すれば判定できる。 | 分類 A で網羅を示せないコードは、検証を受けていないコードである。 | なし |
| WF-8 | 要約の記述は、試験報告の文を参照すれば判定できる。 | 欠けた記述は、試験のログから補える。 | なし |
| WF-9 | 試験ケースの記述は、試験計画の文を参照すれば判定できる。 | 欠けた項目は、試験の実行の前に追加できる。 | 試験ケースが多いと、同じ欠けが何件も出る。 |

## パラメーターの値と根拠

### WF-2〜WF-4 の値

defaults は、ECSS-E-ST-40C が 5.8.3.5b の表に示す値である。網羅率は比なので、100 % を 1 と記載した。

| 網羅の種類 | 分類 A | 分類 B | 分類 C | 分類 D |
|---|---|---|---|---|
| 命令（WF-2） | 1 | 1 | 成果物 | 成果物 |
| 判定（WF-3） | 1 | 1 | 成果物 | 成果物 |
| 改良条件判定（MC/DC、WF-4） | 1 | 成果物 | 成果物 | 成果物 |

表の「成果物」は、5.8.3.5b が TBA（To Be Agreed）とする値である。TBA は、顧客と合意して決定する値を表す（5.8.3.5b の表の NOTE）。この値は、成果物が評価の前に記載する。これは、[WAISO-Auth の決定](../../../waiso-auth/decisions.md) 42 による。決定 42 は、ソースにしきい値がない量の値を、成果物が評価の前に記載すると規定する。記載する先は、重要度の分類の記録にある、各コンポーネントの欄 thresholds である。キーは、網羅の種類ごとに次のとおりである。

- 命令：stmt
- 判定：dec
- MC/DC：mcdc

### 成果物が記載するしきい値の記載の方法

[formalization/review.md](../../../waiso-auth/formalization/review.md)「規則の表のパラメーターの列」は、成果物が記載するしきい値の規則に、次の 3 個のキーを置く。

- threshold
- compare
- tolerance

この形の規則を適用する成果物は、YAML のヘッダーを有する qmd か markdown のファイルだけである。網羅率の記録は、LCOV（網羅率のツール lcov のトレースファイル）の形式で、YAML のヘッダーを有しない。そのため、WF-2〜WF-4 のパラメーターは、この 3 個のキーを有しない。しきい値は、[software/formalization.md](../../../waiso-auth/software/formalization.md)「しきい値」のとおり、重要度の分類の記録に記載する。次の 2 点は、[criticality-record.md](../../../waiso-auth/software/criticality-record.md)「評価の日付と、記録のしきい値」にある。

- 評価の日付の決定の方法
- 記録に記載したしきい値を使用する条件

### WF-1 のパラメーター

sw-test は、パラメーターを使用しない。

## 規則が判定する項目

規則の列に写した要求の文と、規則が判定する内容の対応は、次のとおりである。

| ID | 規則が判定する内容 |
|---|---|
| WF-1 | 5.8.3.6a の項目 6（test results conform to expected results）。試験の結果に記録した全ての試験は、期待した結果どおりに完了する。 |
| WF-2 | 5.8.3.5b の表の行 Source code statement coverage。各コンポーネントの命令網羅率は、分類 A と B で 100 %、分類 C と D で成果物が評価の前に記載したしきい値以上である。 |
| WF-3 | 5.8.3.5b の表の行 Source code decision coverage。各コンポーネントの判定網羅率は、分類 A と B で 100 %、分類 C と D で成果物が評価の前に記載したしきい値以上である。 |
| WF-4 | 5.8.3.5b の表の行 Source code modified condition and decision coverage。各コンポーネントの改良条件判定網羅率（MC/DC）は、分類 A で 100 %、分類 B〜D で成果物が評価の前に記載したしきい値以上である。網羅できなかった箇所の扱いは、WF-5 の 5.8.3.5d にある。 |
| WF-5 | 試験で網羅できなかった各箇所について、検証報告は、その箇所が期待どおりに振る舞うことを、分析か、検査か、設計のレビューによって示す。 |
| WF-6 | 検証報告は、網羅率を試験の実行の結果から測定したことを示す。 |
| WF-7 | 5.8.3.5e の表の行 Object code coverage。ソースコードとオブジェクトコードの対応を確認できない分類 A のコンポーネントについて、検証報告は、オブジェクトコードの網羅率 100 % を示す。 |
| WF-8 | 5.8.3.6a の項目 9 と 10。単体試験が試験計画の終了の基準を満たさずに完了したとき、試験報告の要約は、試験の完了の仕方を記載し、完了していない試験と修正していない欠陥を挙げる。 |

## 要求の内容と本文で確認する点

水準が知識の規則は WF-9 だけである。WF-9 の要求の内容と、確認する点は、次のとおりである。ISO/IEC/IEEE 29119-1 の全文は、入手済みである。

| ID | 要求の内容 | 確認する点 |
|---|---|---|
| WF-9 | 試験計画の各試験ケースは、事前条件、入力、期待する結果を有する。 | 3.85 の定義を使用し、試験ケースの記述を求める要求の文が、ISO/IEC/IEEE 29119-1〜29119-3 にあるか |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-25 | 最初の版 |
| 2026-11-30 | 規則の列を、根拠の箇条の原文の文にした。WF-2〜WF-4 の箇条を、写した文の箇条 5.8.3.5b にした。3.85 の定義の文は規定の表現を含まないので、WF-9 の水準を知識にした。WF-5 の判定者を LH から L に、WF-6〜WF-9 の判定者を H から L にした（決定 75）。節「規則が判定する項目」を追加した。節「本文で確認する点」を「要求の内容と本文で確認する点」にした。節「参照するドキュメント」を追加した。禁止の語を規定の語にした。 |
