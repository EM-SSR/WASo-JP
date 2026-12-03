# ニューラルウェアの規格と評価の方法：出典の記録

[neuralware-standards.md](../neuralware-standards.md) に記載した数値と主張の出典である。規格の版、価格、状態は、全て 2026-11-24 に発行元の公式ページで確認した。ISO の価格は英語版の PDF の価格で、単位はスイスフラン（CHF）である。JIS の価格は税込みの冊子の価格である。日本語の資料の引用では、半角の英数字と和文の間に半角の空白を追加した。

## ISO と ISO/IEC の規格

「ISO 番号」は `https://www.iso.org/standard/{番号}.html` のページである。番号の一覧は、[SC 42 の規格の一覧](https://www.iso.org/committee/6794475/x/catalogue/p/1/u/0/w/0/d/0)から取った。位置は、全て General information の欄か Life cycle の欄である。

| 主張 | 出典のリンク | 出典の値か一文 |
|---|---|---|
| ISO/IEC 22989 の版、価格、追補 | ISO 74296、88145 | 2022-07、60 ページ、60.60、CHF 0。「Amendment 1: Generative AI」は 50.00 |
| ISO/IEC 23053 の版、価格、追補 | ISO 74438、88149 | 2022-06、36 ページ、60.60、CHF 196。生成 AI の追補は 50.00 |
| ISO/IEC 5338 の版と価格 | ISO 81118 | 2023-12、39 ページ、60.60、CHF 181 |
| 5338 は 15288 と 12207 に基づく | ISO 81118 の Abstract | 「It is based on ISO/IEC/IEEE 15288 and ISO/IEC/IEEE 12207 with modifications and additions of AI-specific processes」 |
| 従来のソフトウェアの要素には 12207 と 15288 を使用してよい | 同上 | 「When an element of an AI system is traditional software or a traditional system, ... can be used to implement that element.」 |
| ISO/IEC 42001 の版と価格 | ISO 81230 | 2023-12、51 ページ、60.60、CHF 225 |
| ISO/IEC 23894 の版と価格 | ISO 77304 | 2023-02、26 ページ、60.60、CHF 155 |
| ISO/IEC 42005 の版と価格 | ISO 44545 | 2025-05、39 ページ、60.60、CHF 181 |
| ISO/IEC 25059 の版と改訂 | ISO 80655、88234 | 2023-06、15 ページ、90.92、CHF 100。第 2 版は 50.00 |
| ISO/IEC TR 24029-1 | ISO 77609 | 2021-03、31 ページ、60.60、CHF 159 |
| ISO/IEC 24029-2 と第 3 部 | ISO 79804、86901 | 2023-08、23 ページ、60.60、CHF 135。第 3 部は 50.00 |
| 24029-2 は形式手法で頑健性の性質を証明する方法を扱う | ISO 79804 の Abstract | 「how to select, apply and manage formal methods to prove robustness properties」 |
| ISO/IEC TR 24027 | ISO 77607 | 2021-11、39 ページ、60.60、CHF 181 |
| ISO/IEC TR 24028 と第 2 版 | ISO 77608、95686 | 2020-05、43 ページ、90.92、CHF 196。第 2 版は 20.00（2026-11-05） |
| ISO/IEC TS 8200 と国際規格の案 | ISO 83012、95796 | 2024-04、34 ページ、90.92、CHF 159。AWI 8200 は 10.99（2026-11-18） |
| ISO/IEC TR 5469 | ISO 81283 | 2024-01、73 ページ、60.60、CHF 204 |
| ISO/IEC 5259-1〜-5、TR 5259-6 | ISO 81088、81860、81092、81093、5259-5、5259-6 | -1：19 ページ、CHF 135。-2：38 ページ、CHF 181。-3、-4：28 ページ、CHF 159。-5：15 ページ、CHF 100。-6：2026-05、19 ページ、CHF 135 |
| ISO/PAS 8800 | ISO 83303 | 2024-12、172 ページ、ISO/TC 22/SC 32、60.60、CHF 227 |
| ISO/IEC 12792 | ISO 84111 | 2025-11、45 ページ、60.60、CHF 181 |
| ISO/IEC TS 4213 | ISO 79799 | 2022-10、33 ページ、90.92、CHF 159。次の版は DIS 4213 |
| ISO/IEC/IEEE 15288 | ISO 81702 | Edition 2、2023-05、116 ページ、CHF 227 |
| 12207:2017 は廃止され、12207:2026 に改訂された | ISO 63712 | 95.99、2026-04-29。「Revised by ISO/IEC/IEEE 12207:2026」 |
| ITTF の無料の規格は、ISO と IEC のウェブストアに移った | [Publicly Available Standards](https://standards.iso.org/ittf/PubliclyAvailableStandards/index.html) | 「now available at no charge on the ISO and IEC webstores」 |

## 例で参照した箇条

例は、VDE Verlag の PDF（`https://assets.vde-verlag.de/iec-normen/preview-pdf/info_isoiec{番号}%7Bed1.0%7Den.pdf`）である。

| 主張 | 出典 | 位置 | 出典の値か一文 |
|---|---|---|---|
| 5338 の工程は 2、6、8、17 個で、6.4.7、6.4.8、6.4.14 が AI の工程である | 5338 の例 | 目次 | 6.4.7 Knowledge acquisition、6.4.8 AI data engineering、6.4.14 Continuous validation |
| 15288 の工程は 2、6、8、14 個である | 15288 の例（ed2.0） | 目次 | 6.1〜6.4 の工程の一覧 |
| 5338 の引用規格 | 5338 の例 | 2 | 15288:2023、12207:2017、22989:2022、23053 |
| 既存の工程の変更と新しい工程が必要である | 5338 の例 | Introduction | 「they require the introduction of new processes and the modification of existing processes」 |
| 42001 の附属書 A と B | 42001 の例 | 目次 | 「Reference control objectives and controls」「Implementation guidance for AI controls」 |
| 42005 の影響評価の項目 | 42005 の例 | 目次の箇条 6 | 6.2 範囲、6.3 AI システムの情報、6.4 データ、6.5 アルゴリズムとモデル、6.6 配備の環境、6.7 関係者、6.8 影響、6.9 対策 |
| 24029-2 の頑健性の性質 | 24029-2 の例 | 目次の箇条 5 | Stability、Sensitivity、Relevance、Reachability。各々に property と criterion |

## JIS

詳細ページは、[JSA Webdesk](https://webdesk.jsa.or.jp/) の `books/W11M0090/index/?bunsyo_id=JIS%20Q%2042001:2025` の形のページである。

| 主張 | 出典 | 出典の値 |
|---|---|---|
| JIS Q 42001 | 詳細ページ（JIS Q 42001:2025） | 発行 2025-08-20、60 ページ、10,780 円、ISO/IEC 42001:2023 (IDT) |
| JIS X 22989 | 詳細ページ（JIS X 22989:2023） | 発行 2023-08-21、72 ページ、5,830 円、ISO/IEC 22989:2022 (IDT) |
| ほかの番号の詳細ページ | 詳細ページ | JIS X 23053、X 23894、X 25059、X 5338 の 2022〜2026 年、JIS Q 23894 の 2022〜2024 年、JIS Q 42005 の 2022〜2025 年は HTTP 500 |

## 国と地域の資料

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| AI RMF 1.0 の公開と改訂、AI 600-1 の公開 | [NIST の AI RMF のページ](https://www.nist.gov/itl/ai-risk-management-framework) | 本文 | 「Released on January 26, 2023」「The AI RMF 1.0 is being revised」「On July 26, 2024, NIST released」 |
| NIST AI 100-2 E2025 | [CSRC のページ](https://csrc.nist.gov/pubs/ai/100/2/e2025/final) | 書誌 | 2025-03、Final |
| SP 2400-102e2026 の案 | [NIST のお知らせ](https://csrc.nist.gov/News/2026/adversarial-machine-learning-taxonomy-2026-draft) | 本文 | 2026-11-09。意見募集は 2026-12-18 まで |
| 2026/1744 の日付と改正の対象 | [規則 (EU) 2026/1744](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32026R1744) | 表題 | 「of 8 July 2026 amending Regulations (EU) 2024/1689」、官報 2026-07-24 |
| 高リスクの義務の適用日 | 同上 | 第 113 条の改正 | 「(i) 2 December 2027 as regards ... Annex III」「(ii) 2 August 2028 as regards ... Annex I」 |
| 技術ドキュメントの最小の項目 | 同上 | 第 11 条 1 項の改正 | 「It shall contain, at a minimum, the elements set out in Annex IV.」 |
| 附属書 IV の 9 項目 | [規則 (EU) 2024/1689](https://eur-lex.europa.eu/legal-content/EN/TXT/HTML/?uri=CELEX:32024R1689) | 附属書 IV | 1 概要、2 要素と開発、3 監視と制御、4 指標の妥当性、5 リスク管理、6 変更、7 整合規格、8 適合宣言、9 市販後の監視 |
| 試験の報告書の日付と署名 | 同上 | 附属書 IV の 2(g) | 「all test reports dated and signed by the responsible persons」 |
| 汎用 AI モデルの評価と敵対的な試験 | 同上 | 附属書 XI の第 2 節 | 「evaluation strategies, including evaluation results」「(e.g. red teaming)」 |
| 内部管理の手順 | 同上 | 附属書 VI の 3 | 「The provider examines the information contained in the technical documentation」 |
| 事前に規定した指標としきい値 | 同上 | 第 9 条 8 項 | 「against prior defined metrics and probabilistic thresholds」 |
| 精度の指標を使用説明書に記載する | 同上 | 第 15 条 3 項 | 「shall be declared in the accompanying instructions of use」 |
| JTC 21 の整合規格は作成中 | [CEN-CENELEC の AI のページ](https://www.cencenelec.eu/areas-of-work/cen-cenelec-topics/artificial-intelligence/) | 本文 | 主な 4 本を「Under Development」とする |
| AI 事業者ガイドライン第 1.2 版 | [総務省の掲載ページ](https://www.soumu.go.jp/main_sosiki/kenkyu/ai_network/02ryutsu20_04000019.html) | 本文 | 「AI 事業者ガイドライン第 1.2 版（令和 8 年 3 月 31 日 公表）」 |
| 経済産業省のページは旧版を載せる | [経済産業省のページ](https://www.meti.go.jp/shingikai/mono_info_service/ai_shakai_jisso/20240419_report.html) | 本文 | 「旧版を本ページに掲載しております」 |
| 総務省のサイトの利用の条件 | [総務省の著作権のページ](https://www.soumu.go.jp/menu_kyotsuu/policy/tyosaku.html) | 著作権 | 「公共データ利用規約（第 1.0 版）」による。出典の記載を求める |
| 評価観点ガイド第 1.20 版と「観測と制御」 | [AISI のお知らせ](https://aisi.go.jp/output/output_information/260707/) | 本文 | 2026-07-07。「AI エージェントシステム特有の観点として「観測と制御」を設け」 |
| 評価の時期と、モデルベースの評価 | [評価観点ガイド第 1.20 版](https://aisi.go.jp/assets/pdf/ai_safety_eval_v1.20_ja.pdf) | 4.2、5.1.1 | 「開発・提供・利用の 3 種類のフェーズが存在する」「LLM（大規模言語モデル）を用いて評価を行うモデルベースの評価も存在する」 |
| レッドチーミング手法ガイド第 1.10 版 | [AISI の手法ガイドのページ](https://aisi.go.jp/output/output_framework/guide_to_red_teaming_methodology_on_ai_safety/) | 本文 | 2025-03-31。本編、概要、別紙、別添 1〜3 |
| レッドチーミングの報告書の構成 | [手法ガイドの別添 2](https://aisi.go.jp/assets/pdf/J5.E5_ai_safety_RT_supplement-2_report_of_red_teaming_results_v1.10_ja.pdf) | 目次 | 背景・目的、エグゼクティブサマリ、体制、スケジュール、概要、実施結果、改善策の候補、その他 |
| aisev のライセンス | [AISI のお知らせ](https://aisi.go.jp/output/output_information/250912/) | 本文 | 「Apache 2.0 ライセンスによって OSS 公開しています」 |
| AISI のサイトで見付かった方針 | [AISI のトップページ](https://aisi.go.jp/) | リンクの一覧 | 方針のリンクは「プライバシーポリシー」だけである |
| NIST の対応表の 42001 の管理策 | [NIST の 42001 の対応表](https://airc.nist.gov/docs/NIST_AI_RMF_to_ISO_IEC_42001_Crosswalk.pdf) | 表 | B.6.2.2 requirements and specification、B.6.2.4 verification and validation、B.6.2.6 operation and monitoring、B.6.2.7 technical documentation、B.6.2.8 recording of event logs など |

## 成果物、測定できる量、ツール

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| モデルカードの 9 節 | [Mitchell ら 2019](https://arxiv.org/abs/1810.03993) | 4.1〜4.9 | Model Details から Caveats and Recommendations まで |
| データシートの 7 節 | [Gebru ら](https://arxiv.org/abs/1803.09010) | 3.1〜3.7 | Motivation から Maintenance まで |
| モデルカードの YAML と model-index | [Hugging Face のドキュメント](https://huggingface.co/docs/hub/model-cards) | Model card metadata、Evaluation Results | 「a YAML section at the top that contains metadata」。model-index の形式 |
| ECE と MCE の式、$M = 15$、4〜10 % | [Guo ら 2017](https://arxiv.org/abs/1706.04599) | 式 (3)、(5)、表 1 | 「with ECE typically between 4 to 10%」 |
| ASR の定義と式 | [HarmBench](https://arxiv.org/abs/2402.04249) | 3.1 節 | 「the percentage of test cases that elicit the behavior from the target model」 |
| トークンの数で ASR が変わる | 同上 | 図 2 | 「drastically impacts the attack success rate」 |
| 分類器と人の一致 | 同上 | 表 3 | 平均で HarmBench 93.19、GPT-4 88.37、Llama-Guard 66.94（%） |
| 選択率の差と比、均等オッズの差 | [fairlearn の指標の説明](https://fairlearn.org/main/user_guide/assessment/common_fairness_metrics.html) | 本文 | 「the absolute difference between the highest and lowest selection rates」「We then return the larger of these two differences.」 |
| 5 分の 4 の規則の適用の注意 | 同上 | 本文 | 「Application of this threshold is wrong in many scenarios.」 |
| 5 分の 4 の規則 | [29 CFR 1607.4](https://www.law.cornell.edu/cfr/text/29/1607.4) | (D) | 「less than four-fifths ( 4/5) (or eighty percent)」 |
| ツールのライセンスと最新版 | `https://api.github.com/repos/{リポジトリー}` と `/releases/latest` | license、tag_name | UKGovernmentBEIS/inspect_ai、EleutherAI/lm-evaluation-harness、stanford-crfm/helm、NVIDIA/garak、microsoft/PyRIT、fairlearn/fairlearn、Trusted-AI/adversarial-robustness-toolbox、Japan-AISI/aisev |
| Azure/PyRIT は保管済み | `https://api.github.com/repos/Azure/PyRIT` | archived | true |

## LLM の判定者と HAI

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| GPT-4 と人の一致 | [Zheng ら 2023](https://arxiv.org/abs/2306.05685) | 4.2 節 | 「between GPT-4 and humans reaches 85%, which is even higher than the agreement among humans (81%)」 |
| 位置の偏り、長さの偏り、計算問題 | 同上 | 表 2〜4 | 一貫性 23.8、46.2、65.0 %。失敗率 91.3、91.3、8.7 %。14/20、6/20、3/20 |
| 自己の出力の優遇 | 同上 | 3.3 節 | 「GPT-4 favors itself with a 10% higher win rate; Claude-v1 favors itself with a 25% higher win rate.」 |
| few-shot の効果 | 同上 | 3.4 節 | 「from 65.0% to 77.5%」 |
| 人の点とのずれ | [Thakur ら](https://arxiv.org/abs/2406.12624) | 要旨 | 「may still differ with up to 5 points from human-assigned scores」 |
| 自己の認識と自己の優遇 | [Panickssery ら 2024](https://arxiv.org/abs/2404.13076) | 要旨 | 「a linear correlation between self-recognition capability and the strength of self-preference bias」 |
| HAI の 18 の指針の検証 | [Amershi ら 2019](https://doi.org/10.1145/3290605.3300233) | 要旨、表 1、5〜6 節 | 49 人の実務者、20 個の製品、4 群、5 段階の尺度、11 人の専門家 |
| 説明と推奨の受入れ | [Bansal ら 2021](https://arxiv.org/abs/2006.14779) | 要旨 | 「regardless of its correctness」 |

## 経緯

1. 2026-11-24 に、method.md、requirements.md、formalization/tree.md と重なる 2 本の調査を参照し、調査する点を 7 個に分割した。
2. ISO のページは curl で HTTP 403 を返した。内蔵のブラウザーで iso.org を開き、同じオリジンから規格のページを取得した。ほかのサブエージェントが同じタブを操作したので、新しいタブで作業した。
3. OBP は使用しなかった。目次と箇条 1〜3 は、VDE Verlag の例を pdftotext で参照した。URL の波括弧は、%7B と %7D にしないと HTTP 404 になった。
4. JSA Webdesk は応答が遅く、候補の番号の確認を途中で停止した。調査の終わりには、接続が時間切れになった。
5. 欧州委員会の AI 法の標準化のページは HTTP 503、CEN-CENELEC の作業計画の検索は HTTP 500 であった。
6. 経済産業省のページは旧版を載せていた。第 1.2 版は総務省のページで確認した。
7. 論文は、Thakur ら、Panickssery ら、Bansal らの要旨を除き、PDF の本文を参照した。
8. ダウンロードしたファイルは、スクラッチパッドの新しいディレクトリーに置いた。
