# software-criticality-trace の規則の表（重要度の分類とトレース）

## 範囲

このファイルは、9 個の規則を有する。対象は、ソフトウェアの重要度の分類の記録とトレース行列である。6 個はプログラムが判定し、3 個はエディターが判定する。表の形と記述の規則は [README.md](../README.md) にある。参照するドキュメントは、節「参照するドキュメント」にある。

Software の規則は、3 個のファイルに分割した。

- 試験の結果、網羅率、試験のドキュメント：[software-testing.md](software-testing.md)
- 静的解析、型チェック、循環的複雑度、ISO/IEC 5055 の弱点、証明：[software-static-analysis.md](software-static-analysis.md)
- 重要度の分類の記録とトレース行列：このファイル

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [README.md](../README.md) | 規則の表の形と記述の規則 |
| [column-values.md](../column-values.md) | 判定者、分野、重大、件数の決定の方法 |
| [WAISO-Auth の software/formalization.md](../../../waiso-auth/software/formalization.md) | Software のテストの式。節「重要度の分類」と「トレースの欠け」 |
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
| ECSS-Q-ST-80C Rev.2 | 2025-04-30（Rev.2） | ソフトウェアのディペンダビリティーと安全性（6.2.2.2、6.2.2.3、6.2.2.10） |
| ECSS-E-ST-40C Rev.1 | 2025-04-30（Rev.1） | トレースの検証（5.8.3.3a、5.8.3.4a、5.8.3.5a、5.8.3.6a） |

版は [standards.tsv](../../../../src/WAISO-harness/data/standards.tsv) の版である。

## 規則を立てていない範囲

次の範囲には、規則を立てていない。

- システムレベルで製品の分類を決定する解析（ECSS-Q-ST-80C の 6.2.2.1）。解析は、システムのドキュメントで行う。ソフトウェアの成果物では確認できない。
- ハードウェアとソフトウェアの相互作用解析（6.2.2.8、6.2.2.9）。Software の型に、この解析のドキュメントがない。
- システム要求とソフトウェア要求のトレース（ECSS-E-ST-40C の 5.8.3.2a）。トレース行列の欄は、システム要求を有しない。

## 根拠にした資料と水準

このファイルの規則は、次の資料を参照して立てた。

- ECSS-Q-ST-80C Rev.2：6.2.2 の和訳（docs/md-ref/WAISO-JP/sw-process/ecss-q-st-80c-rev-2/clause-6/）を参照した。
- ECSS-E-ST-40C Rev.1：和訳がないので、英語の原文（docs/sources/standards/software/process/ecss-2025-e-st-40c-rev1-software-3.md と -4.md）を参照した。

どちらの規格も、欧州宇宙標準化協力機構（ECSS。European Cooperation for Space Standardization）が全文を無料で公開している。規則の列には、根拠の箇条にある要求の文を、原文のまま写した。どの文も、規定の表現 shall を含む。そのため、水準は、どの規則も本文である（[requirements.md](../../requirements.md)「原文の入手」）。水準が知識の規則はないので、このファイルは、節「要求の内容と本文で確認する点」を有しない。箇条の番号は、訳文と原文の番号で確認した。

要求の文が「ensuring that:」の後に番号付きの項目を列挙する箇条と、一つの要求の文から複数の規則を立てた箇条がある。規則が判定する内容は、節「規則が判定する項目」にある。

## 規則の表

節「規則が判定する項目」の c0 と c は、[criticality-record.md](../../../waiso-auth/software/criticality-record.md) にあるコンポーネントの欄である。c0 は解析で決定した分類、c は干渉するコンポーネントから分類を引き継いだ後の分類である。

