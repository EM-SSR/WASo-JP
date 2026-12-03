# cad-simulation-report の規則の表（解析の報告書）

解析の報告書（qmd。Quarto Markdown のファイル）に適用する規則の表である。表の形と記述の規則は [README.md](../README.md) にある。メッシュと解析の結果のファイルに適用する規則は、[cad-simulation-mesh.md](cad-simulation-mesh.md) にある。

## 規格と、根拠の水準

原文のユニットは、.work/units/waiso/units.jsonl にある。NASA-STD-7009B、FDA-2013-D-1530、FDA-2021-D-0980 のユニットは全文である。ASME と NAFEMS の規格のユニットは、販売ページの概要か目次である。JSCES S-HQC001 のユニットはない。

規則の列には、根拠の箇条の原文の文を写した。目次の見出しか、規定の表現を含まない文を写した規則は、水準を知識にした（README.md「記述の規則」）。目次のない規格の箇条は「全体」である。

略語と記号は、次のとおりである。

- QOI（Quantity of Interest）：関心のある量
- GCI（Grid Convergence Index）：格子収束指数
- E、u_val、δ_model：比較の誤差、妥当性確認の不確かさ、モデルの誤差

式は、[cad/formalization.md](../../../waiso-auth/cad/formalization.md) の「解析の報告書」の節にある。数値の欄の形は、[waiso_for_cad/checks/README.md](../../../../src/WAISO-harness/waiso_for_cad/checks/README.md) の「解析の報告書の欄」にある。

## 規則の表

