# 自動車の安全と AI の用語

このファイルは、[WAISO-JP の用語集](../../glossary.md)の一部である。Neuralware の表に共通する決め方は、[rules.md](rules.md) に書いた。

## このファイルの対象

対象は、ISO/PAS 8800（自動車の安全と AI）の箇条 3 の、次の 5 節の用語である。

- 3.1（AI の一般の定義）
- 3.2（データの定義）
- 3.3（安全の一般の定義）
- 3.4（安全の根本原因、誤り、故障の定義）
- 3.5（そのほかの定義）

3.1.2〜3.1.14 の行は、バージョン 5 では [safety.md](safety.md) にあり、バージョン 6 でこのファイルに移した。3.1.1 の AI component は、[concepts.md](concepts.md) の行に入れた。3.3.7 の misuse は、ISO 21448 の 3.17 と同じ概念なので、safety.md の行に入れた。

用語集のほかのファイルにある用語は、このファイルに足していない。次のファイルの行には、「概念の番号」の列に、ISO/PAS 8800 の箇条を足した。定義が違うときは、その行の注記に ISO/PAS 8800 の定義を書いた。

- [concepts.md](concepts.md)：artificial intelligence system、AI system
- [trustworthiness.md](trustworthiness.md)：bias（扱いの系統的な違い）
- [ml.md](ml.md)：hyperparameter、machine learning、machine learning algorithm、machine learning model、trained model、training（機械学習の訓練）
- [data.md](data.md)：ground truth、training dataset
- [safety.md](safety.md)：AI technology、functional insufficiency、insufficiency of specification
- [simulation-nasa.md](../simulation-nasa.md)：metadata、risk
- [design/color-symbols.md](../design/color-symbols.md)：hazard（危害の潜在的な源）
- [lifecycle.md](../lifecycle.md)：work product、validation、verification
- [software/process.md](../software/process.md)：component（システムを構成する部分）
- [software/testing.md](../software/testing.md)：testing（ソフトウェアのテスト）

ISO/PAS 8800 は、machine learning を ML と略した形で、ML algorithm、ML model、ML model training、trained ML model を定義する。この 4 語は、ml.md の略さない英語の行で訳す。

英語の列に括弧を付けた語は、次の 5 語である。どれも、括弧がないと、terms.py が既にある規格の訳文に外れを出す語である。外れの多くは、訳文がその語を別の意味に使った箇所である。例えば、item は、製品データの規格の訳文では、geometric_representation_item などの STEP のエンティティー名に出る。ISO/IEC/IEEE の規格の訳文では、「項目」などの別の意味で使われる。

- assurance（正当な確信の根拠）
- claim（真か偽の言明）
- element（車両のシステムの構成要素）
- item（車両レベルの機能を実装するシステム）
- on-board（車両のシステムの中）

## ISO/PAS 8800 の 3.1（AI の一般の定義）