| ID | 規格 | 箇条 | 水準 | 範囲 | 対象 | テスト | 規則 | パラメーター | 判定者 | 分野 | 重大 | 件数 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WF-19 | ECSS-Q-ST-80C Rev.2 | 6.2.2.2a | 本文 | S | 重要度の分類の記録 | sw-component-map | The supplier shall perform a software dependability and safety analysis of the software products, using the results of system-level safety and dependability analyses, in order to determine the criticality of the individual software components. | {} | P | SW | 1 | なし |
| WF-20 | ECSS-Q-ST-80C Rev.2 | 6.2.2.10a | 本文 | S | 重要度の分類の記録 | sw-crit | If it cannot be prevented that software components cause failures of higher criticality components, due to failure propagation or use of shared resources, then all the involved components shall be classified at the highest criticality category among them. | {} | P | SW | 1 | なし |
| WF-21 | ECSS-Q-ST-80C Rev.2 | 6.2.2.2a | 本文 | F | 重要度の分類の記録 | なし | The supplier shall perform a software dependability and safety analysis of the software products, using the results of system-level safety and dependability analyses, in order to determine the criticality of the individual software components. | なし | L | SW | 1 | なし |
| WF-22 | ECSS-Q-ST-80C Rev.2 | 6.2.2.3b | 本文 | N | 重要度の分類の記録 | なし | Methods and techniques for software dependability and safety analysis shall be agreed between the supplier and customer. | なし | L | SW | 0 | なし |
| WF-23 | ECSS-Q-ST-80C Rev.2 | 6.2.2.10a | 本文 | F | 重要度の分類の記録 | なし | If it cannot be prevented that software components cause failures of higher criticality components, due to failure propagation or use of shared resources, then all the involved components shall be classified at the highest criticality category among them. | なし | L | SW | 1 | なし |
| WF-24 | ECSS-E-ST-40C Rev.1 | 5.8.3.3a | 本文 | S | トレース行列 | sw-trace | The supplier shall verify the architecture of the software item and the interface design ensuring that: | {"kinds": ["要求から設計"]} | P | SW | 1 | なし |
| WF-25 | ECSS-E-ST-40C Rev.1 | 5.8.3.5a | 本文 | S | トレース行列 | sw-trace | The supplier shall verify the software code ensuring at least that: | {"kinds": ["設計からコード"]} | P | SW | 1 | なし |
| WF-26 | ECSS-E-ST-40C Rev.1 | 5.8.3.5a | 本文 | S | トレース行列 | sw-trace | The supplier shall verify the software code ensuring at least that: | {"kinds": ["コードから設計"]} | P | SW | 0 | 3 |
| WF-27 | ECSS-E-ST-40C Rev.1 | 5.8.3.6a | 本文 | S | トレース行列 | sw-trace | The supplier shall verify the unit tests results ensuring that: | {"kinds": ["要求から試験"]} | P | SW | 1 | なし |

範囲の列の値は、README の「表の形」が規定する。このファイルの値は、次の 3 個である。

- S（強い）：プログラムで判定する規則
- N（近い）：文や段落を参照して判定する規則
- F（遠い）：ドキュメント、ファイル、ディレクトリーを参照して判定する規則

範囲が S の規則のテストは、[checks/README.md](../../../../src/WAISO-harness/waiso_for_software/checks/README.md) にある。

## 判定者、重大、件数の理由

| ID | 判定者の理由 | 重大の理由 | 件数の理由 |
|---|---|---|---|
| WF-19 | なし | コンポーネントに属さないファイルは、分類としきい値が決定されず、検証を受けない。 | なし |
| WF-20 | なし | 低すぎる分類のコンポーネントは、分類が求める検証を受けない。 | なし |
| WF-21 | 理由が解析の結果に合うかは、記録と解析の報告を比較すれば判定できる。判定者の L は、大規模言語モデル（LLM。Large Language Model）のエディターである。最終の確認は人間が行える（WAISO-Auth の決定 75）。 | 理由のない c0 は、認証官が分類を審査できない。 | なし |
| WF-22 | 方法と技法の記述は、記録の文を参照すれば判定できる。 | 方法と技法の記述が欠けても、分類の値は WF-20 と WF-21 で判定できる。 | なし |
| WF-23 | 分離の証拠が十分かは、設計と記録を比較すれば判定できる。 | 証拠のない分離は、低すぎる分類を生み、分類が求める検証を省く。 | なし |
| WF-24 | なし | 設計の要素を有しない要求は、実装されない。 | なし |
| WF-25 | なし | コードを有しない設計の要素は、実装されていない。 | なし |
| WF-26 | なし | なし | 理由の書き落としは、1 個の成果物の多くのファイルに出る。3 件以上出たときは、トレース行列を作成する手順の誤りと判断する。 |
| WF-27 | なし | 試験を有しない要求は、検証を受けない。 | なし |

