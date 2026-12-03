# エージェントの状態の可視化と、コンテクストを監視して編集する画面：出典の記録

docs/society/survey/visualization.md に書いた数値と主張の出典である。位置の列の p. は PDF のページ番号で、印刷されたページ番号を書くときは「印刷」と添える。Web のドキュメントは、節の見出しで位置を示す。

## 状態と遷移を表す記法

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| UML の状態機械は Harel のステートチャートのオブジェクト指向の変種に基づく | https://www.omg.org/spec/UML/2.5.1/PDF | §14.1、印刷 p. 305 | based on an object-oriented variant of David Harel’s statecharts formalism |
| Region は、直交する Region と並行に動く振る舞いの断片である | 同上 | §14.2.3.2、印刷 p. 307 | A Region denotes a behavior fragment that may execute concurrently with its orthogonal Regions. |
| 状態の種類は simple、composite、submachine の三つ | 同上 | §14.2.3.4.1、印刷 p. 308 | simple State / composite State / submachine State |
| submachine State は StateMachine 全体を参照し、その状態の中に入れ子になる | 同上 | §14.2.3.4.1、印刷 p. 308 | a submachine State refers to an entire StateMachine, which is, conceptually, deemed to be “nested” within the State |
| Region を二つ以上持つ composite State を orthogonal State と呼ぶ | 同上 | §14.5.9.5、印刷 p. 354 | An orthogonal composite State contains two or more Regions. |
| 実行中の状態は状態の階層で表し、これを state configuration と呼ぶ | 同上 | §14.2.3.4.2、印刷 p. 308 | This complex hierarchy of States is referred to as a state configuration |
| 実行中の StateMachine は一時点で一つの state configuration にある | 同上 | §14.2.3.4.2、印刷 p. 308 | An executing StateMachine instance can only be in exactly one state configuration at a time |
| 同じイベントで別の Region の遷移が複数起こるとき、実行順は未定義 | 同上 | §14.2.3.9.1、印刷 p. 316 | The order in which these Transitions are executed is left undefined. |
| Harel 1988：higraph は位相的な性質の図式で、並行系の振る舞いを記述するステートチャートの基になる | https://doi.org/10.1145/42411.42414 | 要旨 | the behavioral specification of complex concurrent systems using the higraph-based language of statecharts |
| StateFlow は作業の過程を状態機械として捉える | https://arxiv.org/abs/2403.11322 | 要旨、p. 1 | conceptualizes complex task-solving processes as state machines |
| StateFlow の 6 つ組 ⟨S, s0, F, δ, Γ, Ω⟩ | 同上 | §3.1、p. 3 | we formulate a StateFlow model to be a sextuple ⟨S, s0, F, δ, Γ, Ω⟩ |
| 状態は実行中の過程の状態で、コンテクストの履歴を抽象化したもの | 同上 | §3.1、p. 3 | A state encapsulates the current status of a running process, essentially an abstraction of the context history. |
| 遷移関数は δ : S × Γ* → S | 同上 | §3.1、p. 3 | δ : S × Γ∗→S |
| 遷移の判定には文字列の照合か LLM を使う | 同上 | §3.1、p. 3–4 | string matching of the last input ... We can also explicitly employ an LLM to check for conditions |
| 出力関数は ω : Γ* → Γ で、LLM、ツール、プロンプターのどれか | 同上 | §3.1、p. 4 | The output function can be an LLM, a tool call, or a prompter function |
| ReAct より InterCode SQL で 13 %、ALFWorld で 28 % 成功率が高く、費用は 1/5 と 1/3 | 同上 | 要旨、p. 1 | 13% and 28% higher success rates ... with 5× and 3× less cost respectively |
| Magentic-One の外側のループは task ledger、内側のループは progress ledger を保つ | https://arxiv.org/abs/2411.04468 | §4.1、p. 6 | the outer loop maintains the task ledger ... while the inner loop maintains the progress ledger |
| progress ledger は 5 つの問いへの答えで作る | 同上 | §4.1、p. 6–7 | the Orchestrator answers five questions to create the progress ledger |
| 停滞の回数が閾値（実験では 2 以下）を超えると外側のループに戻る | 同上 | §4.1、p. 7 | (≤2 in our experiments) |
| mermaid の最新版は 12.3.0 | https://registry.npmjs.org/mermaid/latest | version | 12.3.0 |
| maxTextSize の既定値は 50000 | https://github.com/mermaid-js/mermaid/blob/mermaid%4012.3.0/packages/mermaid/src/schemas/config.schema.yaml | maxTextSize | default: 50000 |
| maxEdges の既定値は 500 | 同上 | maxEdges | default: 500 |
| 12.3.0 の既定の配置アルゴリズムは ELK | 同上 | layout | Defaults to `elk`, which is bundled with mermaid. |
| securityLevel の既定値 strict ではクリックの機能が無効 | 同上 | securityLevel | strict: (**default**) HTML tags in the text are encoded and click functionality is disabled. |
| stateDiagram は複合状態、choice、fork と join、並行を表せる | https://github.com/mermaid-js/mermaid/blob/mermaid%4012.3.0/packages/mermaid/src/docs/syntax/stateDiagram.md | 冒頭の description | composite states, choice, fork and join, concurrency |
| 並行は `--` で書く | 同上 | Concurrency | you can specify concurrency using the -- symbol |
| 別の複合状態の内部の状態どうしは遷移で結べない | 同上 | Composite states | You cannot define transitions between internal states belonging to different composite states |
| classDef は複合状態とその内部に適用できない | 同上 | Styling with classDefs | Cannot be applied to or within composite states |
| flowchart の subgraph | https://github.com/mermaid-js/mermaid/blob/mermaid%4012.3.0/packages/mermaid/src/docs/syntax/flowchart.md | Subgraphs | subgraph title / graph definition / end |
| subgraph は 1 個のノードに畳める（v11.17.0 以降） | 同上 | Collapsible subgraphs (v11.17.0+) | A subgraph can be collapsed into a single compact node |
| 入れ子の subgraph を畳むと、一番外側の畳んだ subgraph にまとまる | 同上 | Collapsible subgraphs (v11.17.0+) | a collapse resolves to the **outermost** collapsed ancestor |
| ノードのクリックに JavaScript のコールバックを結べる | 同上 | Interaction | It is possible to bind a click event to a node |
| エッジに step 番号を付けて順にアニメーションできる（v12.3.0 以降） | 同上 | Step-by-step flow animation (v12.3.0+) | Give an edge a `step` number and a dot travels along it |
| LangGraph はコンパイルしたグラフを mermaid のテキストで出力する | https://docs.langchain.com/oss/python/langgraph/graph-api-visualize | Mermaid | Call `draw_mermaid()` on the drawable graph to get Mermaid syntax. |
| 出力は `graph TD` の flowchart で、`__start__` と `__end__` のノードを持つ | 同上 | Mermaid（出力例） | graph TD; __start__ ... __end__ |
| XES の規格は IEEE 1849-2023 | https://www.xes-standard.org/ | トップページ | the original 1849-2016 XES Standard has now been superseded by the 1849-2023 XES Standard |
| XES のトレースは一つのケースに関わるイベントをまとめる | https://www.tf-pm.org/resources/xes-standard/about-xes | About XES | a trace bundles all events related to some case |
| 直接の後続関係 a >_W b：ログ W のあるトレースで a の直後に b が来る | https://www.vdaalst.com/publications/p169.pdf | Definition 3.2、p. 8 | a >W b if and only if there is a trace σ = t1t2t3 . . . tn−1 and i ∈ {1, . . . , n − 2} such that σ ∈ W and ti = a and ti+1 = b |
| a ∥_W b は、a >_W b かつ b >_W a のとき（並行） | 同上 | Definition 3.2、p. 8 | a ∥W b if and only if a >W b and b >W a |
| ログが完全とは、直接続き得るタスクの組が、ログのどこかのトレースで実際に直接続くことである | https://www.vdaalst.com/publications/p169.pdf | §3、p. 9 | A workflow log is complete if all tasks that potentially directly follow each other in fact directly follow each other in some trace in the log. |
| 全てのワークフローを再発見できるわけではない | 同上 | 要旨、p. 1 | it is not possible to (re)discover every workflow process |
| Langfuse のグラフには Aggregated と Expanded の二つの表示がある | https://langfuse.com/docs/observability/features/agent-graphs | View modes: Aggregated and Expanded | The same trace can be drawn two ways. |
| Aggregated は手順の名前ごとに 1 ノードで、繰り返しは回数付きの 1 ノード、ループは閉路 | 同上 | 同上（表） | one **unique step name** / collapse into a single node with a counter / drawn as **cycles** |
| Expanded は呼出しごとに 1 ノードで、ループを DAG に展開する | 同上 | 同上（表） | **unrolled into an acyclic graph (DAG)** |