| ID | 規格 | 箇条 | 水準 | 範囲 | 対象 | テスト | 規則 | パラメーター | 判定者 | 分野 | 重大 | 件数 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WV-1 | FDA-2013-D-1530 | Outline of the CM&S Report | 本文 | S | 解析の報告書 | report-record | In the following section, we provide the recommended headings and details for a CM&S report contained within a regulatory submission. | {"items": ["qoi", "geometry", "assumptions", "equations", "materials", "boundary_conditions", "mesh", "solver", "code_verification", "validation", "uncertainty", "sensitivity", "limitations"]} | P | CAD | 0 | 3 |
| WV-2 | NASA-STD-7009B | 4.3.8.8 | 本文 | S | 解析の報告書 | report-record | The records of M&S development and use as shown in Appendix A shall be included in the report of M&S results to decision makers. | {"items": ["units", "messages", "review"]} | P | CAD | 0 | 3 |
| WV-3 | ASME V&V 20 | 2-4 | 知識 | S | 解析の報告書 | report-gci | Solution Verification | {"kinds": ["recompute"]} | P | CAD | 1 | なし |
| WV-4 | ASME V&V 20 | 2-4 | 知識 | S | 解析の報告書 | report-gci | Solution Verification | {"kinds": ["ratio"], "min_ratio": 1.3} | P | CAD | 0 | なし |
| WV-5 | ASME V&V 20 | 2-4 | 知識 | S | 解析の報告書 | report-gci | Solution Verification | {"kinds": ["residual"], "min_residual_drop": 3} | P | CAD | 0 | なし |
| WV-6 | ASME V&V 20 | 5、6-2 | 知識 | S | 解析の報告書 | report-vv20 | Evaluation of Validation Uncertainty<br>Interpretation of Validation Results Using E and uval With No Assumptions Made About Error Distributions | {"kinds": ["recompute"]} | P | CAD | 1 | なし |
| WV-7 | ASME V&V 20 | 6-3 | 知識 | S | 解析の報告書 | report-vv20 | Interpretation of Validation Results Using E and uval With Assumptions Made About Error Distributions | {"kinds": ["coverage"]} | P | CAD | 0 | なし |
| WV-8 | NASA-STD-7009B | 4.3.1.5 | 本文 | S | 解析の報告書 | report-range | Either of the following shall be performed: a. Ensure M&S uses are conducted in accordance with the permissible uses and within the domains of V&V for the M&S, or b. Placard the M&S and analysis results with a warning that the M&S were not used in accordance with the permissible uses or were used outside the domains of V&V and include the type of limit exceeded, the extent that the limit was exceeded, and an assessment of the consequences of this action on the M&S results. | {} | P | CAD | 1 | なし |
| WV-9 | NASA-STD-7009B | 4.2.1.3 | 本文 | S | 解析の報告書 | report-units | A record of the units and vector coordinate frames for all quantities and input/output variables or parameters in the M&S shall be maintained (where applicable). | {} | P | CAD | 0 | 3 |
| WV-10 | FDA-2013-D-1530 | IV | 本文 | W' | 解析の報告書 | なし | You should describe and provide rationale for the assumptions and simplifications used to generate the system configuration as compared to the actual device and environment. | なし | L | CAD | 0 | 3 |
| WV-11 | FDA-2013-D-1530 | IX | 本文 | W' | 解析の報告書 | なし | Note that rationale should be provided for the solver settings, whether they are adjusted from the default settings or not. | なし | L | CAD | 0 | 3 |
| WV-12 | FDA-2013-D-1530 | VI | 本文 | W' | 解析の報告書 | なし | You should describe and provide rationale for the assumptions and simplifications used to determine the system properties. Identify the source and provide the reference for the properties (e.g., literature, in vivo, ex vivo, in vitro testing). | なし | L | CAD | 0 | 3 |
| WV-13 | FDA-2013-D-1530 | VIII | 本文 | N | 解析の報告書 | なし | You should describe and provide rationale for the assumptions and simplifications used to discretize the computational domain. Report the criteria used to determine that the discretization was sufficient to resolve the QOI(s). | なし | L | CAD | 0 | なし |
| WV-14 | FDA-2013-D-1530 | X | 本文 | N | 解析の報告書 | なし | You should describe the method (e.g., in vivo, ex vivo or in vitro comparator) used to assess the validity of the computational model. Report and compare the QOI(s) from the computational model and the comparator. | なし | L | CAD | 1 | なし |
| WV-15 | FDA-2013-D-1530 | X | 本文 | F | 解析の報告書 | なし | You should discuss why the method of comparison and the degree of agreement between QOI(s) from the comparator and computational model are appropriate for using the computational model in the context of use. | なし | H | CAD | 1 | なし |
| WV-16 | FDA-2013-D-1530 | XI | 本文 | N | 解析の報告書 | なし | You should provide the results with sufficient level of detail, including labels and legends. | なし | H | CAD | 0 | 3 |
| WV-17 | FDA-2013-D-1530 | XIII | 本文 | N | 解析の報告書 | なし | We recommend that you provide details regarding how the assumptions, simplifications, sensitivity and uncertainty analyses described in the previous sections might affect the output of the computational model, the interpretation of the results, and the relevance to the context of use. | なし | L | CAD | 0 | なし |
| WV-18 | NASA-STD-7009B | 4.1.1.5 | 本文 | N | 解析の報告書 | なし | A record of acceptance criteria for the M&S shall be maintained, including: | なし | L | CAD | 0 | なし |
| WV-19 | NASA-STD-7009B | 4.2.5.2 | 本文 | N | 解析の報告書 | なし | A record of the domain of validation of the validated M&S shall be maintained. | なし | L | CAD | 0 | なし |
| WV-20 | NASA-STD-7009B | 4.3.1.2 | 本文 | F | 解析の報告書 | なし | A record of the appropriateness of the M&S relative to its proposed use(s) shall be maintained. | なし | L | CAD | 1 | なし |
| WV-21 | NASA-STD-7009B | 4.3.1.6 | 本文 | W' | 解析の報告書 | なし | A record of the observed warning messages, error messages, and explanations for the messages resulting from the use of the M&S shall be maintained. | なし | L | CAD | 0 | 3 |
| WV-22 | NASA-STD-7009B | 4.3.8.1 | 本文 | N | 解析の報告書 | なし | When reporting M&S results to decision makers, explicit warnings shall be included for the following occurrences, accompanied by at least a qualitative estimate of the impact of the occurrence: | なし | L | CAD | 1 | なし |
| WV-23 | NASA-STD-7009B | 4.3.8.2 | 本文 | N | 解析の報告書 | なし | When reporting M&S results to decision makers, an estimate of results uncertainty, as defined in [M&S 29 (1)-(3)], shall be included in one of the following ways: | なし | L | CAD | 1 | なし |
| WV-24 | NASA-STD-7009B | 4.3.8.3 | 本文 | N | 解析の報告書 | なし | A description of the processes used to obtain the estimate of uncertainty as defined in [M&S 28 (1)-(3)] shall be included when reporting M&S results to decision makers. | なし | L | CAD | 0 | なし |
| WV-25 | NASA-STD-7009B | 4.3.8.4 | 本文 | N | 解析の報告書 | なし | The outcome of the M&S capability assessment performed per [M&S 48] shall be included in reporting M&S results to decision makers. | なし | L | CAD | 0 | なし |
| WV-26 | NASA-STD-7009B | 4.3.8.5 | 本文 | N | 解析の報告書 | なし | The outcome of the M&S results assessment performed per [M&S 31] shall be included in reporting M&S results to decision makers. | なし | L | CAD | 0 | なし |
| WV-27 | NASA-STD-7009B | 4.3.8.7 | 本文 | N | 解析の報告書 | なし | The qualifications of the developers of the M&S and the users, operators, or analysts involved in producing the results from the M&S, including, but not limited to, their relevant education, training, and experience, shall be included in the report of M&S results to decision makers. | なし | L | CAD | 0 | なし |
| WV-28 | NASA-STD-7009B | 4.3.8.9 | 本文 | N | 解析の報告書 | なし | The assessment of, and rationale for, acceptance of the risks associated with the results from the M&S-based analysis as determined in [M&S 49] shall be included in reporting M&S results to decision makers. | なし | L | CAD | 0 | なし |
| WV-29 | FDA-2021-D-0980 | VI.A.(1) | 本文 | N | 解析の報告書 | なし | Step 1 in the framework is to describe the question(s) of interest to be addressed in the regulatory submission that will be informed by the computational model. | なし | L | CAD | 0 | なし |
| WV-30 | FDA-2021-D-0980 | VI.A.(2) | 本文 | N | 解析の報告書 | なし | The COU statement should include a detailed description of what will be modeled and how model outputs will be used to answer the question of interest. | なし | L | CAD | 0 | なし |
| WV-31 | FDA-2021-D-0980 | VI.A.(3) | 本文 | F | 解析の報告書 | なし | Model risk is assessed because the level of credibility of a model should be commensurate to the risk associated with using the model to address the question of interest. We recommend assessing model risk following ASME V&V 40, which considers model risk as a combination of two factors, model influence and decision consequence. | なし | H | CAD | 1 | なし |
| WV-32 | FDA-2021-D-0980 | VI.B | 本文 | W' | 解析の報告書 | なし | In some cases, there may be a need to define new categories if the credibility evidence does not fit into any of the following categories. | なし | L | CAD | 0 | 3 |
| WV-33 | FDA-2021-D-0980 | VI.C | 知識 | W' | 解析の報告書 | なし | Step 5 in the framework is to define credibility factors for the planned credibility evidence and set credibility goals for each credibility factor, with a plan to achieve these goals. | なし | L | CAD | 0 | 3 |
| WV-34 | FDA-2021-D-0980 | VI.D | 本文 | F | 解析の報告書 | なし | The post-study adequacy assessment should also include a rationale for why the credibility evidence is sufficient to support using the model for the COU, given the risk assessment. | なし | H | CAD | 1 | なし |
| WV-35 | ASME V&V 10 | 全体 | 知識 | N | 解析の報告書 | なし | V&V 10 provides users with general guidance to implementing the processes of computational model VVUQ | なし | L | CAD | 0 | なし |
| WV-36 | ASME V&V 40 | 全体 | 無料 | F | 解析の報告書 | なし | The credibility should be commensurate with the degree to which the computational model is relied on as evidence of device performance, functional characteristic, and/or safety to support a decision, and the consequences of that decision being incorrect. | なし | H | CAD | 0 | なし |
| WV-37 | ASME VVUQ 1 | 全体 | 知識 | W' | 解析の報告書 | なし | This Standard provides a harmonized set of definitions for verification, validation, and uncertainty quantification (VVUQ) concepts. | なし | L | CAD | 0 | なし |
| WV-38 | ASME VVUQ 10.2 | 5 | 知識 | N | 解析の報告書 | なし | Uncertainty Quantification in Model Validation Assessment | なし | L | CAD | 0 | なし |
| WV-39 | NAFEMS ESQMS:01 | 附属書 B | 知識 | N | 解析の報告書 | なし | Annex B: Simulation categories of risk | なし | L | CAD | 0 | なし |
| WV-40 | JSCES S-HQC001 | 附属書 B | 知識 | N | 解析の報告書 | なし | （参考）重要性の区分と解析者に要求される最低限の経験 | なし | L | CAD | 0 | なし |
| WV-41 | JSCES S-HQC001 | 8.6 | 知識 | N | 解析の報告書 | なし | 製品及びサービスのリリース | なし | L | CAD | 0 | なし |

