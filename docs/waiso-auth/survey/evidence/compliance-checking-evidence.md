# 規則への適合の自動テスト：出典の記録

[compliance-checking.md](../compliance-checking.md) に記載した数値と主張の出典である。

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| Eastman ら 2009 の 4 段階 | [Zhang・Ma・Broyd 2022](https://discovery.ucl.ac.uk/10150021/1/2022_EC3_paper%204.26.pdf) | Introduction | 「four steps: rule interpretation, target model preparation for checking, rule checking and reporting (Eastman et al., 2009)」 |
| 同上（別の二次の資料） | [Hjelseth 2016](https://www.itcon.org/papers/2016_23.content.07786.pdf) | 4 節、366 ページ | Rule derivation、building model preparation、rule execution、rule reporting |
| Solihin・Eastman 2015 の 4 クラス | 同上 | 4 節、366 ページ | Class 1 -- Rules that require a single or small number of explicit data、Class 2 -- simple derived attribute values、Class 3 -- extended data structure、Class 4 -- "proof of solution" |
| 4 クラスは計算の複雑さによる分類 | 同上 | 4 節、366 ページ | 「classify rules for BIM Models according to their computational complexity」 |
| 報告には検査しなかった規則も必要 | 同上 | 2 節、356 ページ | 「Reporting must therefore include what is not checked and what is checked to become a trustworthy check for practical impact.」 |
| データがない場合に「unknown」が必要 | [Zhang・Ma・Broyd 2022](https://discovery.ucl.ac.uk/10150021/1/2022_EC3_paper%204.26.pdf) | Reporting the "unknown" | 「it is crucial to have "unknown" when the corresponding data cannot be found in the model provided」 |
| RDC 50 の要求の数と規定の数 | [Soliman Junior・Formoso](https://research.hud.ac.uk/media/assets/document/schools/artdesignandarchitecture/research/idl/leanandbimabstracts/7-SolimanJrFormoso.pdf) | 4 節 | 1284 requirements、820 different regulations |
| 定性、定量、決定されない要求の割合 | 同上 | 4 節 | 56 % qualitative、37 % quantitative、7 % ambiguous |
| 論理の規則に書き換えられる要求 | 同上 | 4 節 | 「63% of requirements could be translated into parametric rules」 |
| クラスごとの割合 | 同上 | 4 節 | 「70% of requirements fit into class 1, 28% class 2, while the 2% remain are classified as class 3 or 4」 |
| Solibri での検査は広げにくかった。理由 | 同上 | 4 節 | 「the translation process of requirements into parametric rules is challenging due to the pre-defined structure of information from the software tool」 |
| Zhang・El-Gohary 2017 の設定と結果 | [Zhang・El-Gohary 2017](https://doi.org/10.1016/j.autcon.2016.08.027)（Semantic Scholar の要旨） | 要旨 | IBC 2009 の 19 章。「98.7% recall and 87.6% precision in noncompliance detection」 |
| I-SNACC の設定と結果 | [Wu ら 2023](https://doi.org/10.36680/j.itcon.2023.001)（OpenAlex の要旨） | 要旨 | IBC 2015 の 10 章、実プロジェクト 2 件。「95.2% precision and 100% recall in non-compliance detection」 |
| Fuchs ら 2024 の設定 | [Fuchs ら 2024](https://arxiv.org/abs/2407.21060) | 要旨、2.1 節 | GPT-3.5 の few-shot。ニュージーランドの建築基準の条項を LegalRuleML に訳したデータセット |
| 無作為の例の F1 | 同上 | 3.1 節 | 「the F1-Scores range between 53.5% and 60.6%」 |
| 条項ごとに似た例を選択した F1 | 同上 | 表 1 | RS per Clause reversed (n-grams) 70.3 % |
| 結論の F1 の範囲 0.54〜0.72 | 同上 | 3.1 節、表 3 | 無作為の例の最低 53.5 %、自己一貫性で選択した構成 72.0 % |
| 候補 3 本から選択させた結果 | 同上 | 3.4 節、表 3 | Choose from Best の F1 72.0 %。3 本の最良は 71.1 %、Oracle 75.4 % |
| Hassani ら 2024 の設定 | [Hassani ら 2024](https://arxiv.org/abs/2404.14356) | 図 2、VI 節 | 46 規則。zero-shot。temperature 0.2 |
| 文の単位と段落の単位の正解率 | 同上 | 表 I | GPT-3.5 30→63 %、Mixtral 33→69 %、GPT-4 41→81 % |
| Iversen・Huang 2025 の結果 | [Iversen・Huang 2025](https://doi.org/10.1016/j.autcon.2025.106707)（OpenAlex の要旨） | 要旨 | 「F1-scores (97% for classification, 100% for dependency identification)」。rule execution 97,7 % accuracy |
| Wan ら 2025 の RAG の答え | [Wan ら 2025](https://arxiv.org/abs/2510.02634) | 4.2 節 | 5,500 W、7,585 W、5,400 W、3,019 W |
| API を呼ぶ構成は毎回正しい値 | 同上 | 4.2 節 | 「the agent consistently produced the correct 3019 W allowance」 |
| API の構成はエンジンにない規則を検査できない | 同上 | 4.2 節 | 「the pipeline can only check what COMcheck has encoded」 |
| ARCHER の判定の値 | [ARCHER](https://arxiv.org/abs/2607.25566) | 3.1 節 | L = {PASS, FAIL, ALERT, MANUAL_CHECK, NA} |
| union accuracy の式 | 同上 | 3.3 節、式 (3) | 判定を付けた要素の和集合のうち、判定が一致する要素の割合 |
| 規定 10 件 | 同上 | 3.2 節 | 「a dataset of ten regulatory requirements (R1-R10; see Annex F) derived from real Codes of Practice」 |
| 3 体を固定のループで回し、最大 30 回 | 同上 | 3.4 節、Algorithm 1 | MAXITERS = 30、MAXREPLANS = 2 |
| 単発の生成と提案の構成の平均 | 同上 | 4.1 節 | 「raising the overall mean from 0.4681 (Harness 0, blind baseline) to 0.8498」 |
| LLM（大規模言語モデル）が順を決定する構成との差 | 同上 | 4.1 節 | 「Harness 5 improves over the LLM-orchestrated Harness 4 for all four models (by +0.008 to +0.245)」 |
| OSCAL の最新版と公開日 | [OSCAL のリリース](https://github.com/usnistgov/OSCAL/releases)（GitHub API で確認した） | v1.2.3 | published_at 2026-08-07T03:33:33Z |
| Catalog の内容 | [Catalog](https://pages.nist.gov/OSCAL/learn/concepts/layer/control/catalog/) | Control | 要求の文、目標、評価の方法、パラメーター |
| Profile の三つの部分 | [Profile](https://pages.nist.gov/OSCAL/learn/concepts/layer/control/profile/) | Overview | import、merge、modify |
| Assessment Plan の内容 | [Assessment Plan](https://pages.nist.gov/OSCAL/learn/concepts/layer/assessment/assessment-plan/) | Organization | Import SSP、Reviewed Controls、Assessment Subject、Assessment Assets、Task |
| Assessment Results の内容 | [Assessment Results](https://pages.nist.gov/OSCAL/learn/concepts/layer/assessment/assessment-results/) | Results | Reviewed Controls、Observation、Risk、Finding ほか |
| 所見の状態の値 | [JSON の参照](https://pages.nist.gov/OSCAL-Reference/models/v1.2.3/assessment-results/json-reference/) | Objective Status State | satisfied、not-satisfied |
| 所見の対象の型 | 同上 | Finding Target Type | statement-id、objective-id |
| 観察の方法 | 同上 | Observation Method | EXAMINE、INTERVIEW、TEST、UNKNOWN。独自の値も使用できる |
| 作成者の型 | 同上 | Actor Type | tool、assessment-platform、party |
| EVIDENT の設定と結果 | [EVIDENT](https://arxiv.org/abs/2606.15122) | 要旨 | 200 件、確認したバグ 40 件。誤報 160 件の 48.8〜63.8 % を除いた |
| LLM が最終判定をする構成の見逃し | 同上 | 要旨 | 「they miss 27.5-45.0% of the confirmed bugs」 |
| 確認と除去の違い | 同上 | 1 節 | 「filtering out a warning, however, requires ruling out all such executions」 |
| Du ら 2026 の設定と結果 | [Du ら 2026](https://arxiv.org/abs/2601.18844) | 要旨 | 433 件（誤報 328、本物 105）。「eliminate 94-98% of false positives with high recall」 |
| PoLL の $\kappa$ | [PoLL](https://arxiv.org/abs/2404.18796) | 表 1 | PoLL 0.763、0.906、0.867。GPT-4 0.627、0.841、0.830 |
| PoLL の費用 | 同上 | 要旨 | 「does so while being over seven times less expensive」 |
| PoLL は別の系統の 3 モデル | 同上 | 3 節 | Command R、Haiku、GPT-3.5。二値の判定は最大得票 |
| VulTrial の 4 体と結果 | [VulTrial](https://arxiv.org/abs/2505.10961) | 1 節 | 「P-C score=81 vs. 40 and 44, respectively」 |
| 要約役を微調整した構成の値 | 同上 | 表 4 の注記 | Results of ablation study on agent in VulTrial using GPT-4o with moderator agent tuned（Base の P-C 96） |
| 反論する役を外した結果 | 同上 | 4.4 節 | 「Removing the code author agent from VulTrial reduces P-C to 63 and increases P-V to 277.」 |
| コードの対は全 435 対 | 同上 | 1 節 | 「Pair-wise Correct Prediction (P-C) score of 40 (out of a possible 435)」 |
| 議論の回を重ねると下がった | 同上 | 4.3 節 | 「For GPT-4o, increasing the number of rounds actually led to a decrease in overall performance.」 |

## 経緯

- 2026-11-23：docs/waiso-auth/requirements.md、docs/waiso-auth/survey/method.md、docs/waiso/survey/requirement-extraction.md、docs/waiso/survey/standards-integration.md を参照した。docs/translation/survey/review.md の、LLM のレビューの誤った指摘の節を確認した。
- 論文の PDF は curl で取得し、pdftotext で文字にして参照した。環境の Python には PyMuPDF がなかった。
- Eastman ら 2009 と Solihin・Eastman 2015 は、ScienceDirect が HTTP 403 を返し、Semantic Scholar の要旨も出版社が伏せていた。Hjelseth 2016 と Zhang・Ma・Broyd 2022 の要約で参照した。Nawari 2020 の条項の 4 種類も Zhang・Ma・Broyd 2022 で参照したが、分量の最大値のため本文から外した。
- Soliman-Junior ら 2021（Automation in Construction）は、リポジトリーのページが PDF を返さなかった。2 ページの拡張要旨（Soliman Junior・Formoso）の数値を使用した。
- Zhang・El-Gohary 2017 は Semantic Scholar の API、Wu ら 2023 と Iversen・Huang 2025 は OpenAlex の API で要旨を参照した。
- Zhang 2023（ISARC、ChatGPT による規則の変換）は本文を参照したが、数値の結果は先行研究の引用だけで、使用しなかった。Madireddy ら 2025 は精度の数値を示していなかった。Chen ら 2024（Buildings）は MDPI が HTTP 403 を返し、参照できなかった。
- 条項の形式化の割合を測定した Cardiff 大学の研究（2,361 条項）は、記録のページが HTTP 403 を返し、参照できなかった。
- Solibri の規則のテンプレートの一覧は、ヘルプのページが HTTP 403 を返した。Solibri Developer Platform のページで、テンプレートを API で作成することだけを確認したが、分量の最大値のため本文から外した。
- BugLens（適合率 0.10→0.72）は要旨を参照したが、分量の最大値のため本文から外した。
- VulTrial の 81 は微調整なしの GPT-4o、96 と 63 は要約役を微調整した GPT-4o の値である。PDF の表 4 は列が崩れていたので、4.4 節の文の値を使用した。
- 初版は 2 万字を超えたので、最大値の 1.4 万字に収まるよう改訂した。