## 図の大きさ、配置の安定、LLM へのグラフの渡し方

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| Purchase：5 つの美的基準のうち、エッジの交差を減らすことが一番効く | https://doi.org/10.1007/3-540-63938-1_67 | 要旨、p. 1 | reducing the number of edge crosses is by far the most important aesthetic |
| 屈曲と対称は効果が小さく、最小角と直交格子は有意でない | 同上 | 要旨、p. 1 | The effects of maximising the minimum angle ... and of fixing edges and nodes to an orthogonal grid are not statistically significant. |
| 実験のグラフは 16 ノード、28 エッジ | 同上 | 実験の材料、p. 5 | The graph has 16 nodes and 28 edges. |
| 参加者は計算機科学の 2 年生 55 名 | 同上 | 実験の手順、p. 9 | 55 second-year computer science students |
| Ghoniem ら：20 頂点を超えると、多くの課題で行列がノードリンク図より良い | https://doi.org/10.1109/INFVIS.2004.1 | 要旨 | when graphs are bigger than twenty vertices, the matrix-based visualization performs better than node-link diagrams on most tasks |
| 経路の探索はノードリンク図が一貫して良い | 同上 | 要旨 | Only path finding is consistently in favor of node-link diagrams |
| Yoghourdjian ら は IEEE TVCG 27(2)、2021 年 | https://doi.org/10.1109/TVCG.2020.3030459 | 書誌（Crossref） | IEEE Transactions on Visualization and Computer Graphics, 27(2), 2021 |
| Yoghourdjian ら：22 名、42 個のグラフ、25〜175 ノード、密度 3 段階 | https://arxiv.org/abs/2008.07944 | §1、p. 1 | 22 participants ... 42 small-world networks, ranging from 25 to 175 nodes with three levels of density |
| 密度は エッジ数/ノード数 で、2、4、6 | 同上 | §3、p. 4 | densities of 2, 4 and 6, where density = number of edges/number of nodes |
| 50 ノード以上で密度 6 のグラフでは、半数を超える試行で正しく答えられなかった | 同上 | §1、p. 1 | participants were unable to correctly answer in more than half of the trials |
| 密度 2 で 100 ノードを超えるグラフも同じ | 同上 | §1、p. 2 | This was also the case for graphs with a density of 2 and more than 100 nodes. |
| 認知負荷はある難しさまで上がり、その後は下がった（諦めたと考えられる） | 同上 | 要旨、p. 1 | cognitive load increased up to certain level of difficulty after which it decreased, likely because participants had given up |
| メンタルマップの保存：既存のノードとエッジの配置をなるべく変えない | https://doi.org/10.1007/978-3-642-36763-2_42 | §1、印刷 p. 475 | The placement of existing nodes and edges should change as little as possible when a change is made to the graph. |
| 以前の実験では、メンタルマップの保存に有意な効果が見られなかった | 同上 | §1、印刷 p. 475 | no significant positive effect was found between conditions that preserved the mental map and conditions that did not |
| Archambault ら は IEEE TVCG 17(4)、2011 年 | https://doi.org/10.1109/tvcg.2010.78 | 書誌（Crossref） | IEEE Transactions on Visualization and Computer Graphics, 17(4), 2011 |
| 課題はグラフの局所と全体の性質の変化を問う 5 種類 | 同上 | 要旨 | our five graph comprehension tasks |
| Archambault ら 2011：保存は誤りと応答時間にほとんど影響しなかった | https://doi.org/10.1109/tvcg.2010.78 | 要旨 | Preserving the mental map under either the animation or the small multiples condition had little influence in terms of error rate and response time. |
| Archambault & Purchase 2013：参加者は 28 名 | https://doi.org/10.1007/978-3-642-36763-2_42 | §3、印刷 p. 481 | there were twenty-eight participants used in the final results |
| 位置を探す課題で、保存した条件は有意に速く、誤りも少ない | 同上 | §4.1、印刷 p. 482 | MM produced both significantly faster response times (p < 0.001) and fewer errors (p < 0.001) than NMM |
| 要旨：位置の把握の課題で、保存は速く、誤りが少ない | 同上 | 要旨、印刷 p. 475 | preserving the mental map for the tasks tested is significantly faster and produces fewer errors |
| Amershi ら G14：更新と適応は慎重に行い、混乱させる変化を抑える | https://doi.org/10.1145/3290605.3300233 | Table 1、p. 3 | Limit disruptive changes when updating and adapting the AI system’s behaviors. |
| Fatemi ら：エンコーダーの選び方で、課題により 4.8〜61.8 % 性能が上がる | https://arxiv.org/abs/2310.04560 | 要旨、p. 1 | boost performance on graph reasoning tasks inside LLMs by 4.8% to 61.8% |
| つながったノードを答える課題で、adjacency 19.8 %、incident 53.8 % | 同上 | §3.1.1、p. 4 | adjacency achieves 19.8% accuracy and incident achieves 53.8% accuracy |
| incident は関係する情報を近くに置く | 同上 | §3.1.1、p. 4 | in close proximity, to the LLM |
| 表 1 のモデルは PaLM 62B | 同上 | Table 1、p. 5 | using PaLM 62B |
| グラフは 5〜20 ノード | 同上 | 付録 A、p. 17 | All graphs had between 5 and 20 nodes. |
| Herbst ら：Qwen-7B は json で 34 %、49 課題中 24 課題で最良 | https://arxiv.org/abs/2511.10234 | Results、p. 4 | towards the json format (34% acc., best in 24/49 tasks) |
| gpt-oss-120B は PyG 以外の全ての書式で同じ程度（88 %） | 同上 | Results、p. 4 | barring PyG, all encodings work equally well (88% acc. all) |
| GraphOmni：全てのモデルで一番良い書式とプロンプトは一つに決まらない | https://arxiv.org/abs/2504.12764 | §1、p. 2 | no single serialization or prompt works best |
| GraphOmni は 7 種類の書式と 9 種類のプロンプトを比べた | 同上 | 付録、p. 33 | seven serializations, and nine prompt |