| 英語 | 訳語 | 種類 | 概念の番号 | 根拠 | 水準 | 注記 |
|---|---|---|---|---|---|---|
| AI controllability | AI の制御可能性 | 優先 | ISO/PAS 8800 3.1.2 | 新規。trustworthiness.md の controllability の訳語に合わせた。 | 無料 | 危害を防ぐために、外部のエージェントが、AI 要素、その出力、AI の出力が影響する対象の振る舞いを制御する能力を指す。 |
| AI element | AI 要素 | 優先 | ISO/PAS 8800 3.1.3 | 新規。 | 無料 | AI コンポーネントか AI システムを指す。 |
| AI explainability | AI の説明可能性 | 優先 | ISO/PAS 8800 3.1.4 | 新規。trustworthiness.md の explainability の訳語に合わせた。 | 無料 | AI システムの出力に影響した重要な要因を、人が理解できる形で示せる、AI システムの性質を指す。 |
| AI generalization | AI の汎化 | 優先 | ISO/PAS 8800 3.1.5 | 新規。ml.md の generalization の訳語に合わせた。 | 無料 | 推論のときに、見たことのないデータに適応し、良いパフォーマンスを出す、AI モデルの能力を指す。 |
| AI method | AI の手法 | 優先 | ISO/PAS 8800 3.1.6 | 新規。 | 無料 | AI モデルの種類を指す。 |
| AI model | AI モデル | 優先 | ISO/PAS 8800 3.1.7、ISO/IEC TR 5469 3.16 | AI 事業者ガイドライン（第 1.2 版）の第 1 部の『AI モデル（ML モデル）』 | 無料 | 入力データか情報に基づき、推論か予測を生成するための、論理演算か算術演算かその組合せを含む構成物を指す。ISO/IEC TR 5469 は、ISO/IEC 22989 の model の定義に AI を足し、システム、エンティティー、現象、プロセス、データの、物理的、数学的、論理的な表現と定義する。 |
| AI model validation | AI モデルの妥当性確認 | 優先 | ISO/PAS 8800 3.1.8 | 新規。lifecycle.md の validation の訳語に合わせた。 | 無料 | テストで、候補の AI モデルのパフォーマンスを評価することを指す。 |
| AI post-processing | AI の後処理 | 優先 | ISO/PAS 8800 3.1.9 | 新規。 | 無料 | AI モデルの生の出力を、文脈により合った使いやすい形に対応付けるために、出力に適用する処理を指す。 |
| AI predictability | AI の予測可能性 | 優先 | ISO/PAS 8800 3.1.10 | 新規。trustworthiness.md の predictability の訳語に合わせた。 | 無料 | 信頼できる予測を出す、AI システムの能力を指す。 |
| AI pre-processing | AI の前処理 | 優先 | ISO/PAS 8800 3.1.11 | 新規。 | 無料 | AI モデルの入力に適用する処理を指す。 |
| AI reliability | AI の信頼性 | 優先 | ISO/PAS 8800 3.1.12 | 新規。trustworthiness.md の reliability の訳語に合わせた。 | 無料 | 指定した条件と期間で、AI の誤りなしに AI のタスクを行う、AI 要素の能力を指す。 |
| AI resilience | AI のレジリエンス | 優先 | ISO/PAS 8800 3.1.13 | 新規。trustworthiness.md の resilience の訳語に合わせた。 | 無料 | AI の誤りが起きた後に回復し、AI のタスクを続ける、AI 要素の能力を指す。 |
| AI robustness | AI のロバスト性 | 優先 | ISO/PAS 8800 3.1.14 | 新規。trustworthiness.md の robustness の訳語に合わせた。 | 無料 | 意味の上では重要でないが、合理的に予期される入力の変化があるときに、受け入れられるパフォーマンスの水準を保つ能力を指す。 |
| AI safety | AI の安全 | 優先 | ISO/PAS 8800 3.1.15 | 新規。safety.md の safety の訳語に合わせた。 | 無料 | フォールトと機能の不足による AI の誤りが原因の、不合理なリスクがないことを指す。注記 1 のとおり、この定義は ISO/PAS 8800 の中だけで使う。 |
| AI safety requirement | AI の安全要件 | 優先 | ISO/PAS 8800 3.1.16 | 新規。safety requirement の訳語に合わせた。 | 無料 | AI 要素の安全要件を指す。 |
| AI task | AI のタスク | 優先 | ISO/PAS 8800 3.1.18 | 新規。lifecycle.md の task の訳語に合わせた。 | 無料 | 特定の目標を達成するために、AI 要素に求める動作を指す。例は、分類、回帰、ランキング、クラスタリング、次元削減である。 |
| AI testing | AI のテスト | 優先 | ISO/PAS 8800 3.1.20 | 新規。 | 無料 | 現場で期待するパフォーマンスと汎化の能力を推定するために、AI システムか AI モデルをテストすることを指す。AI のテストデータセットを使う。 |
| AI system safety validation | AI システムの安全の妥当性確認 | 優先 | ISO/PAS 8800 3.1.21 | 新規。lifecycle.md の validation の訳語に合わせた。 | 無料 | AI システムに割り当てた AI の安全要件を満たすことの確認を指す。注記 1 のとおり、ISO/PAS 8800 は、要件を満たすことの確認の意味で validation の語を使う。ほかの規格の validation は、要件が意図した用途に合うことの確認を指す。 |
| control element | 制御要素 | 優先 | ISO/PAS 8800 3.1.23 | 新規。 | 無料 | AI 要素による AI のタスクの実行と、更新などの AI 要素に関わる操作を制御する要素を指す。AI でない要素も制御できる。 |
| data pre-processing | データの前処理 | 優先 | ISO/PAS 8800 3.1.24 | 新規。AI pre-processing の訳語に合わせた。 | 無料 | 生のデータを、AI モデルを作る入力に使えるように変換する、AI のワークフローの部分を指す。様式の変更、外れ値と重複の除去、データセットの完全さの確保を含む。 |
| encompassing system | 包含システム | 優先 | ISO/PAS 8800 3.1.25 | 新規。 | 無料 | AI システムを含むアイテムを指す。 |
| input space | 入力空間 | 優先 | ISO/PAS 8800 3.1.28 | 新規。 | 無料 | 取り得る入力の値の集合を指す。意味のレベルの入力空間か、構文のレベルの入力空間で指定する。 |
| safety-related AI element | 安全関連の AI 要素 | 優先 | ISO/PAS 8800 3.1.33 | 新規。AI element の訳語に合わせた。 | 無料 | AI システムに割り当てた AI の安全要件の達成に寄与するか、その違反に寄与し得る、AI 要素を指す。 |
| semantic input space | 意味のレベルの入力空間 | 優先 | ISO/PAS 8800 3.1.34 | 新規。 | 無料 | 意味のレベルで、取り得る入力の値の集合を指す。例えば、カメラのセンサーで得る入力は、色、向き、劣化の違う車線の標示を含む道路の画像として記述できる。 |
| semantic output space | 意味のレベルの出力空間 | 優先 | ISO/PAS 8800 3.1.35 | 新規。 | 無料 | 意味のレベルで、取り得る出力の値の集合を指す。 |
| syntactic input space | 構文のレベルの入力空間 | 優先 | ISO/PAS 8800 3.1.36 | 新規。 | 無料 | 構文のレベルで、取り得る入力の値の集合を指す。例えば、カメラのセンサーで得る入力は、整数の RGB 画像の配列として記述できる。 |
| syntactic output space | 構文のレベルの出力空間 | 優先 | ISO/PAS 8800 3.1.37 | 新規。 | 無料 | 構文のレベルで、取り得る出力の値の集合を指す。 |

