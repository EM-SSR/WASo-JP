# 人間による監視とエージェントの相互監視（調査の指示）

## 担当する要件

このトピックでは、全体の指示書（docs/society/prompts/surveyor.md）にある「スキルの要件」から、次の三つの項目を調査する。

- **オーケストレーションの担当**
  - 作業のオーケストレーションは人間が行う。この前提で、判断を人間と大規模言語モデル（LLM）でどう分担するかを調査する。
- **監視の分担**
  - 人間は、管理用のグラフィカルユーザーインターフェース（管理 GUI）で全体を監視する。監視する人間の負担と見逃しを調査する。
  - LLM も互いに監視する。監視する LLM が誤りを検出できる範囲と、監視する側とされる側が共謀する危険を調査する。
  - 依頼には「管理 UI 越しに「部下からも監視される」状態をオーケストレーターに強要する」という文がある。指示を受ける側が指示を出力する側を監視する仕組みについて、先例を調査する。管理 GUI を通して、指示を出力する側に、監視される状態を強制する方法も調査する。
- **校正者**
  - サブエージェントは、自分で起動したサブエージェントに、自分の記載した文章を校正させる。目的は、書き手を WASo-JP の基準からそらさないことである。調査するのは、書き手が校正者を起動する場合に、校正者の独立性を保つ条件である。
  - 校正者は、少しでもずれがあれば容赦なく指摘し、違反を全て挙げる。この方針で出る誤検出の量と、誤検出を確認する手間を調査する。誤検出は、実際には正しいのに、監視する側が誤りとして指摘した箇所である。
  - 差し戻した文章は、新しく起動した校正者が校正する。校正者に提供するのは、ルールとコンテクストの二つである。校正者を毎回新しく起動することと、提供する内容をこの二つに絞ることが、指摘の質にどう効くかを調査する。
  - トークンの消費が増えることは受け入れる。監視を増やしたとき、コストと見つかる誤りの数がどう変わるかを調査する。
  - 次の二つは、既存の調査で扱った。参照する節は、「既存の調査で扱ったもの」の表にある。
    - 校正者が返す違反の一覧の形
    - 修正の方法を考えて修正するのは書き手である、という分担

## 調査する論点

この節の「誤り」は、監視する側が検出するべきものを指す。校正者にとっての誤りは、WASo-JP のルールの違反である。監視の成績は、次の二つの値で表す。

- 再現率：実際にある誤りのうち、監視する側が検出した誤りの割合
- 精度：監視する側の指摘のうち、実際にある誤りを指した指摘の割合

各問いの名前は太字で示す。手掛かりの節は、この名前で資料を分類する。論点は次のとおりである。

- **人間と機械の判断の分担の方法**：オーケストレーションを人間が行う前提で、人間が受け持つ判断と LLM に任せる判断を、どう分担するか。
  - 監督制御（supervisory control）では、人間は次の三つを受け持つ。
    - 機械に目標を与える。
    - 機械の動きを監視する。
    - 必要なときに介入する。
  - 監督制御の研究は、人間の仕事を上の三つよりどう細かく分割しているか。その分割の方法は、管理 GUI での人間の操作にどう対応するか。
  - 自動化レベル（仕事のどこまでを機械に任せるかの段階）を変えて、作業の成績を比べた結果
- **監視する人間の負担と見逃し**：人間が監視を受け持つと、負担と見逃しはどう変わったか。
  - 次の二つの現象は、見逃しをどれだけ増やしたか。
    - 自動化への過信（complacency）
    - 長い時間の監視で注意が落ちる現象（vigilance decrement）
  - 監視を受け持つ人間は、手で操作する技能が落ちる。そのため、異常のときの介入が難しくなる。この問題を扱った研究の結果
