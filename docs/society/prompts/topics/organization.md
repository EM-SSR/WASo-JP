# エージェントの組織と通信（調査の指示）

このトピックは、エージェントの組織と、管理用のグラフィカルユーザーインターフェース（管理 GUI）を通した通信を扱う。調査する対象は二つある。一つは、docs/society/prompts/surveyor.md の「スキルの要件」にある四つの項目で、「担当する要件」の節に挙げる。もう一つは、スウォームと「エージェント・ソサエティ」の違いで、「調査する問い」の最後の節で扱う。

## 担当する要件

調査エージェントは、担当する要件の各項目を一般化した問題として言い換え、エージェントの組織と通信の研究から答えを探す。担当するのは、surveyor.md の「スキルの要件」のうち、次の四つの項目である。

- **通信**
  - サブエージェントは、原則として、管理 GUI を通した「通信」でメインエージェントやほかのサブエージェントとやり取りする。
  - 次の二つの方式を比べた研究を調査する。
    - 管理 GUI のように、エージェントのやり取りを仲介する仕組みを通す方式
    - エージェント同士が直接メッセージを送信する方式
- **作業の分担**
  - 文章の執筆と校正は、原則としてサブエージェントが行う。ファイルの編集も同じである。
  - 仕事はガイドの内容で区切る。サブエージェントのサブエージェントまで使用してよい。
  - メインエージェントが自分で記載するファイルは、最小限にする。利益が大きい場合は、メインエージェントが記載してよい。
  - 次の三つを変えたとき、結果とトークンの消費がどう変わるかを調査する。
    - 役割の分担の方法
    - 階層の深さ
    - メインエージェントが自分で作業する割合
  - 役割を分担させた組織で起こる失敗の種類と頻度も調査する。
- **検閲の対象**
  - 次の三つは、送る前に検閲を受ける。
    - 通信（エージェントの間で、管理 GUI を通して送り合うメッセージ）
    - 管理システムへの記載
    - ユーザーのチャットへのメッセージ
  - 規範を扱うマルチエージェントシステムの研究から、ルールの違反を組織の仕組みでどう防ぎ、どう扱うかを調査する。
- **管理 GUI**
  - 管理システムは、tool calling で大規模言語モデル（LLM）とやり取りするシステムである。管理 GUI は、その画面である。
  - このトピックは、管理システムと LLM の間で送信するメッセージを扱う。メッセージに持たせる項目を、次の二つのプロトコルから調査する。
    - エージェントの間の通信プロトコル
    - LLM のアプリケーションをツールやデータにつなぐプロトコル

## 調査する論点

### 仲介する仕組みを通すやり取り

- 「通信」の項目に挙げた二つの方式を比べると、タスクの成功率とトークンの消費はどう違うか。
- 上の比較は、仲介する仕組みの形ごとに分類して調査する。形には、次の四つがある。
  - ブラックボード
  - タプルスペース（Linda で、プロセスがデータの組を書き込み、取り出す共有の領域）
  - 共有メッセージプール
  - publish-subscribe
- 仲介する仕組みを通す方式では、メッセージの宛先と、各エージェントが参照できるメッセージの範囲を、どう決定しているか。
- 仲介する仕組みに全てのメッセージを通す構成では、次の二つの処理を、それぞれどの段階で行っているか。
  - メッセージをログに記録する処理
  - メッセージの内容を検査する処理

### 組織と役割

- LLM を使用するマルチエージェントシステムは、次の四つをどう決定しているか。
  - 役割
  - 標準作業手順（SOP）
  - 階層
  - 制御フロー
- 役割を分担させたマルチエージェントシステムと単一のエージェントを同じタスクで比べると、成功率とトークンの消費はどう違うか。
- 役割を工程ごとに分担させた場合と、扱う知識やルールごとに分担させた場合を比べると、結果とトークンの消費に差はあるか。後者の例は、文法のルールと語彙のルールを別のサブエージェントが扱う分担の方法である。
- 階層の深さを変えると、次の値はどう変わるか。
  - 成功率
  - 一つのエージェントの誤りが、ほかのエージェントに広がる度合い
  - トークンの消費
- 集中型の構成と分散型の構成を比べると、上の三つの値はどう違うか。
- LLM を使用するマルチエージェントシステムの失敗は、どう分類されているか。種類ごとの頻度はどれくらいか。

### メインエージェントが自分で行う作業

このスキルでは、作業のオーケストレーションは人間が行う。メインエージェントは、markdown ファイルを連結したコンテクストをサブエージェントに提供する。先行研究では、リードエージェント（lead agent）がメインエージェントに該当する。

- 次の二つの構成を比べると、結果とトークンの消費はどう違うか。
  - リードエージェントが自分でも作業する構成
  - リードエージェントがサブエージェントへの委任に専念する構成
- リードエージェントが自分で行う作業の割合を変えると、結果とトークンの消費はどう変わるか。
- リードエージェントが自分で作業すると利益が大きくなるのは、どの条件のときか。

### 規範と制度

- 規範を扱うマルチエージェントシステム（normative multi-agent system）は、次の四つをどう規定しているか。
  - 規範
  - 役割
  - 制度
  - 違反の検出と制裁
