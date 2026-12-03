# NASA-STD-7009B の用語

このファイルは、[WAISO-JP の用語集](../glossary.md)の一部である。glossary.md には、次の 5 点を書いた。

- 表のファイル
- 対象の語
- 訳語の選び方
- 列の意味
- バージョン

このファイルの対象、訳語のソース、英語の列の括弧の使い方は、[simulation.md](simulation.md) に書いた。このファイルには、米国航空宇宙局（NASA。National Aeronautics and Space Administration）の NASA-STD-7009B（モデルとシミュレーションの標準）の 3.1（略語）と 3.2（定義）の用語を置く。表の M&S は、models and simulations（モデルとシミュレーション）の略である。NASA-STD-7009B は全文が無料である。定義を読んだ行は、水準を「無料」にした。定義のない criticality の行だけは、水準を「知識」にした。

## 略語と定義

| 英語 | 訳語 | 種類 | 概念の番号 | 根拠 | 水準 | 注記 |
|---|---|---|---|---|---|---|
| abstraction | 抽象化 | 優先 | NASA-STD-7009B 3.2 | 新規。 | 無料 | 現実のシステムの一部を、モデルとシミュレーション（M&S）で表すために簡単にし、絞り、変換する過程を指す。 |
| accepted use | 認められた用途 | 優先 | NASA-STD-7009B 3.2 | 新規。 | 無料 | 用途の評価で、提案した用途に M&S が十分と決まった用途を指す。 |
| accuracy | 精度 | 優先 | NASA-STD-7009B 3.2、FDA-2013-D-1530 Glossary | 新規。解析の分野の語を当てた。 | 無料 | NASA は真の値への近さ、FDA は真の値との差と定義する。precision は「精密さ」と訳し分ける。 |
| actual use | 実際の用途 | 優先 | NASA-STD-7009B 3.2 | 新規。 | 無料 |  |
| aleatory uncertainty | 偶然的不確かさ | 優先 | NASA-STD-7009B 3.2、ASME VVUQ 10.2 目次 図 2.6-1 | 新規。 | 無料 | 系に固有のばらつきによる不確かさを指す。この不確かさを減らすには、系か系の運用を変える必要がある。 |
| analysis（M&S による解析） | 解析 | 優先 | NASA-STD-7009B 3.2、FDA-2013-D-1530 Glossary | 新規。解析の分野の語を当てた。 | 無料 | NASA の定義は、M&S の過程の全体を指す。FDA の定義は、シミュレーションの結果の後処理と解釈を指す。drawing.md の analysis（製品開発の段階）は「分析」で訳す。 |
| artifact | 作成物 | 優先 | NASA-STD-7009B 3.2 | 新規。lifecycle.md の artefact と同じ訳語にした。 | 無料 | プロジェクトのチームが作った全てのもの（要件、コード、試験の結果、記録など）を指す。 |
| assumption | 仮定 | 優先 | NASA-STD-7009B 3.2 | 新規。 | 無料 |  |
| calibration | キャリブレーション | 優先 | NASA-STD-7009B 3.2、FDA-2021-D-0980 VI.B | 新規。 | 無料 | 参照対象との一致が良くなるように、M&S のパラメーターを調整する過程を指す。計測器の校正とは別の概念である。FDA-2021-D-0980 は、キャリブレーションを妥当性確認に含めない。 |
| caveat | 留意事項 | 優先 | NASA-STD-7009B 3.2 | 新規。 | 無料 | 誤った解釈を防ぐ説明か、評価や解釈で考えるべき注意を指す。 |
| computational model | 計算モデル | 優先 | NASA-STD-7009B 3.2、FDA-2013-D-1530 Glossary、FDA-2021-D-0980 IV | 新規。 | 無料 | 数学モデルをコンピューターで数値的に実装したものを指す。NASA は simulation model とも呼ぶ。 |
| conceptual model | 概念モデル | 優先 | NASA-STD-7009B 3.2 | 新規。 | 無料 |  |
| conceptual validation | 概念の妥当性確認 | 優先 | NASA-STD-7009B 3.2 | 新規。 | 無料 |  |
| correlated | 相関した | 優先 | NASA-STD-7009B 3.2 | 新規。 | 無料 |  |
| credibility | 信頼性 | 優先 | NASA-STD-7009B 3.2、FDA-2021-D-0980 IV、ASME V&V 10 と V&V 40 の販売ページの概要 | 新規。 | 無料 | 計算モデルが予測する能力への信頼を指す。JIS Z 8115 の信頼性（reliability）とは別の概念である。同じ文に reliability が出るときは、英語を括弧で添える。 |
| critical decision | 重大な決定 | 優先 | NASA-STD-7009B 3.2 | 新規。 | 無料 |  |
| criticality（M&S の重要性） | 重要性 | 優先 | NASA-STD-7009B 3.2 | 新規。 | 知識 | M&S の評価のしきい値を決める基になる（3.2 の M&S Assessment Thresholds）。 |
| data pedigree | データの来歴 | 優先 | NASA-STD-7009B 3.2 | 新規。 | 無料 |  |
| design of experiments、DoE、experimental design | 実験計画法 | 優先 | NASA-STD-7009B 3.1、3.2 | 新規。統計の分野の語を当てた。 | 無料 |  |
| deterministic | 決定論的 | 優先 | NASA-STD-7009B 3.2 | 新規。 | 無料 |  |
| domain of validation | 妥当性確認の領域 | 優先 | NASA-STD-7009B 3.2、ASME V&V 20 の販売ページの概要 | 新規。 | 無料 |  |
| domain of verification | 検証の領域 | 優先 | NASA-STD-7009B 3.2 | 新規。 | 無料 |  |
| empirical validation | 実証的な妥当性確認 | 優先 | NASA-STD-7009B 3.2 | 新規。 | 無料 |  |
| emulation | エミュレーション | 優先 | NASA-STD-7009B 3.2 | 新規。 | 無料 |  |
| environment of the system | システムの環境 | 優先 | NASA-STD-7009B 3.2 | 新規。lifecycle.md の environment の訳語に合わせた。 | 無料 |  |
| epistemic uncertainty | 認識論的不確かさ | 優先 | NASA-STD-7009B 3.2、ASME VVUQ 10.2 目次 図 2.6-1 | 新規。 | 無料 | 知識の不足による不確かさで、減らせる。 |
| factor of safety、FS | 安全率 | 優先 | NASA-STD-7009B 3.1、3.2 | 新規。構造設計の分野の語を当てた。 | 無料 |  |
| formal training | 正式な教育訓練 | 優先 | NASA-STD-7009B 3.2 | 新規。lifecycle.md の training の訳語に合わせた。 | 無料 |  |
| human safety | 人の安全 | 優先 | NASA-STD-7009B 3.2 | 新規。 | 無料 |  |
| input pedigree | 入力の来歴 | 優先 | NASA-STD-7009B 3.2 | 新規。 | 無料 |  |
| intended use | 意図した用途 | 優先 | NASA-STD-7009B 3.2、ISO/IEC 42005 3.2、ISO/IEC TR 24028 3.22 | 新規。 | 無料 | ISO/IEC 42005 では、AI システムを設計した目的の用途を指す。ISO/IEC TR 24028 は、ISO/IEC Guide 51 の定義を引き、製品かシステムに付けた情報か、一般に理解された使い方に従う使用と定義する。 |
| key input data | 主要な入力データ | 優先 | NASA-STD-7009B 3.2 | 新規。 | 無料 |  |
| M&S assessment thresholds | M&S の評価のしきい値 | 優先 | NASA-STD-7009B 3.2 | 新規。 | 無料 |  |
| M&S capability | M&S の能力 | 優先 | NASA-STD-7009B 3.2 | 新規。 | 無料 |  |
| M&S limits | M&S の限界 | 優先 | NASA-STD-7009B 3.2 | 新規。 | 無料 | M&S は、V&V（検証と妥当性確認）の領域の外でも、この限界の中なら外挿に使える。 |
| M&S risk | M&S のリスク | 優先 | NASA-STD-7009B 3.2 | 新規。 | 無料 |  |
| M&S training | M&S の教育訓練 | 優先 | NASA-STD-7009B 3.2 | 新規。 | 無料 |  |
| M&S uncertainty | M&S の不確かさ | 優先 | NASA-STD-7009B 3.2 | 新規。 | 無料 |  |
| margin | マージン | 優先 | NASA-STD-7009B 3.2 | 新規。システムズエンジニアリングの分野の語を当てた。 | 無料 |  |
| mathematical model | 数学モデル | 優先 | NASA-STD-7009B 3.2、FDA-2013-D-1530 Glossary、FDA-2021-D-0980 IV | 新規。 | 無料 |  |
| metadata | メタデータ | 優先 | NASA-STD-7009B 3.2、ISO/IEC 5259-1 3.23、ISO/PAS 8800 3.2.7 | 新規。 | 無料 | ISO/IEC 5259-1 では、ほかのデータを定義し記述するデータを指す。ISO/PAS 8800 では、データ要素かデータセットについての追加の情報で、通常は訓練に直接は使わないデータを指す。 |
| metrics | メトリクス | 優先 | NASA-STD-7009B 3.2 | 新規。 | 無料 | 性能を測るためのデータを指す。妥当性確認の metric は「指標」と訳す（[simulation.md](simulation.md) の mean metric と area metric の行）。 |
| mission success criteria | ミッション成功基準 | 優先 | NASA-STD-7009B 3.2 | 新規。 | 無料 |  |
| model（M&S のモデル） | モデル | 優先 | NASA-STD-7009B 3.2、FDA-2013-D-1530 Glossary、ISO/IEC 22989 3.1.23 | 新規。documents.md の model と同じ訳語にした。 | 無料 | システム、エンティティー、現象、プロセスの記述か表現を指す。documents.md の model（ISO 29845）は、オブジェクトの理想の形を 3 次元で記述したもので、別の概念である。ISO/IEC 22989 は、システム、エンティティー、現象、プロセス、データの、物理的、数学的、論理的な表現と定義する。 |
| model uncertainty factor、MUF | モデルの不確かさ係数 | 優先 | NASA-STD-7009B 3.1、3.2 | 新規。 | 無料 |  |
| modeling | モデル化 | 優先 | NASA-STD-7009B 3.2 | 新規。 | 無料 |  |
| models and simulations | モデルとシミュレーション | 優先 | NASA-STD-7009B 3.1 | 新規。 | 無料 | 略語は M&S である。訳文では、原文のとおり略語で書く。米国国防総省の Modeling and Simulation Coordination Office（M&SCO）の M&S は、Modeling and Simulation の略である。 |
| numerical errors | 数値誤差 | 優先 | NASA-STD-7009B 3.2 | 新規。 | 無料 |  |
| permissible use | 許された用途 | 優先 | NASA-STD-7009B 3.2 | 新規。 | 無料 |  |
| probabilistic | 確率論的 | 優先 | NASA-STD-7009B 3.2 | 新規。 | 無料 |  |
| proposed use | 提案した用途 | 優先 | NASA-STD-7009B 3.2 | 新規。 | 無料 |  |
| real-world system、RWS | 現実のシステム | 優先 | NASA-STD-7009B 3.1、3.2 | 新規。 | 無料 |  |
| recommended practices（NASA の定義） | 推奨手順 | 優先 | NASA-STD-7009B 3.1、3.2 | 新規。product-data.md の CAx-IF の推奨手順と同じ訳語にした。 | 無料 | 学会の指針、M&S の種類ごとのベストプラクティス、NASA のハンドブックを指す。 |
| referent | 参照対象 | 優先 | NASA-STD-7009B 3.2 | 新規。 | 無料 | シミュレーションの結果と比べるデータ、情報、知識、理論を指す。 |
| regression testing | 回帰テスト | 優先 | NASA-STD-7009B 3.2、ECSS-E-ST-40C Rev.1 3.2.24、ECSS-Q-ST-80C Rev.2 3.2.21、ISO/IEC/IEEE 29119-1 3.64、ISO/IEC/IEEE 29119-2 3.14 | 新規。ソフトウェアの分野の語を当てた。 | 無料 | 統計の回帰分析とは関係がない。 |
| responsible party | 責任者 | 優先 | NASA-STD-7009B 3.2 | 新規。 | 無料 |  |
| results robustness | 結果のロバスト性 | 優先 | NASA-STD-7009B 3.2 | 新規。 | 無料 |  |
| risk | リスク | 優先 | NASA-STD-7009B 3.2、ISO 3864-2 3.11、ISO/IEC 22989 3.5.11、ISO/IEC 42001 3.7、ISO/IEC TR 5469 3.3、3.4、Regulation (EU) 2024/1689 第 3 条 (2)、ISO/IEC/IEEE 12207 3.1.62、ISO/IEC TR 24028 3.31、ISO 21448 3.23、ISO/PAS 8800 3.3.10 | 新規。 | 無料 | ISO 3864-2 では、ISO/IEC Guide 51:2014 の定義を引き、危害の発生確率と危害の重大さの組合せを指す。ISO/IEC 22989、ISO/IEC 42001、ISO/IEC TR 24028 は、ISO 31000 に基づき、不確かさの影響と定義する。ISO/IEC TR 5469 は、機能安全の領域の、危害の発生確率と危害の重大さの組合せ（3.3）と、組織の領域の、不確かさが目的に与える影響（3.4）を定義する。EU の AI 法は、危害の発生確率と危害の重大さの組合せと定義する。ISO 21448 と ISO/PAS 8800 は、ISO 26262-1 の定義を引き、同じ組合せと定義する。 |
| scenario | シナリオ | 優先 | NASA-STD-7009B 3.2 | 新規。 | 無料 |  |
| sensitivity analysis | 感度解析 | 優先 | NASA-STD-7009B 3.2、FDA-2021-D-0980 VI.B | 新規。 | 無料 |  |
| simulation | シミュレーション | 優先 | NASA-STD-7009B 3.2、FDA-2013-D-1530 Glossary | 新規。 | 無料 |  |
| stimulation | スティミュレーション | 優先 | NASA-STD-7009B 3.2 | 新規。 | 無料 | 人工の信号を実際の装置に入れて動かす、シミュレーションの一種を指す。 |
| stochastic | 確率的 | 優先 | NASA-STD-7009B 3.2 | 新規。 | 無料 |  |
| subject matter expert、subject-matter expert、SME | 対象分野の専門家 | 優先 | NASA-STD-7009B 3.1、3.2、ISO/IEC/IEEE 26514 3.1.50 | 新規。subject matter の訳語に合わせた。 | 無料 | 26514 は、subject-matter expert とハイフンを付けて書く。 |
| tailoring | テーラリング | 優先 | NASA-STD-7009B 3.2 | 新規。lifecycle.md の tailored conformance の訳語に合わせた。 | 無料 |  |
| uncertainty | 不確かさ | 優先 | NASA-STD-7009B 3.2、FDA-2013-D-1530 Glossary | HQC001 の目次 附属書 F『シミュレーションの誤差と不確かさの扱い』 | 無料 | NASA は、三つの意味を挙げる。（a）は、真の値との違いの推定量である。（b）は、知識の不完全さやばらつきを広く指す。（c）は、測定量の値のばらつきを表す、負でないパラメーターである。 |
| uncertainty characterization | 不確かさの特徴付け | 優先 | NASA-STD-7009B 3.2 | 新規。 | 無料 |  |
| unit testing | 単体テスト | 優先 | NASA-STD-7009B 3.2 | 新規。ソフトウェアの分野の語を当てた。 | 無料 |  |
| validation（計算モデルの妥当性確認） | 妥当性確認 | 優先 | NASA-STD-7009B 3.2、FDA-2013-D-1530 Glossary、FDA-2021-D-0980 IV | HQC002 の紹介『検証と妥当性確認（Verification & Validation、V&V）』 | 無料 | モデルが現実をどの程度正確に表すかを決める過程を指す。lifecycle.md の validation（ISO/IEC/IEEE 15288）は、システムが意図した用途の要件を満たすことの確認で、対象が違う。 |
| verification（計算モデルの検証） | 検証 | 優先 | NASA-STD-7009B 3.2、FDA-2013-D-1530 Glossary、FDA-2021-D-0980 IV | HQC002 の紹介『検証と妥当性確認（Verification & Validation、V&V）』 | 無料 | 計算モデルが数学モデルとその解を正確に表すことを決める過程を指す（FDA）。lifecycle.md の verification は、指定された要件を満たすことの確認である。 |
| verification and validation、V&V | 検証と妥当性確認 | 優先 | NASA-STD-7009B 3.1、ASME V&V 10、V&V 20、V&V 40 の販売ページの概要 | HQC002 の紹介『検証と妥当性確認（Verification & Validation、V&V）』 | 無料 | 訳文では、原文が略語だけで書く箇所は「V&V」と書く。 |
| verification, validation, and accreditation、VV&A | 検証、妥当性確認と認定 | 優先 | NASA-STD-7009B 3.1 | 新規。 | 無料 |  |
| voluntary consensus standards、VCS | 任意の合意規格 | 優先 | NASA-STD-7009B 3.1、3.2 | 新規。 | 無料 | 米国の行政管理予算局（OMB。Office of Management and Budget）の通達 Circular A-119 が扱う、合意で作る規格を指す。 |
| waiver | 免除 | 優先 | NASA-STD-7009B 3.2 | 新規。 | 無料 | 要求を満たすことから、プログラムかプロジェクトを公式に外す許可を指す。 |