## 判定者、重大、件数の理由

決定の方法は、[column-values.md](../column-values.md) にある（WAISO-Auth の決定 75）。L の規則は qmd の文字で判定できるので、判定者の理由は「なし」である。

| ID | 判定者の理由 | 重大の理由 | 件数の理由 |
|---|---|---|---|
| WV-1、WV-2 | なし | なし | 欄のない項目が 3 個以上あれば、書き手が記録の手順を誤ったと判断した。 |
| WV-3、WV-6 | なし | 報告の GCI か δ_model が違うと、意思決定者は、誤った値を判断に使用する。 | なし |
| WV-8 | なし | 範囲外の入力に警告がないと、意思決定者は、精度の分からない結果を判断に使用する。 | なし |
| WV-9 | なし | なし | 単位のない欄が多いと、読み手は値を誤読する。 |
| WV-10〜WV-12、WV-21 | なし | なし | 理由や出典のない項目が多いと、認証官が前提を確認できない。 |
| WV-14 | なし | 比較がないと、意思決定者は、モデルが現実を表すかを判断できない。 | なし |
| WV-15、WV-34 | 証拠の十分さの判断で、[generalization.md](../../../waiso-auth/generalization.md)「判定者の分類の方法」の H の候補である。 | 証拠が十分でないモデルの結果は、判断に使用できない。 | なし |
| WV-16 | 図のラベルと凡例は、描画のときに生成する図の画素にあり、エディターが参照する qmd のファイルにない。 | なし | ラベルのない図が多いと、読み手は結果を誤読する。 |
| WV-20 | なし | 用途の適切さの記録がないと、意思決定者は、許されない用途の結果を使用する。 | なし |
| WV-22、WV-23 | なし | 警告か不確かさの記述がないと、意思決定者は、結果の弱点を知らずに使用する。 | なし |
| WV-31、WV-36 | モデルのリスクの判断で、generalization.md の H の候補である。 | WV-31：書き手がリスクを低く評価すると、意思決定者は、証拠が十分でないまま結果を使用する。 | なし |
| WV-32、WV-33 | なし | なし | 分類や水準のない証拠が多いと、認証官は信頼性を評価できない。 |