- 違反を起こせなくする方式（regimentation）と、違反を検出して扱う方式（enforcement）の違いは何か。それぞれ、実現できる条件は何か。
- このスキルの検閲は、送る前の文章を校正者が参照し、ルールの違反を挙げて差し戻す仕組みである。この仕組みは、regimentation と enforcement のどちらに該当するか。
- 先行研究は、送り先ごとに、メッセージを検査する位置を変えているか。このスキルの検閲は、「検閲の対象」の項目に挙げた三つの全てに、同じ WASo-JP のルールを使用する。三つの対象と、それぞれの送り先は、次のとおりである。
  - 通信：ほかのエージェント
  - 管理システムへの記載：管理システム
  - ユーザーのチャットへのメッセージ：人間のユーザー

### メッセージに持たせる項目

- エージェントの間の通信プロトコルは、一つのメッセージに何を持たせているか。次の三つを比べる。
  - Knowledge Query and Manipulation Language（KQML）
  - Foundation for Intelligent Physical Agents（FIPA）の Agent Communication Language（ACL）
  - Agent2Agent プロトコル（A2A）
- Model Context Protocol（MCP）は、LLM のアプリケーションをツールやデータにつなぐプロトコルである。MCP で tool calling に使用するメッセージは、何を持っているか。
- 上の四つのプロトコルを比べると、管理システムと LLM の間で送信するメッセージには、どの項目が必要であるか。

### スウォームと「エージェント・ソサエティ」

ユーザーは、このスキルを、単なるスウォームというより「エージェント・ソサエティ」と呼べるものとしている。surveyor.md の「調査の目的と方針」は、二つの語の違いを、先行研究での使われ方で確認するよう求めている。二つの語に該当する英語は、swarm と agent society である。

- swarm と agent society は、マルチエージェントシステムと LLM エージェントの文献で、それぞれ何を指すか。次の観点で比べる。
  - 役割の扱い
  - 規範の扱い
  - 制御の形（集中型と分散型）

## 手掛かり

次の資料は、調査を開始するときの手掛かりである。調査エージェントは、内容を確認してから使用する。

### 仲介する仕組みを通すやり取り

- Erman ら 1980 "The Hearsay-II Speech-Understanding System: Integrating Knowledge to Resolve Uncertainty"
- Nii 1986 "Blackboard Systems"（AI Magazine の Part One と Part Two）
- Gelernter 1985 "Generative Communication in Linda"
- Hong ら 2023 MetaGPT（共有メッセージプールと、役割ごとのサブスクリプション）
- Han・Zhang 2025 "Exploring Advanced LLM Multi-Agent Systems Based on Blackboard Architecture"
- Salemi ら 2025 "LLM-based Multi-Agent Blackboard System for Information Discovery in Data Science"

### 組織と役割

- Smith 1980 "The Contract Net Protocol: High-Level Communication and Control in a Distributed Problem Solver"
- Horling・Lesser 2004 "A Survey of Multi-Agent Organizational Paradigms"
- Qian ら 2024 ChatDev
- Wu ら 2023 AutoGen
- Li ら 2023 CAMEL
- Park ら 2023 Generative Agents
- Kim ら 2025 "Towards a Science of Scaling Agent Systems"
- Cemri ら 2025 "Why Do Multi-Agent LLM Systems Fail?"

### 規範と制度

- Jones・Sergot 1993 "On the Characterisation of Law and Computer Systems: The Normative Systems Perspective"
- Grossi・Aldewereld・Dignum 2007 "Ubi Lex, Ibi Poena: Designing Norm Enforcement in E-Institutions"
- Esteva ら 2001 "On the Formal Specification of Electronic Institutions"
- Boella・van der Torre・Verhagen 2006 "Introduction to Normative Multiagent Systems"

### メッセージに持たせる項目

- Finin ら 1994 "KQML as an Agent Communication Language"
- "FIPA ACL Message Structure Specification"（SC00061）
- "FIPA Communicative Act Library Specification"（SC00037）
- A2A の仕様
- MCP の仕様（modelcontextprotocol.io）

### スウォームと「エージェント・ソサエティ」

- Minsky 1986 "The Society of Mind"
- Bonabeau・Dorigo・Theraulaz 1999 "Swarm Intelligence: From Natural to Artificial Systems"
- Artikis・Pitt 2001 "A Formal Model of Open Agent Societies"
- Zhuge ら 2023 "Mindstorms in Natural Language-Based Societies of Mind"
- OpenAI の Swarm（GitHub のリポジトリー）

## 既存の調査で扱ったもの

次の資料は、WASo-JP の既存の調査で扱った。調査のドキュメントでは、ファイル名と節を示して参照する。

| 資料 | ファイルと節 |
|---|---|
| Anthropic "How we built our multi-agent research system"（2025） | docs/translation/survey/split-translation.md の「Anthropic の二つの記事」 |
| Cognition "Don't Build Multi-Agents"（2025） | docs/translation/survey/split-translation.md の「反対の立場：入力を分割せずに共有する」 |
| TransAgents（Wu ら 2024） | docs/translation/survey/split-translation.md の「工程を分割した翻訳と、全工程で共有する指針」 |