## ISO/PAS 8800 の 3.2（データの定義）

| 英語 | 訳語 | 種類 | 概念の番号 | 根拠 | 水準 | 注記 |
|---|---|---|---|---|---|---|
| AI test dataset | AI のテストデータセット | 優先 | ISO/PAS 8800 3.2.1 | 新規。data.md の test data の訳語に合わせた。 | 無料 | AI モデルか AI システムのパフォーマンスと汎化の能力を推定するのに使うデータセットを指す。 |
| AI validation dataset | AI の検証データセット | 優先 | ISO/PAS 8800 3.2.2 | 新規。data.md の validation data の訳語「検証データ」に合わせた。 | 無料 | 候補の AI モデルのパフォーマンスを比べるのに使うデータセットを指す。 |
| dataset insufficiency | データセットの不足 | 優先 | ISO/PAS 8800 3.2.3 | 新規。 | 無料 | 検討するデータの安全の性質についての、データセットの不足を指す。データの完全性の誤りと、データの分布の誤りを含む。 |
| field monitoring dataset | フィールド監視のデータセット | 優先 | ISO/PAS 8800 3.2.4 | 新規。 | 無料 | AI システムのリリースの後、製品の運用中に集め、AI システムのパフォーマンスのフィールド監視に使うデータセットを指す。 |
| hybrid dataset | ハイブリッドデータセット | 優先 | ISO/PAS 8800 3.2.5 | 新規。 | 無料 | 実世界のデータ要素と、合成のデータ要素の両方から成るデータセットを指す。 |
| in distribution data | 分布内データ | 優先 | ISO/PAS 8800 3.2.6 | 新規。 | 無料 | AI のタスクに関係する特徴が、訓練データセットに含まれ、十分に表されているデータを指す。分布内の入力でも、AI モデルの出力が正しいとは限らない。 |
| out of distribution data | 分布外データ | 優先 | ISO/PAS 8800 3.2.8 | 新規。 | 無料 | AI のタスクに関係する特徴が、訓練データセットにないか、十分に表されていないデータを指す。AI の誤りにつながり得る。略語は OOD である。 |
| real-world dataset | 実世界のデータセット | 優先 | ISO/PAS 8800 3.2.9 | 新規。 | 無料 | 実世界の取得で作ったデータ要素から成るデータセットを指す。 |
| safety-related KPI | 安全関連の KPI | 優先 | ISO/PAS 8800 3.2.10 | 新規。 | 無料 | AI の安全の達成に関係する、重要業績評価指標（KPI。key performance indicator）を指す。 |
| synthetic dataset | 合成データセット | 優先 | ISO/PAS 8800 3.2.11 | 新規。 | 無料 | 人工的に作ったデータ要素から成るデータセットを指す。 |