## パラメーターの値と根拠

### WF-24〜WF-27 の kinds

テスト sw-trace は、欠けたリンクの種類を指摘の kind に記載する（[trace.py](../../../../src/WAISO-harness/waiso_for_software/checks/trace.py)）。種類は、次の 4 個である。

- 要求から設計
- 設計からコード
- コードから設計
- 要求から試験

規則ごとに、担当する種類を kinds で一つ選択した。4 個の規則で、[software/formalization.md](../../../waiso-auth/software/formalization.md)「トレースの欠け」の $n_{\mathrm{gap}}$ の 4 項を担当する。WF-26 の「トレースできない理由」は、トレース行列の欄 justified に記載する。

### WF-19、WF-20 のパラメーター

sw-component-map と sw-crit は、パラメーターを使用しない。

## 規則が判定する項目

規則の列に写した要求の文と、規則が判定する内容の対応は、次のとおりである。

| ID | 規則が判定する内容 |
|---|---|
| WF-19 | 6.2.2.2a の、個々のソフトウェアコンポーネントの重要度。成果物の全てのソースファイルは、重要度の分類の記録のちょうど 1 個のコンポーネントに属する。 |
| WF-20 | 6.2.2.10a の、最も高い重要度の分類。各コンポーネントの分類 c は、そのコンポーネントと、それが故障を起こせる全てのコンポーネントの c0 のうち、最も高い分類である。 |
| WF-21 | 6.2.2.2a の、解析の結果による重要度。各コンポーネントの c0 は、ディペンダビリティーと安全性の解析の結果に基づく理由を有する。 |
| WF-22 | 重要度の分類の記録は、顧客と合意した解析の方法と技法を挙げる。6.2.2.3a は、供給者が方法と技法を特定することを求める。 |
| WF-23 | 6.2.2.10a の、故障を防げない場合の条件。干渉の関係から外したコンポーネントの組は、分離の手段と、その証拠を有する。分離の手段の例は、6.2.2.10 の NOTE にある。 |
| WF-24 | 5.8.3.3a の項目 3（要求とソフトウェアコンポーネントのトレースの完全さ）。トレース行列の各要求は、設計の要素へのリンクを有する。 |
| WF-25 | 5.8.3.5a の項目 3（コードの、設計と要求へのトレース）。トレース行列の各設計の要素は、コードの部分へのリンクを有する。設計の内部のトレースは、5.8.3.4a の項目 3 にある。 |
| WF-26 | 5.8.3.5a の項目 4（トレースしないコードの理由）。トレース行列の各コードの部分は、設計の要素へのリンクか、トレースできない理由を有する。 |
| WF-27 | 5.8.3.6a の項目 2（単体試験の、要求、設計、コードへのトレース）。トレース行列の各要求は、試験へのリンクを有する。 |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-25 | 最初の版 |
| 2026-11-30 | 規則の列を、根拠の箇条の原文の要求の文にした。箇条の列を、写した文の箇条（6.2.2.2a、6.2.2.3b、6.2.2.10a、5.8.3.5a）にした。WF-21〜WF-23 の判定者を H から L にした（決定 75）。節「規則が判定する項目」を追加した。節「本文で確認する点」を削除した。節「参照するドキュメント」を追加した。禁止の語を規定の語にした。 |