## トレースとコンテクストの記録

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| OpenTelemetry の生成 AI の規約は semantic-conventions-genai のリポジトリーに移った | https://github.com/open-telemetry/semantic-conventions/blob/v1.45.0/docs/gen-ai/gen-ai-agent-spans.md | 本文 | GenAI semantic conventions have moved to the OpenTelemetry GenAI semantic conventions repository |
| エージェントのスパンの規約の状態は Development | https://github.com/open-telemetry/semantic-conventions-genai/blob/e6658f14c9d9ea0760825f029cb82e7673f48fab/docs/gen-ai/gen-ai-agent-spans.md | 冒頭 | **Status**: Development |
| スパンの種類は create_agent、invoke_agent、plan、execute_tool | 同上 | 目次 | Create agent span / Invoke agent client span / Invoke agent internal span / Plan span / Execute tool span |
| LLM がツールの呼出しで制御の流れを決めるときは invoke_agent | 同上 | Invoke agent internal span | `invoke_agent` when an LLM drives the control flow through tool calls |
| アプリケーションが制御の流れを決めるとき（LangGraph の StateGraph など）は invoke_workflow | 同上 | Invoke agent internal span | `invoke_workflow` when the application defines the control flow |
| 属性に gen_ai.agent.id、gen_ai.agent.name、gen_ai.conversation.id がある | 同上 | Create agent span、Invoke agent internal span の表 | gen_ai.agent.id / gen_ai.agent.name / gen_ai.conversation.id |
| 入力のメッセージ、出力のメッセージ、システムの指示、ツールの定義は Opt-In | 同上 | Invoke agent internal span の表 | gen_ai.input.messages / gen_ai.output.messages / gen_ai.system_instructions / gen_ai.tool.definitions: Opt-In |
| 入力のメッセージはモデルに送った順に記録する | 同上 | 注 [16] | Messages MUST be provided in the order they were sent to the model. |
| 外部の保存先の URI を記録する属性（_ref）もある | 同上 | gen_ai.input.messages_ref | An absolute URI identifying the input messages in external storage. |
| スパンは parent_id で親を指し、ルートのスパンは parent_id を持たない | https://opentelemetry.io/docs/concepts/signals/traces/ | Spans | Parent span ID (empty for root spans) |
| LangSmith：run は一つの作業の単位で、OpenTelemetry のスパンに当たる | https://docs.langchain.com/langsmith/observability-concepts | Runs | you can think of a run as a span |
| trace は run の木で、一つの trace は最大 25,000 run | 同上 | Traces | Each trace is limited to a maximum of 25,000 runs. |
| thread は trace の列、trajectory は入れ子を外したメッセージの列 | 同上 | Compare traces, threads, and trajectories | Tree of runs / Sequence of traces / Flat, ordered list of messages |
| Langfuse：observation を入れ子にしてアプリケーションの構造を表す | https://langfuse.com/docs/observability/data-model | Observations & Traces | They can be nested to reflect the structure of your application |
| observation の種類は event、span、generation、agent、tool、chain、retriever、evaluator、embedding、guardrail の 10 種類 | https://langfuse.com/docs/observability/features/observation-types | Available Types | event / span / generation / agent / tool / chain / retriever / evaluator / embedding / guardrail |
| trace は session にまとめられる | https://langfuse.com/docs/observability/data-model | Sessions | traces can be grouped into sessions |
| OpenInference のスパンの種類は 10 種類 | https://github.com/Arize-ai/openinference/blob/main/spec/traces.md | Span Kind | Chain, Retriever, Reranker, LLM, Embedding, Agent, Tool, Guardrail, Evaluator, or Prompt |
| LLM のスパンは入力のメッセージ（llm.input_messages）を持つ | 同上 | LLM span の例 | "llm.input_messages": [ |
| AgentOps：17 個のツールを調べた | https://arxiv.org/abs/2411.05285 | 検索の手順、p. 4 | a total of 17 tools |
| 調べた全てのツールがトレースの機能を持つ | 同上 | §3.2.6、p. 7 | All tools listed in the Table 3 have implemented tracing functionality. |
| スパンの属性：名前、開始時刻、所要時間、入出力、エラー、メトリクス、イベント、Parent ID、Links | 同上 | §4.2、p. 8–10 | Name / Start Timestamp / Duration / Attributes / Events / Parent ID / Links |
| Parent ID がスパンの階層を作る | 同上 | §4.2、p. 10 | establishing a hierarchical relationship between spans |
| エージェントのスパンには、役割（Agent Role）とペルソナ（Agent Persona）を記録する | 同上 | §4.2、p. 10 | Agent Role / Agent Persona |
| タスクのスパンには、状態（pending、in progress、completed）を記録する | 同上 | §4.2、p. 11 | The current status (e.g., pending, in progress, completed) |
| AG-UI：サブエージェントのイベントで、どのサブエージェントがどの出力を作ったかを区別する | https://docs.ag-ui.com/concepts/events | Subagent Events | so a frontend can tell which subagent produced which output |
| subagentRunId は 1 回の呼出しを指す | 同上 | Subagent Events | `subagentRunId` identifies **one invocation**, not a reusable subagent definition |
| parentSubagentRunId で入れ子を表す | https://docs.ag-ui.com/concepts/subagents | Nesting and concurrency | `parentSubagentRunId` on `SubagentStarted` links a child to its enclosing subagent |
| 状態はエージェントとフロントエンドの両方が読み、両方が変更できる | https://docs.ag-ui.com/concepts/state | Shared State Architecture | Both sides can modify the state, creating a collaborative workflow |
| STATE_SNAPSHOT は全体、STATE_DELTA は JSON Patch（RFC 6902）の差分 | 同上 | State Synchronization Methods | The `STATE_DELTA` event delivers incremental updates to the state using JSON Patch format (RFC 6902) |
| @ag-ui/core の最新版は 1.0.4 | https://registry.npmjs.org/@ag-ui/core/latest | version | 1.0.4 |
| PROV-DM：entity は固定された側面を持つもの | https://www.w3.org/TR/2013/REC-prov-dm-20130430/ | §2.1.1 | An entity is a physical, digital, conceptual, or other kind of thing with some fixed aspects |
| activity は時間をかけて起こり、entity を使い、作る | 同上 | §2.1.1 | An activity is something that occurs over a period of time and acts upon or with entities |
| generation と usage の定義 | 同上 | §2.1.1 | Generation is the completion of production of a new entity by an activity. |
| communication は、一方の activity が作った entity を他方が使うこと | 同上 | §2.1.1 | one activity using some entity generated by the other |
| derivation は既存の entity を基に新しい entity を作ること | 同上 | §2.1.2 | the construction of a new entity based on a pre-existing entity |
| agent は activity や entity の存在に責任を持つ | 同上 | §2.1.3 | An agent is something that bears some form of responsibility for an activity taking place |
| delegation は、代理として activity を行う権限と責任を agent に割り当てる | 同上 | §2.1.3 | Delegation is the assignment of authority and responsibility to an agent |
| Anthropic：本番のトレースで失敗の原因を調べ、直した | https://www.anthropic.com/engineering/multi-agent-research-system | Production reliability and engineering challenges | Adding full production tracing let us diagnose why agents failed and fix issues systematically. |
| 会話の中身を見ずに、判断のパターンとやり取りの構造を監視した | 同上 | 同上 | agent decision patterns and interaction structures ... without monitoring the contents of individual conversations |

## 階層とコンパートメントの表示

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| Johnson & Shneiderman：ツリーマップは表示領域を 100 % 使う | https://doi.org/10.1109/visual.1991.175815 | 要旨 | makes 100% use of the available display space |
| 葉の内容と階層の構造が主な関心である場合に向く | 同上 | 要旨 | best suited to hierarchies in which the content of the leaf nodes and the structure of the hierarchy are of primary importance |
| Kobsa：5 つの木の可視化と Windows Explorer を比べた | https://www.ics.uci.edu/~kobsa/papers/2004-InfoVis-kobsa.pdf | 要旨、p. 1 | five wellknown tree visualization systems, and Windows Explorer as a baseline system |
| システムと課題の種類の交互作用が有意 | 同上 | 要旨、p. 1 | an interaction between system and task type were found |
| Windows Explorer は展開できるツリーでディレクトリーの階層を表す | 同上 | §2、p. 2–3 | It employs an expandable tree structure to represent the directory hierarchy |
| 48 名を 6 つのシステムに無作為に割り当てた（被験者間） | 同上 | §3、p. 3 | 48 subjects participated in the experiment ... randomly assigned |
| 課題は 15 問、制限時間は 5 分 | 同上 | §4.2、p. 4 | the 15 tasks ... the 5-minute limit |
| 正答率は Treemap が一番高く 73.3 % | 同上 | §4.1、p. 4 | TreeMap yielded the highest number of correct answers (73.3%) |
| BeamTrees 40.8 %、Tree Viewer 41.7 % | 同上 | §4.1、p. 4 | BeamTrees (40.8%) and Tree Viewer (41.7%) |
| 時間切れは Treemap 8.1 %、Windows Explorer 10 % | 同上 | §4.1、p. 4 | lowest for Treemap (8.1%) and Windows Explorer (10%) |
| 1 問の平均時間は Windows Explorer 101.2 秒、Treemap 106.5 秒、BeamTrees 188.4 秒 | 同上 | §4.2、p. 4 | (101.2 and 106.5 seconds per task) ... BeamTrees had the highest (188.4 seconds per task) |
| Sugiyama & Misue：compound digraph は包含のエッジと隣接のエッジを持つ | https://doi.org/10.1109/21.108304 | 要旨 | compound digraphs that contain both inclusion edges and adjacency edges |
| 包含は長方形の入れ子、隣接は矢印で描く | 同上 | 要旨 | inclusion edges by the geometric inclusion among the rectangles, and adjacency edges by arrows |
| Jacquez & Simon：コンパートメント系は局所の物質収支から作る常微分方程式系 | https://doi.org/10.1137/1035003 | 要旨 | depend on local mass balance conditions give rise to systems of ordinary differential equations ... called compartmental systems |

## 操作できる画面と介入

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| AgentLens：実行のイベントから振る舞いの階層の構造を作り、要約する | https://arxiv.org/abs/2402.08995 | 要旨、p. 1 | establishes a behavior structure from raw LLMAS execution events |
| ベースラインは、過去のイベントをプレーンテキストで再生する画面 | 同上 | §7.2、p. 10 | replaying past events with plain text descriptions of agent settings and behaviors |
| 参加者は 14 名 | 同上 | §7.1、p. 10 | we recruited 14 new participants |
| 時間の単位は秒 | 同上 | Figure 9、p. 11 | Time Consuming (s) |
| T3 の時間は 92.20 → 20.00（78.3 % 減）、T4 は 81.60 → 38.17（53.2 % 減） | 同上 | §7.4.1、p. 11 | 78.3% for T3 (µAgentLens = 20.00, µbaseline = 92.20) and 53.2% for T4 (µAgentLens = 38.17, µbaseline = 81.60) |
| T6 は 180.67 → 51.29（71.6 %）で、ベースラインでは 42 % を超える参加者が完了できなかった | 同上 | §7.4.1、p. 11 | over 42% of participants notably failing to complete the task |
| AgentCoord：大量のテキストから関係や依存を取り出す認知的な負担が大きい | https://arxiv.org/abs/2404.11943 | 要旨、p. 1 | the significant cognitive effort required to extract crucial information ... from a vast amount of text-form content |
| 12 名で、AutoAgents の簡単な UI と AutoGen の Group Chat を比べた | 同上 | §6.1、p. 7 | We recruited 12 participants ... Baseline A (AutoAgents with simple UI) ... Baseline B (AutoGen in Group Chat Mode) |
| 結果を選ぶと、ほかのビューが対応する計画の情報を表示する | 同上 | §6.2.2、p. 8 | I just click it, the other views automatically show relevant strategy information |
| 多くの参加者が、結果の確認のビューが分析を助けると答えた | 同上 | §6.2.2、p. 8 | Most of the participants agreed that the Execution Result View facilitates the analysis of the execution result |
| AGDebugger：各メッセージの前にエージェントの状態のチェックポイントを取る | https://arxiv.org/abs/2503.02068 | §1、p. 2 | check-pointing agent state ... before each message is sent |
| 過去の時点に戻し、メッセージを編集して仮説を試す | 同上 | Figure 1、p. 1 | resetting the agents to earlier points in the workflow then editing messages |
| 利用者の調査は 14 名 | 同上 | §1、p. 2 | We conducted a two-part user study with 14 participants |
| 編集は 8 セッションで計 24 回、具体的な指示の追加が 14 回 | 同上 | §6.4、p. 10 | edited messages a total of 24 times ... (14/24) |
| 簡略化 5 回、計画の目標の変更 5 回 | 同上 | Figure 8、p. 10 | Add 14 / Simplify 5 / Modify 5 |
| システムプロンプトなどの設定の編集機能は誰も使わなかった | 同上 | §6.3、p. 10 | no participants used this feature |
| 正しい答えに導いた 2 名は、会話の前のほうのメッセージを編集した | 同上 | §7.1、p. 12 | editing messages towards the beginning of the conversation rather than at the end |
| AutoGen Studio はエージェントを JSON の宣言的な仕様で表す | https://arxiv.org/abs/2408.15247 | 要旨、p. 1 | a declarative (JSON-based) specification |
| ビューは build、playground、gallery の三つ | 同上 | §4.1、p. 3 | three main views |
| observe view は実行中のメッセージと行動を流して表示する | 同上 | §4.1.2、p. 3 | messages and actions performed by agents are streamed to the interface |
| LangSmith Studio は各ステップのプロンプト、ツールの呼出し、途中の状態を見せる | https://docs.langchain.com/oss/python/langgraph/studio | 冒頭 | the prompts sent to the model, tool calls and their results ... inspect intermediate states |
| LangGraph の interrupt は状態を保存し、再開を無期限に待つ | https://docs.langchain.com/oss/python/langgraph/interrupts | 冒頭 | LangGraph saves the graph state ... and waits indefinitely until you resume execution |
| thread_id が再開する状態を指す | 同上 | 冒頭 | **`thread_id` is your pointer** |
| 再開すると interrupt を呼んだノードをやり直すので、その前の副作用は冪等にする | 同上 | Side effects called before `interrupt` must be idempotent | side effects called before interrupt should (ideally) be idempotent |
| 人間が状態を見て編集してから続ける例がある | 同上 | Review and edit state | let a human review and edit part of the graph state before continuing |
| time travel は過去のチェックポイントからの replay と、状態を変えた fork | https://docs.langchain.com/oss/python/langgraph/use-time-travel | Overview | Replay ... Fork: Branch from a prior checkpoint with modified state |
| チェックポイントより後のノードは、LLM の呼出しも含めてやり直す | 同上 | Overview | Nodes after the checkpoint re-execute, including any LLM calls |
| Magentic-UI の仕組みは co-planning、co-tasking、action approval、answer verification、memory、multi-tasking | https://arxiv.org/abs/2507.22358 | §1、p. 3 | co-planning, co-tasking, action approval, answer verification, memory, and multi-tasking |
| 側面情報を持つ模擬ユーザーで、GAIA のタスク完了率が 30.3 % から 51.9 % に上がった | 同上 | §7.3、p. 19 | from a 30.3% task-completion rate to a 51.9% task-completion rate |
| 助けを求めたのは 10 % のタスク | 同上 | §7.3、p. 19 | asks for help from the simulated user in 10% of tasks |
| アクションを常に不可逆、ときに不可逆、可逆の 3 段階に分ける | 同上 | Action Guard、p. 14 | always irreversible ... maybe irreversible ... never irreversible |
| 承認の要求が多すぎると感じた参加者がいた | 同上 | §8、p. 25 | several participants found the number of requests for feedback excessive |
| セッションの状態の印は 3 種類（入力待ち、実行中、答えあり） | 同上 | 付録 Multi-tasking、p. 36 | There are three session status indicators |
| 作業、ステップ、アクションの段階で折り畳むパネルを使っても、長い履歴を追うのは負担だった | 同上 | §8、p. 25 | many qualitative study participants found it overwhelming to monitor or review long task histories |
| 12 名の SUS は 74.58 | 同上 | §7.4、p. 20 | The overall SUS score was 74.58 |
| He ら（Plan-Then-Execute）：N = 248 | https://arxiv.org/abs/2502.01390 | 要旨、p. 1 | We conducted an empirical study (𝑁= 248) |
| 計画と実行への関与の有無を 2 × 2 で比べた | 同上 | §3、p. 7 | a 2 × 2 factorial design with four experimental conditions |
| 計画の編集は edit、add、delete、split | 同上 | §3、p. 7 | edit/add/delete/split step |
| 関与は認知的な負担を増やし、計画の質を下げる場面もあった | 同上 | §1、p. 3 | user involvement can be harmful in some task contexts (e.g., user involvement reduces plan quality) |
| もっともらしい計画は誤っていても信頼を誘う | 同上 | 要旨、p. 1 | users can easily mistrust the LLM agents with plans that seem plausible |

## 画面の設計指針と評価の尺度

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| Shneiderman：概要を先に、ズームとフィルター、詳細は必要なときに | https://www.cs.umd.edu/~ben/papers/Shneiderman1996eyes.pdf | 要旨、p. 1 | overview first, zoom and filter, then details on demand |
| データ型は 7 種類（木とネットワークを含む）、タスクは 7 種類 | 同上 | 要旨、p. 1 | seven data types ... and seven tasks (overview, Zoom, filter, details-on-demand, relate, history, and extracts) |
| history は undo のために操作の履歴を残す | 同上 | §3、p. 2 | History: Keep a history of actions to support undo |
| ANSI/ISA-101.01-2015 の §6.3 は表示の階層で、Level 1〜4 の表示の例がある | https://www.grahamnasby.com/files_publications/ANSI-ISA-101-01-2015_TOC-excerpt.pdf | 目次、p. 7–8 | 6.3 Display Hierarchy ... Figure 3 - Sample Level 1 Display ... Figure 6 - Sample Level 4 Display |
| 規格の目的の一つは、異常を検知し、診断し、対応する力を上げること | 同上 | Introduction、p. 9 | improve the user’s abilities to detect, diagnose, and properly respond to abnormal situations |
| Amershi ら：18 のガイドラインを、49 名の実務者が 20 の製品で確かめた | https://doi.org/10.1145/3290605.3300233 | 要旨、p. 1 | a user study with 49 design practitioners who tested the guidelines against 20 popular AI-infused products |
| G9：AI が誤ったときに、編集、修正、回復を容易にする | 同上 | Table 1、p. 3 | Make it easy to edit, refine, or recover when the AI system is wrong. |
| G11：システムがなぜそうしたかを説明できるようにする | 同上 | Table 1、p. 3 | Make clear why the system did what it did. |
| G17：AI が何を監視し、どう振る舞うかを利用者が全体で設定できるようにする | 同上 | Table 1、p. 3 | Allow the user to globally customize what the AI system monitors and how it behaves. |
| Horvitz：利用者が自動の機能を直接起動し、止められるようにする | https://erichorvitz.com/chi99horvitz.pdf | Principles、p. 2 | (6) Allowing efficient direct invocation and termination. |
| エージェントと利用者が共同で結果を仕上げる仕組み | 同上 | Principles、p. 2 | (9) Providing mechanisms for efficient agent−user collaboration to refine results. |
| 最近のやり取りの作業記憶を保つ | 同上 | Principles、p. 2 | (11) Maintaining working memory of recent interactions. |
| 原則は 12 項目 | 同上 | Principles、p. 1–2 | (1) ... (12) Continuing to learn by observing. |
| Nielsen #1：システムの状態を、適切なフィードバックで常に知らせる | https://www.nngroup.com/articles/ten-usability-heuristics/ | #1 Visibility of System Status | The design should always keep users informed about what is going on, through appropriate feedback |
| Nielsen #3：誤った操作から抜け出す出口を用意する | 同上 | #3 User Control and Freedom | Users often perform actions by mistake. |
| 10 のヒューリスティックは 1994 年から変わっていない | 同上 | 本文 | the 10 heuristics themselves have remained relevant and unchanged since 1994 |
| Vicente & Rasmussen：EID は SRK の分類に基づく | https://doi.org/10.1109/21.156574 | 要旨 | based on the skills, rules, and knowledge taxonomy of cognitive control |
| SBB の原則：表示の上で直接操作できるようにする | https://backend.orbit.dtu.dk/ws/files/158017888/SMC.PDF | §A The Principles、p. 23 | the operator should be able to act directly on the display |
| RBB の原則：作業対象の制約と画面の手掛かりを一対一に対応させる | 同上 | §A、p. 24 | Provide a consistent one-to-one mapping between the work domain constraints and the cues or signs provided by the interface |
| KBB の原則：抽象化階層で作業対象を表し、外に出したメンタルモデルにする | 同上 | §A、p. 26 | Represent the work domain in the form of an abstraction hierarchy to serve as an externalized mental model |
| Endsley 1995a：注意とワーキングメモリーが状況認識を制限する | https://doi.org/10.1518/001872095779049543 | 要旨 | attention and working memory are presented as critical factors limiting operators |
| Endsley 1995b：シミュレーションを一時止めて問い合わせる方法は、行動を妨げなかった | https://doi.org/10.1518/001872095779049499 | 要旨 | the query technique is not intrusive on normal subject behavior during the trial |
| 問い合わせの方法は、作業を一時的に中断して状況認識を尋ねる | 同上 | 要旨 | a simulation of the operational tasks be momentarily interrupted in order to query operators |
| SAGAT は状況認識の客観的な測り方で、戦闘機の操縦席向けに作られた | https://ntrs.nasa.gov/citations/19950007634 | 要旨 | The Situation Awareness Global Assessment Technique (SAGAT) is an objective measure of situation awareness |
| Mercado ら：参加者は異種の無人機の操作者として、複数の無人機に指示を出した | https://doi.org/10.1177/0018720815621206 | 要旨 | Participants played the role of a heterogeneous unmanned vehicle (UxV) operator |
| Mercado ら：透明性のレベルを 3 段階で比べた（被験者内） | https://doi.org/10.1177/0018720815621206 | 要旨 | A within-subjects design with three levels of agent transparency |
| 透明性を上げると成績、信頼、使いやすさが上がった | 同上 | 要旨 | operator performance, trust, and perceived usability increased as a function of transparency level |
| 作業負荷と応答時間は増えなかった | 同上 | 要旨 | participants' workload did not increase as a function of transparency |
| SUS は 10 項目 | https://hell.meiert.org/core/pdf/sus.pdf | p. 3 | a simple, ten-item scale |
| SUS の計算：奇数の項目は（位置 − 1）、偶数の項目は（5 − 位置）、合計に 2.5 を掛ける | 同上 | Scoring SUS、p. 5 | Multiply the sum of the scores by 2.5 to obtain the overall value of SU. |
| SUS の範囲は 0〜100 | 同上 | Scoring SUS、p. 5 | SUS scores have a range of 0 to 100. |
| NASA-TLX は 6 つの下位尺度の重み付き平均 | https://ntrs.nasa.gov/citations/20000021488 | §1、p. 7 | a weighted average of ratings on six subscales |
| 6 つの尺度の一対比較は 15 通り | 同上 | §2.2、p. 9 | There are 15 possible pair-wise comparisons of the six scales |
| 各尺度は 0〜100 を 5 刻みで評価する | 同上 | §2.3、p. 10 | divide the scale from 0 to 100 in increments of 5 |
| 重み付きの評価の和を 15 で割る | 同上 | §2.4、p. 10 | The sum of the weighted ratings for each task is divided by 15 |

## 書誌

ドキュメントに書いた年と発表先の出典である。

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| StateFlow は Wu ら、COLM 2024 | https://arxiv.org/abs/2403.11322 | p. 1 の上部 | Published as a conference paper at COLM 2024 |
| Magentic-One は 2024 年の arXiv | https://arxiv.org/abs/2411.04468 | arXiv の番号 | arXiv:2411.04468 |
| Harel は Communications of the ACM 31(5)、1988 年 | https://doi.org/10.1145/42411.42414 | 書誌（Crossref） | Communications of the ACM, 31(5), 1988 |
| Purchase は Lecture Notes in Computer Science、1997 年 | https://doi.org/10.1007/3-540-63938-1_67 | 書誌（OpenAlex） | Lecture notes in computer science, 1997 |
| Ghoniem ら は IEEE InfoVis 2004、pp. 17–24 | https://doi.org/10.1109/INFVIS.2004.1 | 書誌（bibbase） | IEEE Symposium on Information Visualization, 2004, 17–24 |
| Fatemi ら は arXiv 2310.04560 | https://arxiv.org/abs/2310.04560 | p. 1 | arXiv:2310.04560v1 [cs.LG] 6 Oct 2023 |
| Herbst ら は 2025 年 11 月の arXiv | https://arxiv.org/abs/2511.10234 | arXiv の番号 | arXiv:2511.10234 |
| AgentOps は Dong ら、2024 年 12 月 | https://arxiv.org/abs/2411.05285 | p. 1 | Liming Dong, Qinghua Lu, Liming Zhu; December 3, 2024 |
| AgentLens は Lu ら、2024 年 2 月 | https://arxiv.org/abs/2402.08995 | p. 1 | Jiaying Lu ...; arXiv:2402.08995v1 [cs.HC] 14 Feb 2024 |
| AgentCoord は Pan ら、2024 年 4 月 | https://arxiv.org/abs/2404.11943 | p. 1 | Bo Pan ...; arXiv:2404.11943v1 [cs.HC] 18 Apr 2024 |
| He ら は CHI ’25 | https://arxiv.org/abs/2502.01390 | p. 1 | CHI ’25, Yokohama, Japan |
| AGDebugger は CHI ’25 | https://arxiv.org/abs/2503.02068 | p. 1 | CHI ’25, Yokohama, Japan |
| Johnson & Shneiderman は Visualization ’91 | https://doi.org/10.1109/visual.1991.175815 | DOI | 10.1109/visual.1991.175815 |
| Kobsa は InfoVis 2004 | https://www.ics.uci.edu/~kobsa/papers/2004-InfoVis-kobsa.pdf | p. 1 の脚注 | Proceedings of InfoVis 2004, IEEE Symposium on Information Visualization |
| Sugiyama & Misue は IEEE Trans. SMC、1991 年 | https://doi.org/10.1109/21.108304 | 書誌（OpenAlex） | IEEE Transactions on Systems Man and Cybernetics, 1991 |
| Jacquez & Simon は SIAM Review、1993 年 | https://doi.org/10.1137/1035003 | 書誌（Crossref） | SIAM Review, 1993 |
| Shneiderman は 1996 年の IEEE の会議録 | https://www.cs.umd.edu/~ben/papers/Shneiderman1996eyes.pdf | p. 1 の脚注 | 0-8186-7469-5/96 $05.00 © 1996 IEEE |
| Amershi ら は CHI 2019 | https://doi.org/10.1145/3290605.3300233 | p. 1 | CHI 2019, May 4–9, 2019, Glasgow, Scotland Uk |
| Horvitz は CHI ’99 | https://doi.org/10.1145/302979.303030 | 書誌（Crossref） | CHI '99, 1999 |
| Vicente & Rasmussen は IEEE Trans. SMC、1992 年 | https://doi.org/10.1109/21.156574 | 書誌（OpenAlex） | IEEE Transactions on Systems Man and Cybernetics, 1992 |
| Brooke の SUS は Usability Evaluation in Industry、1996 年 | https://doi.org/10.1201/9781498710411-35 | 書誌（Crossref） | Usability Evaluation In Industry, 1996 |
| Endsley 1995a と 1995b は Human Factors、1995 年 | https://doi.org/10.1518/001872095779049543 | 書誌（OpenAlex） | Toward a Theory of Situation Awareness in Dynamic Systems, 1995 / Measurement of Situation Awareness in Dynamic Systems, 1995 |
| Mercado ら は Human Factors、2016 年 | https://doi.org/10.1177/0018720815621206 | 書誌（OpenAlex） | Human Factors, 2016 |

## 既存の調査で扱ったもの

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| Anthropic の記事のサブエージェントへの指示の書き方 | docs/translation/survey/split-translation.md | 「マルチエージェントでの入力の分け方と指示」の「Anthropic の2つの記事」 | サブエージェントへの指示には、目的、出力の形式、使うツールと情報源、担当の範囲の4つを書く |
| サブエージェントは成果をファイルに書き、親にはその場所を返す | docs/translation/survey/split-translation.md | 「マルチエージェントでの入力の分け方と指示」の「Anthropic の2つの記事」 | サブエージェントは成果をファイルに書き、親にはそのファイルの場所を返す |
| PostToolUse と Stop のフックは理由を付けて Claude に返せる | docs/survey/04_verifiers_and_context.md（git のインデックス） | 「6 Claude Code のフックの仕組み」 | Stop フックで `"decision": "block"` を返すと Claude は停止せず、`reason` に従って続ける |

## 1回目のレビューの後に足した記録

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| task ledger は全体の計画を持つ | https://arxiv.org/abs/2411.04468 | §4.1、p. 6 | the outer loop maintains the task ledger, which contains the overall plan |
| task ledger には事実と推測も書く | 同上 | §4.1、p. 6 | given or verified facts, facts to look up ... and educated guesses |
| プロンプターは決まったプロンプトを返す関数 | https://arxiv.org/abs/2403.11322 | §3.1、p. 4 | a prompter function that returns a static prompt |
| classDef は開始と終了の状態にも適用できない | https://github.com/mermaid-js/mermaid/blob/mermaid%4012.3.0/packages/mermaid/src/docs/syntax/stateDiagram.md | Styling with classDefs | Cannot be applied to start or end states |
| 配置の既定値は `elk` という設定の値 | https://github.com/mermaid-js/mermaid/blob/mermaid%4012.3.0/packages/mermaid/src/schemas/config.schema.yaml | layout | default: 'elk' |
| XES は eXtensible Event Stream の略 | https://www.xes-standard.org/ | トップページ | eXtensible Event Stream (XES) |
| Yoghourdjian らの課題は、2 ノードの間の最短経路の長さを答える | https://arxiv.org/abs/2008.07944 | §1、p. 1 | 22 participants found the length of the shortest path between two nodes |
| Ghoniem らの評価は 7 種類の一般的な課題 | https://doi.org/10.1109/INFVIS.2004.1 | 要旨 | This evaluation bears on seven generic tasks |
| Archambault & Purchase の位置の課題：最初の時点で示したノードの位置を最後の時点で答える | https://doi.org/10.1007/978-3-642-36763-2_42 | §3、印刷 p. 480 | determine the location of all nodes in the final timeslice |
| 経路の課題：最初の時点で示した経路を最後の時点で答える | 同上 | §4.2、印刷 p. 482 | identify a path in the final timeslice of a dynamic graph, the path having been indicated in the first timeslice |
| 経路の課題でも、保存した条件は有意に速く、誤りも少ない | 同上 | §4.2、印刷 p. 482 | MM produced both significantly faster response times (p < 0.001) and fewer errors (p < 0.001) than NMM |
| Archambault & Purchase は Lecture Notes in Computer Science（Graph Drawing）、2013 年 | 同上 | 書誌（Crossref） | Lecture Notes in Computer Science, Graph Drawing, 2013 |
| Fatemi ら の式 A = f(g(G), q(Q)) | https://arxiv.org/abs/2310.04560 | §2.1、式 (1)、p. 2 | A = f(g(G), q(Q)) |
| Kobsa の課題はディレクトリーの階層の構造と、ファイルとディレクトリーの属性 | https://www.ics.uci.edu/~kobsa/papers/2004-InfoVis-kobsa.pdf | 要旨、p. 1 | Subjects performed tasks relating to the structure of a directory hierarchy, and to attributes of files and directories |
| システムと課題の種類の効果も有意 | 同上 | 要旨、p. 1 | Significant system and task type effects and an interaction between system and task type were found |
| ツリーマップは階層を一つの長方形の領域に敷き詰める | https://doi.org/10.1109/visual.1991.175815 | 要旨 | mapping the full hierarchy onto a rectangular region in a space-filling manner |
| AgentLens の T3 と T4 は複数のエージェントの分析 | https://arxiv.org/abs/2402.08995 | §7.4.1、p. 11 | Multi-agent analysis (T3 - T4) |
| T5 と T6 は行動の原因の分析 | 同上 | §7.4.1、p. 11 | Behavior Cause analysis (T5 - T6) |
| 長い履歴の監視を負担と感じたのは多くの参加者 | https://arxiv.org/abs/2507.22358 | §8、p. 25 | many qualitative study participants found it overwhelming |
| 模擬ユーザーは co-planning で計画への意見を返す | 同上 | §7.3、p. 19 | During co-planning, Magentic-UI takes feedback from this simulated user to improve its plan. |
| 模擬ユーザーの一つは、各タスクの補足情報（side information）を持つ | 同上 | §7.3、p. 19 | the user has access to side information about each task |
| He ら：計画と実行への関与は、ユーザーに高い認知負荷をかける | https://arxiv.org/abs/2502.01390 | §1、p. 3 | user involvement in the planning and execution poses a high cognitive load on users |
| Mercado ら：応答時間も透明性で増えなかった | https://doi.org/10.1177/0018720815621206 | 要旨 | response time did not increase as a function of transparency |
| SUS は System Usability Scale | https://hell.meiert.org/core/pdf/sus.pdf | 要旨、p. 1 | the System Usability Scale (SUS) |
| NASA-TLX は NASA Task Load Index | https://ntrs.nasa.gov/citations/20000021488 | §1、p. 7 | The NASA Task Load Index |
| SAGAT は Situation Awareness Global Assessment Technique | https://ntrs.nasa.gov/citations/19950007634 | 要旨 | The Situation Awareness Global Assessment Technique (SAGAT) |
| PROV-DM は PROV Data Model | https://www.w3.org/TR/2013/REC-prov-dm-20130430/ | 表題 | PROV-DM: The PROV Data Model |
| Anthropic の開発者がトレースで失敗の原因を調べた | https://www.anthropic.com/engineering/multi-agent-research-system | Production reliability and engineering challenges | Adding full production tracing let us diagnose why agents failed |
| 抽象化階層は作業対象の制約を段階に分けた枠組みで、プロセス制御では目的（Functional Purpose）から始まる 5 段階 | https://backend.orbit.dtu.dk/ws/files/158017888/SMC.PDF | §II、p. 9 | five levels of constraint have been found to be useful for describing process control systems: the purposes for which the system was designed (Functional Purpose) |

## 2回目のレビューの後に足した記録

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| Region は直交する Region と並行に動ける | https://www.omg.org/spec/UML/2.5.1/PDF | §14.2.3.2、印刷 p. 307 | may execute concurrently with its orthogonal Regions |
| PyG は、グラフを Python のコードで書く書式の一つ | https://arxiv.org/abs/2511.10234 | Introduction、p. 2 | edge list in plain text, in json format, or as Python code in NetworkX or PyG |
| interrupt は、それを呼んだノードを最初から実行し直して再開する | https://docs.langchain.com/oss/python/langgraph/interrupts | Side effects called before `interrupt` must be idempotent | Because interrupts work by re-running the nodes they were called from |
| Ghoniem らの比較は、行列による図とノードリンク図 | https://doi.org/10.1109/INFVIS.2004.1 | 要旨 | matrix-based representations and node-link diagrams |

## 3回目のレビューの後に足した記録

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| Γ* はコンテクストの履歴で、生成したメッセージの列 | https://arxiv.org/abs/2403.11322 | §3.1、p. 3 | We further define context history to be Γ∗, which is a list of messages that have been generated. |
| adjacency は、エッジを (i, j) の組で並べる書き方 | https://arxiv.org/abs/2310.04560 | Figure 2、p. 4 | The edges in G are: (0, 1) (0, 2) … (6, 7) (7, 8). |
| incident は、ノードごとにつながったノードを並べる書き方 | 同上 | Figure 2、p. 4 | Node 0 is connected to nodes 1, 2. |
| LangGraph の interrupt では、チェックポインターがグラフの状態を書き込む | https://docs.langchain.com/oss/python/langgraph/interrupts | 冒頭 | the checkpointer writes the exact graph state so you can resume later |
| NASA-TLX の重みは、一対比較で各尺度が選ばれた回数 | https://ntrs.nasa.gov/citations/20000021488 | §2.2、p. 9 | The number of times that each factor is selected is tallied. |
| AgentOps が調べたのは、AgentOps に関わるツール（製品） | https://arxiv.org/abs/2411.05285 | 要旨、p. 1 | a systematic mapping study of existing AgentOps tools |

## 4回目のレビューの後に足した記録

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| べき等は、同じ操作を何度実行しても、初回より後に結果が変わらないこと | https://docs.langchain.com/oss/python/langgraph/interrupts | Side effects called before `interrupt` must be idempotent | idempotency means that the same operation can be applied multiple times without changing the result beyond the initial execution |
| AgentOps の論文は、LLM のエージェントの観測可能性を扱う | https://arxiv.org/abs/2411.05285 | 表題、p. 1 | AGENTOPS: ENABLING OBSERVABILITY OF LLM AGENTS |
| Kobsa の比較で、正答率は TreeMap が 6 つのシステムの中で一番高い | https://www.ics.uci.edu/~kobsa/papers/2004-InfoVis-kobsa.pdf | §4.1、p. 4 | TreeMap yielded the highest number of correct answers (73.3%) |