## パラメーターの値と根拠

WV-1 と WV-2 の items は、[cae-standards.md](../../../waiso-auth/survey/cae-standards.md)「解析の報告書に求める記録」の 16 項目を分割した。両方の規格が求める項目は WV-1 だけに置いたので、同じ欄の指摘は 1 回だけ出力される。WV-10 は IV の B の文を写した。III〜X の各節の B は、同じ形の文である。

| 値 | 根拠 | 水準 |
|---|---|---|
| min_ratio 1.3 | Celik ら（2008）が経験の値として示す細分の比の最小値 | 無料 |
| min_residual_drop 3 | Celik ら（2008）が示す、正規化した残差の低下の桁数 | 無料 |
| 包含係数 [2, 3] | NIST IR 8298 の要約。テストの中の固定の値である | 無料 |

## 水準が知識の規則の資料

資料は、docs/sources/standards/mechanical/simulation/ にある。

| 規則 | 資料 | 写した文の場所 |
|---|---|---|
| WV-33 | FDA-2021-D-0980 の全文 | VI.C の 1 番目の文 |
| WV-3〜WV-7 | asme-2009-vv-20-toc.txt | 2-4、Section 5、6-2、6-3 の見出し |
| WV-35、WV-37 | asme-2019-vv-10-sales.md、asme-2022-vvuq-1-sales.md | 概要の 2 番目の文、最後の段落の文 |
| WV-38、WV-39 | asme-2021-vvuq-10-2-toc.txt、nafems-2020-esqms-01-sales.md | Section 5、附属書 B の見出し |
| WV-40、WV-41 | jsces-2017-s-hqc001-sales.md | 附属書 B、8.6 の見出し |

## 要求の内容と本文で確認する点

| 規則 | 確認する点 |
|---|---|
| WV-3〜WV-5 | V&V 20 の 2-4 が、p と GCI の再計算の一致、1.3 を超える細分の比、3 桁以上の残差の低下を求めるか。GCI の式が本文と同じか |
| WV-6、WV-7 | V&V 20 の 5、6-2、6-3 が、E、u_val、δ_model の区間の端の再計算の一致と、2 以上 3 以下の包含係数を求めるか。NIST IR 8298 の要約から取った式が本文と同じか |
| WV-33 | FDA-2021-D-0980 の VI.C が、因子ごとに段階、目標、達成した水準を求めるか |
| WV-35 | V&V 10 が、コードの検証、解の検証、妥当性確認の結果を別々に記載することを求めるか |
| WV-37 | VVUQ 1 が、検証、妥当性確認、不確かさの定量化の語を、定義の意味で使用することを求めるか |
| WV-38 | VVUQ 10.2 の箇条 5 が、予測と実験の差を、平均、面積、誤差のどれかの指標で示すことを求めるか |
| WV-39、WV-40 | ESQMS:01 と S-HQC001 の附属書 B が、リスクか重要性の区分と、解析者の経験の記載を求めるか |
| WV-41 | S-HQC001 の 8.6 が、結果を発行する前に、許可した者の記録を求めるか。根拠は ISO 9001 の 8.6 の読替えである |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 記録なし | 最初の版。日付ごとの変更の記録はない |
| 2026-11-30 | 規則の列を、根拠の箇条の原文の文か、目次の見出しにした（WAISO-Auth の決定 76）。WV-1、WV-2、WV-6、WV-10 の箇条を、写した文の箇条にした。WV-3〜WV-7、WV-33、WV-35、WV-37〜WV-40 の水準を知識にした。WV-20 の判定者を、決定 75 に従い、L にした。H の規則に理由を記載した。節「水準が知識の規則の資料」と「変更の履歴」を追加した |