## ISO/PAS 8800 の 3.3（安全の一般の定義）

| 英語 | 訳語 | 種類 | 概念の番号 | 根拠 | 水準 | 注記 |
|---|---|---|---|---|---|---|
| assurance（正当な確信の根拠） | 保証 | 優先 | ISO/PAS 8800 3.3.1 | 新規。JIS X 0134-1 の訳語に合わせた。 | 無料 | 主張を達成したか、達成するという、正当な確信の根拠を指す。ISO/IEC/IEEE 15026-1 の定義を引く。 |
| assurance argument | 保証の論証 | 優先 | ISO/PAS 8800 3.3.2 | 新規。assurance の訳語に合わせた。 | 無料 | 最上位の主張か主張の集合を満たすという論点を支える、筋道の通った監査できる作成物を指す。体系的な論証、その証拠、主張を支える明示した仮定を含む。 |
| claim（真か偽の言明） | 主張 | 優先 | ISO/PAS 8800 3.3.3 | 新規。JIS X 0134-1 の訳語に合わせた。 | 無料 | 曖昧さなく定義した性質の値の限界と、その値の不確かさの限界について、主張を適用する期間の真か偽を述べる言明を指す。 |
| undesired safety-related behaviour at the vehicle level | 車両レベルの望ましくない安全関連の振る舞い | 優先 | ISO/PAS 8800 3.3.4 | 新規。 | 無料 | ハザードを招き得る、危険な振る舞い、合理的に予見可能な間接の誤使用（RFIM）の防止の問題、誤作動の振る舞いを指す。 |
| influencing factor | 影響要因 | 優先 | ISO/PAS 8800 3.3.6 | 新規。 | 無料 | 安全関連の性質の達成か、その欠如に寄与する要因を指す。 |
| reasonably foreseeable indirect misuse | 合理的に予見可能な間接の誤使用 | 優先 | ISO/PAS 8800 3.3.8 | 新規。safety.md で insufficiency of specification の注記に使った語に合わせた。 | 無料 | 合理的に予見可能な誤使用のうち、危険な振る舞いの制御可能性を下げるか、起きた事故の重大さを高めるか、その両方につながるものを指す。略語は RFIM である。 |
| RFIM prevention issue | RFIM の防止の問題 | 優先 | ISO/PAS 8800 3.3.9 | 新規。 | 無料 | 合理的に予見可能な間接の誤使用を、防ぐことも、検知して緩和することもできないことを指す。 |
| AI safety measure | AI の安全対策 | 優先 | ISO/PAS 8800 3.3.11 | 新規。 | 無料 | AI の誤りを回避、検知、制御するか、その有害な影響を緩和する、活動か技術の解決策を指す。アーキテクチャーの対策を含む。 |
| safety validation | 安全の妥当性確認 | 優先 | ISO/PAS 8800 3.3.12 | 新規。lifecycle.md の validation の訳語に合わせた。 | 無料 | 検査とテストに基づき、安全目標が適切で、十分なインテグリティーの水準で達成されたことを保証することを指す。 |
| safety-related property | 安全関連の性質 | 優先 | ISO/PAS 8800 3.3.13 | 新規。 | 無料 | 安全に影響する性質を指す。 |
| safety requirement | 安全要件 | 優先 | ISO/PAS 8800 3.3.14 | 新規。lifecycle.md の requirement の訳語「要件」に合わせた。 | 無料 | 安全に関係する要件を指す。例は、SOTIF の要件、機能安全の要件、技術的安全要件である。 |

## ISO/PAS 8800 の 3.4（安全の根本原因、誤り、故障の定義）