- **LLM による LLM の監視**：LLM が LLM を監視するとき、監視する側はどれだけ誤りを検出したか。
  - AI control の研究で、trusted monitoring と untrusted monitoring を比べた結果。AI control は、モデルが意図して安全策を破ろうとしても、安全を保つための方法の研究である。trusted monitoring では、能力は低いが信頼できるモデルが監視する。untrusted monitoring では、監視される側と同じモデルの別のインスタンスが監視する。
  - 監視する側が監視される側と共謀する問題（collusion）と、その対策の効果
  - 再現率を優先したときの精度と、指摘を確認する手間
    - 校正者が違反を全て挙げる方針は、再現率を優先する設定に該当する。この設定で、精度はどうなったか。
    - WASo-JP の手順では、書き手が指摘を 1 件ずつ参照し、修正するか、判定エージェントに反論する。指摘を確認する手間は、書き手と判定エージェントに掛かる。
    - AI control の研究では、人間が確認できる件数に最大値（auditing budget）を置いた。研究者は、この最大値の下で、監視する側の指摘を確認する手順をどう組んだか。
- **能力の低い側による監督**：監視する側の能力が監視される側より低いとき、どこまで監督できたか。
  - scalable oversight は、人間より能力の高いモデルを、人間が監督する方法の研究である。この研究の実験で、人間と能力の低いモデルが正誤を判定できた範囲
  - debate では、二つのモデルが反対の答えを主張し合う。人間かモデルがそれを参照し、正しい答えを選択する。debate で、正しい答えを選択する割合が上がった条件
- **指示を受ける側からの監視**：指示を受ける側が指示を出力する側を監視する仕組みには、どんな先例があるか。
  - 職務の分離（一つの仕事で、承認する者と実行する者を分離する規則）
  - two-person rule（重要な操作に二人の承認を求める規則）
  - 相互監査（部署同士や組織同士が、互いの仕事を監査する仕組み）
  - Saltzer と Schroeder がセキュリティー設計の原則に挙げた、特権の分離（separation of privilege）。これは、二つの鍵がそろったときに操作を許す設計である。
  - Crew Resource Management（CRM）は、航空機の乗員が協力して誤りを防ぐための訓練である。CRM で、副操縦士が機長の操作を確認し、誤りを指摘する訓練と、その効果
  - 上の先例のうち、オーケストレーターが人間の場合に当てはまるものと、メインエージェントの場合に当てはまるもの
  - 管理 GUI を通して、指示を出力する側に、監視される状態を強制する方法
- **校正者の独立性**：書き手が起動した校正者は、どの条件で独立性を保てるか。
  - 監視される側が、自分を監視する側を起動する仕組みの先例
  - 誰が決定するかによる違い。決定するのは、起動の手順と、監視する側へ提供する内容である。監視される側が決定する場合と、ほかの者が決定する場合を比べた結果
  - 書き手とは別の者が、訳文や原稿を確認する規則の先例
  - 毎回新しい校正者を起動した場合と、同じ校正者に続けて校正させた場合の比較
  - 校正者に提供する情報の範囲による違い。範囲を広げた場合と絞った場合で、再現率と精度を比べた結果。範囲を広げるときに追加する情報は、書き手の推論の過程と依頼の経緯である。
  - 評価者が LLM のときの独立性を調査した研究で、既存の調査に追加できるもの。既存の調査は、docs/translation/survey/review.md の「評価者の独立性」である。
- **監視のコスト**：監視を増やすと、コストと、見つかる誤りの数はどう変わったか。
  - 同じ実験の中で、次の三つを比べた結果
    - 監視する側の数と回数
    - トークンの消費
    - 見付かった誤りの数

## 手掛かり

次の資料は、内容を確認してから使用する。資料は、「調査する問い」の論点の名前ごとに分類してある。

- 人間と機械の判断の分担の方法
  - Sheridan と Verplank（1978）「Human and Computer Control of Undersea Teleoperators」の自動化レベル
  - Sheridan（1992）「Telerobotics, Automation, and Human Supervisory Control」
  - Parasuraman ら（2000）「A Model for Types and Levels of Human Interaction with Automation」
