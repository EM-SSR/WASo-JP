# エージェントの状態の可視化と、コンテクストを監視して編集する画面：先行研究の調査

このトピックは、次の 5 項目の要件に関わる。

- **状態の可視化**
- **コンテクストの表示と編集**
- **管理 GUI**
- **人間による利用**
- **監視の分担**

ここでは要件を「並行して動く入れ子のエージェントの状態とコンテクストを、人間と LLM（大規模言語モデル）が同じデータで読み、操作する」という問題に一般化する。結論は四つである。実行中の状態は、入れ子の状態の木で一意に表せる。記録の規格と製品は、スパンの親子関係で入れ子を表す。ノードリンク図の最短経路の課題では、密度（エッジ数/ノード数）6 で 50 ノード以上、密度 2 で 100 ノード超になると、正答した試行は半数を下回る。中断、再開、途中からの再実行は、状態のチェックポイントを土台にしている。

## 状態と遷移を表す記法

### 状態機械の記法と、LLM の作業の状態

UML 2.5.1 の状態機械は、Harel のステートチャートを基にしている。

- composite State は Region を有する。Region を二つ以上持つ状態を orthogonal State と呼ぶ。直交する Region は並行に動ける。
- submachine State は、別の StateMachine 全体を入れ子として有する。
- 実行中の状態は、状態の階層 state configuration で表す。StateMachine は、一時点で一つの state configuration にある。
- 同じイベントで複数の Region の遷移が起こるとき、その順序は未定義である。

サブエージェントの呼出しは submachine State として、並行して動くサブエージェントは直交する Region として表せる。

LLM の作業を状態機械で定義した研究に、StateFlow（Wu ら、COLM 2024）がある。

```math
M = \langle S, s_0, F, \delta, \Gamma, \Omega \rangle, \qquad \delta : S \times \Gamma^{*} \to S, \qquad \omega : \Gamma^{*} \to \Gamma
```

$\Gamma^{*}$ はコンテクストの履歴で、状態はその抽象である。遷移は、文字列の照合か LLM の判定で決定する。出力関数 $\omega$ には次の 3 種類がある。

- LLM
- ツール
- 固定のプロンプトを返す関数

成功率は、ReAct より InterCode SQL で 13 %、ALFWorld で 28 % 高かった。費用は、ReAct の 1/5（InterCode SQL）と 1/3（ALFWorld）であった。

Magentic-One のオーケストレーターは、二つの ledger（台帳）を二重のループで更新する。task ledger は事実、推測、計画を有する。progress ledger は五つの質問への答えを保持する。フックの出力のうち遷移の契機に使用できるものは、Official-ASIC-jp の docs/survey/04_verifiers_and_context.md の「6 Claude Code のフックの仕組み」にある。

### mermaid で描ける構造と最大値

| 図の種類 | 入れ子 | 並行 | 操作と制約 |
|---|---|---|---|
| flowchart | subgraph の入れ子。v11.17.0 から subgraph を 1 個のノードに畳める | なし | ノードのクリックに JavaScript のコールバックを結ぶ。v12.3.0 からエッジに番号を付けて順にアニメーションできる |
| stateDiagram | 複合状態 | `--` で区切る並行の領域、fork と join | 異なる複合状態の内部の状態同士は、遷移で結べない。classDef を適用できるのは、どの複合状態にも含まれない単純な状態（開始と終了を除く） |

mermaid 12.3.0 の設定の既定値は次のとおりである。

- テキストの最大値：`maxTextSize: 50000`
- エッジの数の最大値：`maxEdges: 500`
- 配置のアルゴリズム：`layout: elk`

securityLevel の既定値 strict は、クリックの機能を無効にする。LangGraph の `draw_mermaid()` は、グラフのノードとエッジを `graph TD` の flowchart で出力する。

### イベントログから状態と遷移を作成する