| 英語 | 訳語 | 種類 | 概念の番号 | 根拠 | 水準 | 注記 |
|---|---|---|---|---|---|---|
| AI error | AI の誤り | 優先 | ISO/PAS 8800 3.4.1 | 新規。AI reliability などの行の注記の語に合わせた。 | 無料 | AI 要素の値か条件について、計算、観測、測定で得たものと、真のもの、指定したもの、理論的に正しいものとの間の、一つ以上の食い違いを指す。 |
| AI triggering condition | AI のトリガー条件 | 優先 | ISO/PAS 8800 3.4.2 | 新規。safety.md の triggering condition の訳語に合わせた。 | 無料 | シナリオの特定の条件のうち、後の AI の誤りのきっかけになるものを指す。機能の不足とフォールトは、AI のトリガー条件で作動し、AI の誤りを起こす。 |
| contributing AI error | 寄与する AI の誤り | 優先 | ISO/PAS 8800 3.4.3 | 新規。 | 無料 | それだけで、かほかの AI の誤りと合わさって、AI システムに割り当てた AI の安全要件の違反につながり得る AI の誤りを指す。 |
| AI error rate | AI の誤り率 | 優先 | ISO/PAS 8800 3.4.4 | 新規。 | 無料 | AI の誤りの発生の確率密度を、測定の時点まで AI の誤りが起きない確率で割った値を指す。単位は、1 時間当たりの誤りの数、1 km 当たりの誤りの数などである。 |
| output insufficiency | 出力の不足 | 優先 | ISO/PAS 8800 3.4.7 | 新規。safety.md の functional insufficiency の訳語に合わせた。 | 無料 | トリガー条件が要素の機能の不足を作動させた結果の、要素の誤った出力を指す。危険な振る舞いか、RFIM の防止の問題か、その両方に寄与する。 |
| safety-related AI error | 安全関連の AI の誤り | 優先 | ISO/PAS 8800 3.4.8 | 新規。 | 無料 | 安全関連の AI 要素の AI の誤りを指す。 |
| safety-related fault | 安全関連のフォールト | 優先 | ISO/PAS 8800 3.4.9 | 新規。ISO 26262 の分野で使う語を当てた。 | 無料 | 安全関連の AI 要素のフォールトを指す。 |
| systematic error | 決定論的原因の誤り | 優先 | ISO/PAS 8800 3.4.10 | 新規。safety.md の systematic failure の訳語「決定論的原因故障」に合わせた。 | 無料 | 決定論的原因のフォールトによる誤りを指す。 |

## ISO/PAS 8800 の 3.5（そのほかの定義）

| 英語 | 訳語 | 種類 | 概念の番号 | 根拠 | 水準 | 注記 |
|---|---|---|---|---|---|---|
| architectural measure | アーキテクチャーの対策 | 優先 | ISO/PAS 8800 3.5.1 | 新規。lifecycle.md の architecture の訳語に合わせた。 | 無料 | AI のタスクを安全に実行する能力を保つか、AI の誤りのときに専用の運用モードを達成するか保つために、AI 要素が実装する技術の解決策を指す。AI の誤りを検知して緩和するか、許容する。 |
| development measure | 開発の対策 | 優先 | ISO/PAS 8800 3.5.3 | 新規。 | 無料 | AI システムか AI コンポーネントの開発のための、適切なプロセスのステップ（活動）を指す。AI の安全要件を満たすか、AI の性質を高めるのに役立つ。 |
| element（車両のシステムの構成要素） | 要素 | 優先 | ISO/PAS 8800 3.5.4 | 新規。 | 無料 | システム、コンポーネント（システム、ハードウェア、ソフトウェア）、ハードウェア部品、ソフトウェアユニットを指す。ISO 26262-1 の定義に、コンポーネントの例としてシステムを足した。 |
| item（車両レベルの機能を実装するシステム） | アイテム | 優先 | ISO/PAS 8800 3.5.5 | 新規。ISO 26262 の分野で使う語を当てた。 | 無料 | ISO 26262 を適用する、車両レベルの機能か機能の一部を実装する、システムかシステムの組合せを指す。 |
| off-board | 車外 | 優先 | ISO/PAS 8800 3.5.6 | 新規。 | 無料 | あるタスクが、車両のシステムの外にあることを示す性質を指す。 |
| on-board（車両のシステムの中） | 車載 | 優先 | ISO/PAS 8800 3.5.7 | 新規。 | 無料 | あるタスクが、車両のシステムの中にあることを示す性質を指す。 |