- 監視する人間の負担と見逃し
  - Bainbridge（1983）「Ironies of Automation」
  - Parasuraman と Manzey（2010）「Complacency and Bias in Human Use of Automation: An Attentional Integration」
  - EU の AI 法の第 14 条（Human oversight）
- LLM による LLM の監視
  - Greenblatt ら（2024）「AI Control: Improving Safety Despite Intentional Subversion」
  - Baker ら（2025）「Monitoring Reasoning Models for Misbehavior and the Risks of Promoting Obfuscation」
- 能力の低い側による監督
  - Bowman ら（2022）「Measuring Progress on Scalable Oversight for Large Language Models」
  - Irving ら（2018）「AI safety via debate」
  - Khan ら（2024）「Debating with More Persuasive LLMs Leads to More Truthful Answers」
- 指示を受ける側からの監視
  - Saltzer と Schroeder（1975）「The Protection of Information in Computer Systems」の separation of privilege
  - ISO/IEC 27002:2022 の 5.3（Segregation of duties）
  - Helmreich ら（1999）「The Evolution of Crew Resource Management Training in Commercial Aviation」
- 校正者の独立性
  - ISO 17100:2015 の revision（翻訳者と別の者による訳文の確認）
  - Laban ら（2025）「LLMs Get Lost In Multi-Turn Conversation」

## 既存の調査で扱ったもの

次の表の節で扱った研究は、調査のドキュメントでは、ファイル名と節を示して参照する。Official-ASIC-jp の調査は、指示書の「先に読むもの」に記載した方法で参照する。

| ファイル | 節 | 扱った内容 |
|---|---|---|
| docs/translation/survey/review.md | 区分と重大度 | 誤りの箇所に区分と重大度を付ける評価の枠組み。Multidimensional Quality Metrics（MQM）を中心に 5 種類を比べた。 |
| docs/translation/survey/review.md | LLM が出力する指摘の多さと見逃し | プロンプトで指示した LLM のレビューの精度と、重大な誤りの再現率 |
| docs/translation/survey/review.md | 修正案を付ける場合と、指摘のみの場合 | 指摘に修正案を付けるかどうかで、修正した結果を比べた研究 |
| docs/translation/survey/review.md | 評価者の独立性 | 自己選好（評価者が自分の記載した文を高く評価する偏り）と、選好の漏れ（データを作成するモデルと評価するモデルが関連していると、評価者が、関連するモデルの側に偏った評価をする現象） |
| docs/translation/survey/review.md | 評価者の独立性 | 書き手の申告や前回の点数に、評価が引き寄せられる現象（アンカリング） |
| docs/translation/survey/review.md | 評価者の独立性 | 二人目の評価者が一人目の結果を確認するときの影響。Zouhar ら（2024）は、Error Span Annotation（ESA）を使用して調査した。調査した方式（ESA^AI）では、AI が付けた誤りの箇所を下書きとして見せる。 |
| docs/translation/survey/review.md | これから確認する点 | ルールに沿った訳文をレビューに提出したときに出る、誤検出の量 |
| docs/translation/survey/review.md | これから確認する点 | 2 回目のレビューエージェントを 1 回目から独立させたときの変化 |
| docs/translation/survey/review.md | これから確認する点 | 翻訳エージェントとレビューエージェントが同じモデルのときの見逃し |
| Official-ASIC-jp の docs/survey/04_verifiers_and_context.md | 1 自己修正の限界と、外部フィードバックの役割 | 自己修正の限界と、外部のフィードバックが効く条件（Huang ら、Kamoi ら） |
| Official-ASIC-jp の docs/survey/04_verifiers_and_context.md | 3 文脈の害 | 無関係な情報を追加すると正解率が落ちる結果（Shi ら）と、長いコンテクストの中央にある情報をモデルが使いにくい結果（Liu ら） |
| Official-ASIC-jp の docs/survey/04_verifiers_and_context.md | 4 批評モデルと検証器の訓練 | CriticGPT（出力の誤りを指摘するよう訓練したモデル）と、prover-verifier game（解を記載するモデルと、解を確認する小さなモデルを交互に訓練する方法） |