XES（eXtensible Event Stream、IEEE 1849-2023）は、イベントログの規格である。XES のトレースは、一つのケースのイベントをまとめる。van der Aalst らは、ログ $W$ から順序の関係を作成した。

```math
a >_W b \iff \exists\, \sigma = t_1 \cdots t_n \in W,\ \exists i : t_i = a \wedge t_{i+1} = b, \qquad a \parallel_W b \iff a >_W b \wedge b >_W a
```

ログが完全とは、直接続き得る全てのタスクの組が、どこかのトレースで実際に直接続くことである。

まとめると、入れ子と並行は UML の submachine State と Region で表せる。mermaid では flowchart の subgraph が入れ子を、stateDiagram の `--` が並行を描く。ログから作成する遷移の一覧は、観測した順序の関係の範囲に収まる。全ての遷移は、状態機械の定義から列挙する。

出典は次のとおりである。
- 本文の一部：[UML 2.5.1 §14](https://www.omg.org/spec/UML/2.5.1/PDF)、[StateFlow](https://arxiv.org/abs/2403.11322)、[Magentic-One](https://arxiv.org/abs/2411.04468)、[mermaid 12.3.0](https://github.com/mermaid-js/mermaid/tree/mermaid%4012.3.0)、[LangGraph](https://docs.langchain.com/oss/python/langgraph/graph-api-visualize)、[XES](https://www.xes-standard.org/)、["About XES"](https://www.tf-pm.org/resources/xes-standard/about-xes)、[van der Aalst ら](https://www.vdaalst.com/publications/p169.pdf)
- 要旨：[Harel 1988](https://doi.org/10.1145/42411.42414)

## 図の大きさ、配置の安定、LLM へのグラフの入力の方法

### 人間が参照できるノードリンク図の規模

| 研究 | 設定 | 結果 |
|---|---|---|
| Ghoniem ら 2004 | ノードリンク図と行列による図、7 種類の課題 | 20 ノードを超えると、経路の探索を除く多くの課題で行列による図が良い |
| Yoghourdjian ら 2021 | 22 名、25〜175 ノード、密度 $d = \lvert E \rvert / \lvert V \rvert \in \{2, 4, 6\}$、2 ノードの間の最短経路の長さ | $d = 6$ で 50 ノード以上、$d = 2$ で 100 ノード超では、正答した試行が半数を下回った |

### 配置の変化とメンタルマップ

メンタルマップの保存は、グラフが変わっても既存のノードとエッジの配置をなるべく保つことを指す。Archambault & Purchase（2013）は、28 名に、最初の時点でノードの位置と経路を示し、最後の時点でそれを答えさせた。どちらの課題でも、保存した条件は有意に速く、誤りも少なかった（$p < 0.001$）。

### LLM に入力するグラフのテキスト

Fatemi らは、グラフ $G$ をテキストにする関数 $g$ を変えて、答え $A = f(g(G), q(Q))$ の性能を比べた。$g$ の選択の方法で、性能は課題により 4.8〜61.8 % 上がった。グラフは 5〜20 ノードである。PaLM 62B の結果の表では、あるノードにつながったノードを答える課題の正答率が次のように違った。

- エッジを $(i, j)$ の組で列挙する書き方（adjacency）：19.8 %
- ノードごとにつながったノードを列挙する書き方（incident）：53.8 %

Herbst ら（2025）では、Qwen-7B の JSON での正答率は 34 % で、49 課題中 24 課題で JSON が最良であった。gpt-oss-120B の正答率は、Python のコードの書式 PyG を除き、どの書式でも 88 % であった。

まとめると、最短経路の課題で人間が正答できる図の規模には、密度で決定される限界がある。位置と経路を追う課題では、配置の保存が速さと正確さを上げる。LLM の性能は、グラフの書き方で課題により 4.8〜61.8 % 変わる。最良の書式は、モデルごとに違う。

出典は次のとおりである。
- 本文の一部：[Yoghourdjian ら](https://arxiv.org/abs/2008.07944)、[Archambault & Purchase 2013](https://doi.org/10.1007/978-3-642-36763-2_42)、[Fatemi ら](https://arxiv.org/abs/2310.04560)、[Herbst ら](https://arxiv.org/abs/2511.10234)
- 要旨：[Ghoniem ら](https://doi.org/10.1109/INFVIS.2004.1)

## トレースとコンテクストの記録

### スパンの親子関係で表す入れ子

| 規格と製品 | 単位と入れ子 | コンテクストの記録 |
|---|---|---|
| OpenTelemetry の生成 AI の規約（安定度は Development） | スパンが parent_id で親を指す。操作は create_agent、invoke_agent、invoke_workflow、plan、execute_tool | gen_ai.agent.id と gen_ai.agent.name。入力と出力のメッセージ、システムの指示、ツールの定義は Opt-In で、入力は送った順に記録する |
| LangSmith | run（スパン）の木が trace で、最大値は 25,000 run。trace の列が thread | trajectory は、入れ子を外したメッセージの列 |
| Langfuse | observation の入れ子が trace で、trace を session にまとめる | 種類は agent、tool、generation、guardrail など 10 種類 |
| OpenInference | スパンの種類は Agent、Chain、LLM、Tool など 10 種類 | LLM のスパンが入力のメッセージを有する |
| AG-UI | subagentRunId が 1 回の呼出しを、parentSubagentRunId が入れ子を表す | 状態を STATE_SNAPSHOT と JSON Patch の STATE_DELTA で送信する。エージェントと画面の両方が状態を変更できる |

Dong ら（2024）は、エージェントの観測可能性を扱う既存のツール 17 個を調査し、全てがトレースの機能を有すると報告した。スパンが有する項目は次の 7 個である。

- 名前
- 開始時刻
- 所要時間
- attributes（入出力、エラー、メトリクス）
- イベント
- Parent ID
- Links

エージェントのスパンは役割とペルソナを、タスクのスパンは状態（pending、in progress、completed）を記録する。Anthropic は、本番のトレースを使用し、マルチエージェントの調査システムが失敗した原因を調査した。監視の対象は、判断のパターンとやり取りの構造である。会話の内容は、監視の対象の外に置いた。Anthropic のこの記事のうち、サブエージェントへの指示の書き方は、docs/translation/survey/split-translation.md の「Anthropic の二つの記事」にある。

### 誰がどのコンテクストを有するかのデータモデル

W3C の PROV-DM（PROV Data Model）は、次の三つで来歴を記録する。

- entity：ファイルなど、固定された側面を有するもの
- activity：時間を掛けて起こり、entity を使用し、作成するもの
- agent：activity や entity に責任を有するもの

derivation は、既存の entity から新しい entity を作成する関係である。delegation は、代理として activity を行う権限と責任を agent に与える関係である。WASo-JP のスキルの要素は、PROV-DM の次の要素に該当する。

| スキルの要素 | PROV-DM |
|---|---|
| 連結の前の markdown ファイル | entity |
| 連結したコンテクスト | derivation で作成する entity |
| サブエージェントの 1 回の実行 | activity |
| メインエージェントからの依頼 | delegation |

まとめると、どの規格と製品も、入れ子を親子関係で記録する。OpenTelemetry では、コンテクストの内容の記録は Opt-In で、送った順序を保つ。PROV-DM は、どのファイルからどのコンテクストを作成し、誰に提供したかを表せる。

出典は次のとおりである。
- 本文の一部：[OpenTelemetry GenAI](https://github.com/open-telemetry/semantic-conventions-genai)、[OpenTelemetry "Traces"](https://opentelemetry.io/docs/concepts/signals/traces/)、[LangSmith](https://docs.langchain.com/langsmith/observability-concepts)、[Langfuse](https://langfuse.com/docs/observability/data-model)、[OpenInference](https://github.com/Arize-ai/openinference/blob/main/spec/traces.md)、[AG-UI](https://docs.ag-ui.com/concepts/events)、[AgentOps](https://arxiv.org/abs/2411.05285)、[PROV-DM](https://www.w3.org/TR/2013/REC-prov-dm-20130430/)、[Anthropic の記事](https://www.anthropic.com/engineering/multi-agent-research-system)

## 階層とコンパートメントの表示

### ツリーとツリーマップ

ツリーマップ（Johnson & Shneiderman 1991）は、階層を一つの長方形の領域に敷き詰め、表示領域を 100 % 使用する。Kobsa（2004）は、48 名を六つのシステムに分け、15 問を解かせた。課題は、ディレクトリーの階層の構造と、ファイルとディレクトリーの属性を答えさせる。

| システム | 正答率 | 1 問の平均時間 |
|---|---:|---:|
| Treemap | 73.3 % | 106.5 秒 |
| Windows Explorer（展開できるツリー） | なし | 101.2 秒 |
| BeamTrees | 40.8 % | 188.4 秒 |

### 「グラフベースのコンパートメント」（依頼の語）の解釈の候補

| 候補 | グラフ | コンパートメント | 進捗の表し方 | コンテクストの監視と編集 |
|---|---|---|---|---|
| A：入れ子のグラフ | サブエージェントの呼出しの流れ | 1 体のエージェントの内部をまとめたノードのグループ（compound digraph、mermaid の subgraph） | グループの中のノードの状態 | グループを選択すると、そのエージェントに提供するファイルの一覧と順序を開く |
| B：コンパートメントモデル | 作業の段階の間の流れ | 作業の段階（待ち、執筆、校正、差戻し、完了） | 段階ごとの件数 $n_i(t)$ | 段階の間の流れごとに、提供するコンテクストを決定する |

compound digraph（Sugiyama & Misue 1991）は、包含のエッジを長方形の入れ子で、隣接のエッジを矢印で描く。コンパートメント系（Jacquez & Simon 1993）は、局所の物質収支から作成する常微分方程式系である。候補 B では物質を作業の単位に置き換え、段階 $i$ の件数を、段階 $i$ から $j$ への流量 $f_{ij}$ で表す。

```math
\frac{dn_i}{dt} = \sum_{j} f_{ji}(t) - \sum_{j} f_{ij}(t)
```

まとめると、正答率は六つのシステムの中で Treemap が一番高かった。1 問の平均時間は、Treemap が 106.5 秒、Windows Explorer が 101.2 秒で近かった。候補 A は呼出しの構造を、候補 B は作業の量の流れを表す。

出典は次のとおりである。
- 本文の一部：[Kobsa 2004](https://www.ics.uci.edu/~kobsa/papers/2004-InfoVis-kobsa.pdf)
- 要旨：[Johnson & Shneiderman](https://doi.org/10.1109/visual.1991.175815)、[Sugiyama & Misue](https://doi.org/10.1109/21.108304)、[Jacquez & Simon](https://doi.org/10.1137/1035003)

## 操作できる画面と介入

### 構造の表示とテキストの履歴

AgentLens（Lu ら 2024）は、実行のイベントから振る舞いの階層を作成して描く。過去のイベントをプレーンテキストで再生する画面と比べ、14 名の作業時間（秒）は次のように縮んだ。

| 課題 | プレーンテキスト | AgentLens | 減少 |
|---|---:|---:|---:|
| T3 複数のエージェントの分析 | 92.20 | 20.00 | 78.3 % |
| T6 行動の原因の分析 | 180.67 | 51.29 | 71.6 % |

AgentCoord（Pan ら 2024）の画面では、実行結果を選択すると、その結果に関係する計画をほかのビューが表示する。12 名の多くが、実行結果のビューを結果の分析の助けと答えた。Magentic-UI の多くの参加者は、作業、ステップ、アクションの 3 段階で折り畳むパネルがあっても、長い履歴を追う作業を負担と感じた。

### 介入の操作と、その画面

| 操作 | 研究と製品 | 結果 |
|---|---|---|
| 計画の承認と共同編集 | Magentic-UI の co-planning と模擬ユーザー | 模擬ユーザーは co-planning で計画に意見を返す。課題の補足情報を有する模擬ユーザーで、GAIA のタスク完了率が 30.3 % から 51.9 % に上がった。Magentic-UI が模擬ユーザーに助けを求めたタスクは 10 % |
| 同上 | He ら 2025（N = 248、計画と実行への関与の 2 × 2） | 計画は edit、add、delete、split で編集する。関与はユーザーに高い認知負荷を掛けた。関与が計画の質を下げる場面もあった |
| アクションの承認 | Magentic-UI の action guard | アクションを不可逆、不可逆の可能性あり、可逆の 3 段階に分類して承認を求める。要求が多過ぎると感じた参加者がいた |
| 中断と再開 | LangGraph の interrupt | 状態をチェックポイントに保存し、thread_id で再開する。再開では、interrupt を呼んだノードを最初から再実行する。そのため、interrupt の前の副作用はべき等（何度実行しても、初回より後に結果が変わらない）にする |
| 途中からの再実行 | LangGraph の time travel、AGDebugger | replay と、状態を変えた fork。AGDebugger の調査では、参加者が 8 セッションでメッセージを計 24 回編集した。そのうち 14 回が具体的な指示の追加であった。正しい答えに導いた 2 名は、会話の初めに近いメッセージを編集した |

AGDebugger は、各メッセージの前にエージェントの状態のチェックポイントを取る。システムプロンプトなどの設定を編集する機能は、参加者の誰も使用しなかった。Magentic-UI のセッションの一覧は、入力待ち、実行中、答えありの 3 種類の印を表示する。

まとめると、構造の表示は、テキストの履歴より作業時間を短くした。介入の操作は、次の 4 種類にまとまる。

- 計画の編集
- アクションの承認
- 中断と再開
- 途中からの再実行

このうち中断と再開、途中からの再実行は、状態のチェックポイントを前提にしている。

出典は次のとおりである。
- 本文の一部：[AgentLens](https://arxiv.org/abs/2402.08995)、[AgentCoord](https://arxiv.org/abs/2404.11943)、[Magentic-UI](https://arxiv.org/abs/2507.22358)、[He ら](https://arxiv.org/abs/2502.01390)、[AGDebugger](https://arxiv.org/abs/2503.02068)、[LangGraph の interrupt](https://docs.langchain.com/oss/python/langgraph/interrupts)、[time travel](https://docs.langchain.com/oss/python/langgraph/use-time-travel)

## 画面の設計指針と評価の尺度

### 設計指針

| 指針 | 管理 GUI に当てはまる項目 |
|---|---|
| Shneiderman 1996 | 概要を先に、ズームとフィルター、詳細は必要なときに |
| ANSI/ISA-101.01-2015 | §6.3 の表示の階層に、Level 1〜4 の表示の例がある |
| Amershi ら 2019（18 項目、49 名が 20 の製品で確認） | G9 誤りの修正を容易にする、G11 なぜそうしたかを示す、G14 更新を慎重に行う、G17 全体の設定をユーザーに任せる |
| Horvitz 1999（12 項目） | （6）自動の機能を直接起動し、止められる。（9）結果を共同で仕上げる |
| Nielsen の 10 のヒューリスティック | #1 システムの状態を常に知らせる、#3 誤った操作から抜け出す出口を用意する |
| Ecological Interface Design（Vicente & Rasmussen 1992） | 表示の上で直接操作できるようにする。作業対象の制約と画面の手掛かりを一対一に対応させる。抽象化階層（作業対象の制約を、目的から段階に分類した枠組み）で作業対象を表す |

### 測定の方法

使いやすさは SUS（System Usability Scale、Brooke 1996）で、作業負荷は NASA-TLX（NASA Task Load Index）で測定する。式の記号は次のとおりである。

- $s_k \in \{1, \dots, 5\}$：SUS の項目 $k$ の回答
- $r_i \in \{0, 5, \dots, 100\}$：NASA-TLX の尺度 $i$ の評価
- $w_i$：尺度 $i$ の重み。15 通りの一対比較で、尺度 $i$ が選択された回数

```math
\mathrm{SUS} = 2.5\Big(\sum_{k\ \mathrm{odd}} (s_k - 1) + \sum_{k\ \mathrm{even}} (5 - s_k)\Big) \in [0, 100], \qquad \mathrm{TLX} = \frac{1}{15}\sum_{i=1}^{6} w_i r_i
```

Magentic-UI の 12 名の SUS は 74.58 であった。状況認識の客観的な測定の方法に、SAGAT（Situation Awareness Global Assessment Technique）がある。Endsley（1995b）は、シミュレーションを一時停止して状況認識を問い合わせる方法を検証し、停止しても行動は乱れなかったと報告した。Mercado ら（2016）は、複数の無人機を管理する課題で、支援エージェントの透明性を 3 段階で比べた。透明性を上げると成績、信頼、使いやすさが上がった。作業負荷と応答時間は増えなかった。

まとめると、管理 GUI の指針は次の四つにまとまる。

- 概要から詳細へ進む階層
- 状態の常時の表示
- 直接操作
- 修正と取消しの出口

出典は次のとおりである。
- 本文の一部：[Shneiderman 1996](https://www.cs.umd.edu/~ben/papers/Shneiderman1996eyes.pdf)、[ISA-101 の目次と序文](https://www.grahamnasby.com/files_publications/ANSI-ISA-101-01-2015_TOC-excerpt.pdf)、[Amershi ら](https://doi.org/10.1145/3290605.3300233)、[Horvitz](https://erichorvitz.com/chi99horvitz.pdf)、[Nielsen](https://www.nngroup.com/articles/ten-usability-heuristics/)、[Vicente & Rasmussen](https://backend.orbit.dtu.dk/ws/files/158017888/SMC.PDF)、[Brooke](https://hell.meiert.org/core/pdf/sus.pdf)、[NASA-TLX](https://ntrs.nasa.gov/citations/20000021488)
- 要旨：[Endsley 1995b](https://doi.org/10.1518/001872095779049499)、[SAGAT](https://ntrs.nasa.gov/citations/19950007634)、[Mercado ら](https://doi.org/10.1177/0018720815621206)

## 要件との対応

| 項目 | 一般化した問題 | 研究の結果 |
|---|---|---|
| **状態の可視化** | 並行して動く入れ子のエージェントの状態と遷移を、人間と LLM が参照できる形にする | 入れ子は submachine State と subgraph で、並行は Region と `--` で表す。最短経路の課題で人間が正答できる図の規模には、密度で決定される限界がある。LLM に入力するテキストの最良の書式は、モデルごとに違う |
| **コンテクストの表示と編集** | どのエージェントがどのファイルからどのコンテクストを受け取ったかを記録し、提供する前に編集する | スパンの親子関係と、送った順序を保つ入力の記録。来歴は PROV-DM の derivation と delegation。提供した後の編集は、チェックポイントからの fork で行う |
| **管理 GUI** | 監視と操作を一つの画面にまとめ、人間の操作と LLM の tool calling を同じ状態に対応させる | 概要から詳細への階層。画面とエージェントが同じ状態を読み書きする AG-UI。構造の表示はテキストの履歴より速い |
| **人間による利用** | 指示と設定を人間が参照し、介入でき、その使いやすさを測定する | 介入の 4 種類とその効果。SUS と NASA-TLX の式 |
| **監視の分担** | 人間が多数のエージェントを監視するときの状況認識を保つ | 透明性を上げても作業負荷は増えなかった。状況認識は、作業を止め、問い合わせる方法で測定する。オーケストレーターの判断は ledger として明示できる |

## これから確認する点

この節の内容は、[visualization-open-points.md](visualization-open-points.md) にある。

