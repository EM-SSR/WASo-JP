# 出典の記録：エージェントの組織と通信

docs/society/survey/organization.md に書いた数値と主張の出典である。1行に1件を書く。位置の「PDF p.」は、取得した PDF のページの番号である。

## 仲介する仕組みを通すやり取り

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| Eugster らは、やり取りの方式を空間、時間、同期の三つの切り離しで比べた | https://doi.org/10.1145/857076.857078 | §2、Table I | "decoupling in time, space and synchronization between producers and consumers of information." |
| 空間の切り離しでは、送り手と受け手は互いを知らない | 同上 | §2 | "Space decoupling: the interacting parties do not need to know each other." |
| 時間の切り離しでは、両者が同時に動いている必要がない | 同上 | §2 | "Time decoupling: the interacting parties do not need to be actively participating in the interaction at the same time." |
| 同期の切り離しでは、送り手は送った後に止まらない | 同上 | §2 | "Synchronization decoupling: publishers are not blocked while producing events, ..." |
| 直接の送信は空間なし、時間なし、同期は送り手の側だけ | 同上 | Table I | Message Passing: No / No / Producer-side |
| タプルスペースは空間あり、時間あり、同期は送り手の側だけ | 同上 | Table I | Tuple Spaces: Yes / Yes / Producer-side |
| publish-subscribe は三つとも切り離す | 同上 | Table I | Publish/Subscribe: Yes / Yes / Yes |
| publish-subscribe は話題か内容の条件で購読する | 同上 | §4（Topic-based、Content-based） | "topic-based, content-based and type-based" |
| Linda では out() で書き、in() で取り出し、read() で取り出さずに読む | https://doi.org/10.1145/2363.2433 | §2.1、PDF p.3 | "out( ) adds a tuple to TS, in( ) withdraws one, and read( ) reads one without withdrawing it." |
| Linda では受け手も送り手も互いを知らない | 同上 | §2.3、PDF p.6 | "just as the receiver has no prior knowledge about the sender, the sender has none about the receiver." |
| 組は in() で取り出されるまで残る | 同上 | §2.3、PDF p.7 | "A tuple added to TS by out( ) remains in TS until it is removed by in( )." |
| Salemi らは、名前で任せる master-slave と、黒板に掲示して名乗り出る構成を比べた | https://arxiv.org/abs/2510.01285 | 要旨、§4.1 | "a central agent posts requests to a shared blackboard, and autonomous subordinate agents ... volunteer to respond" |
| Salemi らの課題はデータサイエンスのデータ探索である | https://arxiv.org/abs/2510.01285 | 題名 | "LLM-based Multi-Agent Blackboard System for Information Discovery in Data Science" |
| Salemi らは黒板を Erman ら 1980 から引く（二次引用） | https://arxiv.org/abs/2510.01285 | §3 | "inspired by blackboard systems (Erman et al., 1980)" |
| master-slave は名前を指定してサブエージェントに任せる | 同上 | §4.1 | "the agent directly invokes sub-agents ... by referencing their names and assign task to them." |
| Gemini 2.5 Pro のマクロ平均：master-slave 24.01 %、黒板 28.53 % | 同上 | Table 1 | 24.01% / 28.53% |
| Claude 4 Opus のマクロ平均：master-slave 27.63 %、黒板 31.43 % | 同上 | Table 1 | 27.63% / 31.43% |
| 最良の基準との相対の改善は 13〜57 % | 同上 | 要旨 | "achieving 13%–57% relative improvements in end-to-end success" |
| Salemi らの黒板では、全てのヘルパーが要求を読み、応答を使うかは主エージェントが決める | 同上 | §3 | "the main agent then decides whether to use or ignore the provided information." |
| 主エージェントの行動の上限を 2 から 10 に増やすと成績が上がった | 同上 | §4.2 | "we vary it across 2, 4, 6, 8, 10 ... increasing the action budget improves performance." |
| LbMAS は MATH で 72.60 %、トークン 4,721,489 | https://arxiv.org/abs/2507.01701 | Table 3 | LbMAS: 4,721,489 / 72.60 |
| ほかの MAS は6種（EoT、MP、Chateval、GPTSwarm、AFlow、MaAS） | 同上 | Table 3 | 6 行 |
| LbMAS のトークンは2番目に少ない（最少は MP の 2,171,890） | 同上 | Table 3 | MP: 2,171,890 / 65.80 |
| AFlow は 16,697,032 トークンで 69.25 % | 同上 | Table 3 | AFlow: 16,697,032 / 69.25 |
| ほかの MAS の MATH の正答率は全て 72.60 % より低い | https://arxiv.org/abs/2507.01701 | Table 3 | EoT 60.40、MP 65.80、Chateval 70.20、GPTSwarm 67.25、AFlow 69.25、MaAS 70.77 |
| 制御ユニットのない構成では、各エージェントが応答するかを自分で決める | 同上 | §4.5 | "The agents are instructed to determine on their own whether to respond to the current content on the blackboard without the control unit." |
| MATH で制御ユニットあり 72.60 % と 4,721,489、なし 72.80 % と 13,858,631 | 同上 | Table 5 | 72.60 / 4,721,489；72.80 / 13,858,631 |
| 制御ユニットを使うとトークンは 0.22〜0.34 倍になる（MMLU 5,074,931 対 18,829,644、GPQA 2,984,204 対 13,325,826） | 同上 | Table 5 | 比は 0.27、0.22、0.34 |
| MMLU と GPQA の正答率の差は 1 ポイント未満 | https://arxiv.org/abs/2507.01701 | Table 5 | MMLU 85.17 対 85.52、GPQA 54.04 対 53.53 |
| LbMAS は公開の領域を全員が読み、非公開の領域で一部のエージェントが議論する | 同上 | §3 | "the former stores dialogues and knowledge that all agents can see, and the latter allows particular agents to debate or self-reflect." |
| LbMAS は制御ユニットが次に動くエージェントを選ぶ | 同上 | §3 | "the control unit iteratively selects agents from agent group to contribute to the blackboard." |
| MetaGPT は共有メッセージプールと役割ごとのサブスクリプションを使う | https://arxiv.org/abs/2308.00352 | §3.2 | "we introduce a shared message pool that allows all agents to exchange messages directly." |
| MetaGPT は役割のプロファイルで購読し、前提がそろうと動く | 同上 | §3.2 | "an agent activates its action only after receiving all its prerequisite dependencies." |
| MetaGPT のエージェントは、役割のプロファイルで追う情報を選ぶ | https://arxiv.org/abs/2308.00352 | §3.2 | "They can select information to follow based on their role profiles." |
| MetaGPT の全てのエージェントはプールのメッセージを読める | https://arxiv.org/abs/2308.00352 | §3.2 | "These agents not only publish their structured messages in the pool but also access messages from other entities transparently." |
| MetaGPT の論文に、直接の送信と比べた実験はない | https://arxiv.org/abs/2308.00352 | §3.2、§4 | 共有メッセージプールの利点は §3.2 で説明だけされ、§4 の実験は MetaGPT 全体と他のシステムの比較とアブレーション（役割、実行のフィードバック）である |
| Kim らは、黒板は構造化したメッセージを前提にし、LLM エージェントにそのまま当てはめにくいと書く | https://arxiv.org/abs/2512.08296 | §3.1、PDF p.8 | "Classical coordination mechanisms such as blackboard systems assume structured message formats rather than natural language, limiting their direct applicability to LLM-based agents." |
| タプルスペースを LLM で比べた研究は見つからなかった | 調査の範囲（log の作業記録） | — | — |
| Contract Net は全体、一部、1ノードへの送り方を選び、宛先にないノードは読み飛ばせる | https://doi.org/10.1109/TC.1980.1675516 | PDF p.3 | "A task announcement can be addressed to all nodes in the net (general broadcast), to a subset of nodes (limited broadcast), or to a single node (point-to-point)." |
| 宛先にないノードは告知を無視できる | 同上 | PDF p.3 | "allowing nonaddressed nodes to ignore task announcements" |
| AutoGen の GroupChat ではマネージャーが話し手を選び、発言を放送する | https://arxiv.org/abs/2308.08155 | §3 A5 | "dynamically selecting a speaker, collecting responses from the selected speaker, and broadcasting the message" |
| GroupChat の参加者は同じコンテクストを共有する | 同上 | §3 A5 | "participating agents share the same context" |
| AMELI は電子制度のミドルウェアである | https://www.iiia.csic.es/media/filer_public/b8/a0/b8a0f2a8-6ab7-49af-a6b8-597b95af9c18/iiia-2004-896.pdf | 題名、要旨 | "AMELI: An Agent-based Middleware for Electronic Institutions" |
| KQML は Knowledge Query and Manipulation Language の略である | https://research.cs.umbc.edu/kqml/papers/kqmlacl.pdf | 要旨 | "This paper describes the design of and experimentation with the Knowledge Query and Manipulation Language (KQML)" |
| FIPA は Foundation for Intelligent Physical Agents の略である | https://www.ppgia.pucpr.br/~fabricio/ftp/Aulas/Mestrado/AS/Aula3/SC00061G_FIPA_ACL.pdf | 表紙 | FOUNDATION FOR INTELLIGENT PHYSICAL AGENTS |
| ACL は Agent Communication Language の略である | docs/society/prompts/topics/organization.md | 「メッセージに持たせる項目」 | Foundation for Intelligent Physical Agents（FIPA）の Agent Communication Language（ACL） |
| LbMAS は LLM の黒板の MAS である | https://arxiv.org/abs/2507.01701 | §3 | "we implement LbMAS to include an agent generation module in addition to the three general components of bMAS" |
| NLSOM は自然言語による心の社会である | https://arxiv.org/abs/2305.17066 | §1 | "We refer to such SOMs as natural-language SOMs, or NLSOMs." |
| MAST はマルチエージェントシステムの失敗の分類である | https://arxiv.org/abs/2503.13657 | 要旨 | "we build the first Multi-Agent System Failure Taxonomy (MAST)." |
| MCP の勧めは SHOULD で書かれている | https://modelcontextprotocol.io/specification/latest/server/tools | Security Considerations | "Clients SHOULD:" |
| 検閲は、送る前の文章を校正者が読み、違反を挙げて差し戻す仕組みである | docs/society/prompts/surveyor.md | 「検閲と状態の可視化の要件」 | 検閲は、送る前の文章を校正者が読み、ルールの違反を挙げて差し戻す仕組みである。 |
| 強いルールは禁止する語と言い回しを定め、ルールベースで判定できる | docs/society/prompts/surveyor.md | **強いルール** | ルールベースのエージェントでも検出できる程度のものとする。 |
| 弱いルールはジャーゴン、近いルールはまとまりのない散文、遠いルールは神ファイルを扱う | docs/society/prompts/surveyor.md | **弱いルール**、**近いルール**、**遠いルール** | 校正者はジャーゴンを指摘し、文脈の飛躍は許す。／校正者は、まとまりのない散文を指摘する。／校正者は、全てを詰め込んだファイル（神ファイル）を指摘する。 |
| 強いルール以外の三つのルールは LLM の校正者が判定する | docs/society/prompts/surveyor.md | **弱いルール** | 弱いルールの校正は、校正者の主な仕事である。 |
| A2A は Agent2Agent プロトコルである | docs/society/prompts/topics/organization.md | 「メッセージに持たせる項目」 | Agent2Agent プロトコル（A2A） |
| エージェントは自分の governor としか通信できない | https://www.iiia.csic.es/media/filer_public/b8/a0/b8a0f2a8-6ab7-49af-a6b8-597b95af9c18/iiia-2004-896.pdf | §4 | "Since external agents can only communicate with their governors, ..." |
| エージェントごとに governor が1体付き、エージェントの参加を仲介する | AMELI | §4 | "Governor (G). Each one is devoted to mediating the participation of an external agent within the institution. There is one governor per participating agent." |
| シーンマネージャーが発言をシーンの仕様で検査し、正しければ宛先の governor に送り、実行の情報を更新する | 同上 | §5.2.1 | "the scene manager checks whether it is valid according to the scene specification and the execution information." |
| 正しくない発言は送り手に失敗を返す | 同上 | §5.2.1 | "Otherwise, if the illocution is not correct, the agent is informed about the failed action." |
| KQML のルーターは内容の欄を読まない | https://research.cs.umbc.edu/kqml/papers/kqmlacl.pdf | §KQML Routers | "The router never looks at the content fields of the messages it handles." |
| KQML のルーターは performative とその引数で送り先を決める | 同上 | §KQML Routers | "It relies on the KQML performatives and its arguments." |
| FIPA の仲介では、仲介するエージェントが conversation-id、reply-with、sender などを記録する | https://www.ppgia.pucpr.br/~fabricio/ftp/Aulas/Mestrado/AS/Aula3/SC00037J_FIPA_Performativas_Spec.pdf | §3.14 Proxy | "the brokerage agent ... must record some parameters, for example, conversation-id, reply-with, sender, etc.) of the received proxy message to forward back the reply message(s) from the target agents to the corresponding requester agent" |
| この仲介は brokering と呼ばれる（protocol が fipa-brokering） | https://www.ppgia.pucpr.br/~fabricio/ftp/Aulas/Mestrado/AS/Aula3/SC00037J_FIPA_Performativas_Spec.pdf | §3.14 Proxy | "In the case of a brokering request (that is, the protocol parameter is set to fipa-brokering), ..." |
| Huang らの Inspector は全てのメッセージを途中で受け取り、誤りを直す | https://arxiv.org/abs/2408.00989 | §5、PDF p.8 | "an additional agent that intercepts all messages spread among agents, checks for errors, and corrects them." |
| MCP はクライアントに、サーバーを呼ぶ前にツールの入力をユーザーに見せることを勧める | https://modelcontextprotocol.io/specification/latest/server/tools | Security Considerations | "Show tool inputs to the user before calling the server" |
| MCP はクライアントに、結果を LLM に渡す前に検証することを勧める | 同上 | Security Considerations | "Validate tool results before passing to LLM" |
| MCP はクライアントに、監査のためにツールの使用をログに残すことを勧める | 同上 | Security Considerations | "Log tool usage for audit purposes" |
| Erman ら 1980 と Nii 1986 は二次引用である | https://arxiv.org/abs/2507.01701 | §2 | "The interaction among knowledge sources occurs only through changes on the blackboard (Nii, 1986)." |

## 組織と役割

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| MetaGPT の5役 | https://arxiv.org/abs/2308.00352 | §3.1 | "Product Manager, Architect, Project Manager, Engineer, and QA Engineer" |
| MetaGPT は SOP に従って順に動く | 同上 | §3.1 | "we follow SOP in software development, which enables all agents to work in a sequential manner." |
| MetaGPT は対話でなく文書と図で渡す | 同上 | §3.2 | "agents in MetaGPT communicate through documents and diagrams (structured outputs) rather than dialogue." |
| ChatDev の5役 | https://arxiv.org/abs/2307.07924 | §4 | "assigning specific roles like CEO, CTO, programmer, reviewer, and tester." |
| ChatDev は設計、コーディング、テストの3段階を chat chain でつなぐ | 同上 | §2 | "three sequential phases: design, coding, and testing." |
| ChatDev は前の段階の結論だけを次に渡す | 同上 | §2 | "the chat chain only transmits the solutions from previous phases as long-term memories" |
| AutoGen は会話できるエージェントと自動返信で会話を進める | https://arxiv.org/abs/2308.08155 | §2 | "Unified interfaces and auto-reply mechanisms for automated agent chat." |
| CAMEL は AI ユーザーと AI アシスタントが inception prompting で互いに指示する | https://arxiv.org/abs/2303.17760 | §3 | "AI assistant and AI user prompt each other automatically in a loop until termination." |
| MetaGPT のアブレーション：エンジニアのみ 実行できる度合い 1.0、修正 10、0.915 ドル | https://arxiv.org/abs/2308.00352 | Table 3 | 1 / 83.0 / $0.915 / 10 / 1.0 |
| MetaGPT のアブレーション：4役 実行できる度合い 4.0、修正 2.5、1.385 ドル | 同上 | Table 3 | 4 / 191.0 / $1.385 / 2.5 / 4.0 |
| Revisions は人の修正のコストである | https://arxiv.org/abs/2308.00352 | Table 3 の説明 | "'Revisions' refers to 'Human Revision Cost'." |
| 実行できる度合いは 4 が満点 | 同上 | §4.2 | "MetaGPT achieves a score of 3.75, which is very close to 4 (flawless)." |
| GPT-Engineer の品質 0.1419、ChatDev 0.3953 | https://arxiv.org/abs/2307.07924 | Table 1 | 0.1419 / 0.3953 |
| GPT-Engineer は単一のエージェントの方式である | 同上 | §4 | "GPT-Engineer (Osika, 2023) is a fundamental single-agent approach" |
| トークンは GPT-Engineer 7,182.5333、ChatDev 22,949.4450 | 同上 | Table 3 | 7,182.5333 / 22,949.4450 |
| 役割を削除すると品質 0.2212 | 同上 | Table 4 | ⧹Roles: 0.2212 |
| MetaGPT の論文では、実行できる度合いは MetaGPT 3.75、ChatDev 2.25 | https://arxiv.org/abs/2308.00352 | Table 1 | 2.25 / 3.75 |
| ChatDev の論文では、品質は ChatDev 0.3953、MetaGPT 0.1523 | https://arxiv.org/abs/2307.07924 | Table 1 | 0.1523 / 0.3953 |
| Anthropic のリサーチシステムの数値は既存の調査にある | docs/translation/survey/split-translation.md | 「Anthropic の2つの記事」 | Opus 4 単体を 90.2 % 上回った。チャットの約 15 倍のトークン |
| Kim らは 6 ベンチマーク、3 系統、260 設定で比べた | https://arxiv.org/abs/2512.08296 | 要旨 | "Across 260 configurations spanning six agentic benchmarks, five canonical architectures ... and three LLM families" |
| 推論トークンは1回の試行で平均 4,800 にそろえた | 同上 | Table 5 の説明 | "All systems matched for total reasoning tokens (mean 𝜇= 4, 800 per trial)." |
| 独立、集中、分散、ハイブリッドの定義 | https://arxiv.org/abs/2512.08296 | §3.1 | "Independent: ... (agent-to-aggregator only, no peer communication)"、"Decentralized: ... (all-to-all topology)"、"Hybrid: ... (orchestrator plus limited peer-to-peer)" |
| 単一のエージェントのシステムを SAS と書く | https://arxiv.org/abs/2512.08296 | §3.1 | "Single-Agent System (SAS)." |
| $A_e^{\mathrm{trace}}$ は調整の失敗で増えた計算量で、実行記録のトークンから推定する | https://arxiv.org/abs/2512.08296 | §3.1 | "a trace-level error amplification factor 𝐴trace 𝑒 that measures how much extra computational work arises from inter-agent coordination failures, estimated from execution-trace token analysis" |
| $E = 1 - P$ と $A_e^{\mathrm{task}} = E_{\mathrm{MAS}}/E_{\mathrm{SAS}}$ | 同上 | §3.1 | "the task-level error rate as 𝐸= 1−𝑃 ... 𝐴task 𝑒 = 𝐸MAS/𝐸SAS" |
| $O = (T_{\mathrm{MAS}} - T_{\mathrm{SAS}})/T_{\mathrm{SAS}} \times 100\,\%$ | 同上 | §4.1 | "Coordination overhead 𝑂= (𝑇MAS −𝑇SAS)/𝑇SAS × 100%" |
| 成功率 0.466 / 0.370 / 0.477 / 0.463 / 0.452 | 同上 | Table 5 | SAS / Independent / Decentralized / Centralized / Hybrid |
| ターン数 7.2 / 11.4 / 26.1 / 27.7 / 44.3 | 同上 | Table 5 | 同上の順 |
| オーバーヘッド 0 / 58 / 263 / 285 / 515 % | 同上 | Table 5 | 同上の順 |
| 誤りの増幅 1.0 / 17.2 / 7.8 / 4.4 / 5.1 | 同上 | Table 5 | 同上の順 |
| $A_e^{\mathrm{trace}}$ は倍率で、単一のエージェントを 1.0 とする | https://arxiv.org/abs/2512.08296 | Table 5、§4.3 | "single-agent (𝐴trace 𝑒 = 1.0), centralized (𝐴trace 𝑒 = 4.4)" |
| 1,000 トークンあたりの成功 67.7 / 42.4 / 23.9 / 21.5 / 13.6 | 同上 | Table 5 | 同上の順 |
| Finance Agent では集中が +80.8 % | 同上 | 要旨、§1 | "+80.8% relative improvement (structured financial reasoning under centralized coordination)" |
| PlanCraft では全ての MAS が −39〜−70 % | 同上 | §1、Figure 2 | "PlanCraft exhibits consistent degradation across all MAS variants (from -70% to -39%)." |
| PlanCraft は順に制約を満たす計画のタスクである | https://arxiv.org/abs/2512.08296 | §1 | "all multi-agent variants universally degrade performance on tasks requiring sequential constraint satisfaction (planning: −39% to −70%)" |
| 単一のエージェントが 45 % を超えるとエージェントを足すと下がる | 同上 | §1 | "tasks where single-agent performance already exceeds 45% accuracy experience negative returns from additional agents" |
| ターン数は $T = 2.72\,(n+0.5)^{1.724}$ | 同上 | §4.4、PDF p.21 | 𝑇= 2.72 × (𝑛+ 0.5)^1.724, 𝑅2 = 0.974 |
| 回帰では誤りの増幅は成功率の差を有意に説明しなかった（p = 0.658） | https://arxiv.org/abs/2512.08296 | §4.3 | "neither the main effect of error amplification (ˆ𝛽= 0.014, 𝑝= 0.658) nor its interaction with tool count ... reaches statistical significance." |
| ツールの多いタスク（16 個）で MAS の効率が落ちる | 同上 | §1 | "tool-heavy tasks (e.g., 16-tool business workflows) suffer from multi-agent coordination overhead" |
| Kim らは役割の特化を比較の外の軸とした | 同上 | §3.1 | "focusing specifically on communication topology, one of several orthogonal MAS design dimensions including agent specialization" |
| Kim らのオーケストレーターはエージェントの一つである | 同上 | §3.1 | "Centralized: 𝐶= {(𝑎orch, 𝑎𝑖) : ∀𝑖} (orchestrator-to-agents only)" |
| Huang らは誤りを入れるエージェントで構造ごとの低下を測った | https://arxiv.org/abs/2408.00989 | 要旨 | "the “hi- erarchical” structure, i.e., A→(B↔C), exhibits superior resilience with the lowest performance drop of 5.5%, compared to 10.5% and 23.7% of other two structures." |
| 平ら 10.54、直線 23.72、階層 5.51 | 同上 | §4、PDF p.4 | "The flat structure shows a lower resilience (−10.54) than the hierarchical structure (−5.51), while the linear architecture demonstrates the lowest resilience (−23.72)." |
| 直線は鎖、平らは全員が双方向につながる完全グラフ、階層は根を持つ木 | https://arxiv.org/abs/2408.00989 | §2 | "Linear systems are directed path graphs ... Flat systems are directed complete graphs with bidirectional edges ... Hierarchical systems are rooted directed trees" |
| 構造の記法 A→B→C、A↔B↔C、A→(B↔C) | 同上 | 要旨 | "(e.g., A→B→C, A↔B↔C)"、"i.e., A→(B↔C)" |
| Challenger は各エージェントがほかの出力に異議を唱える仕組みである | 同上 | 要旨 | "Challenger, that introduces a mechanism for each agent to challenge others' outputs" |
| Challenger と Inspector の組み合わせで最大 96.4 % を取り戻した | 同上 | §1 | "recovering up to 96.4% of performance lost caused by faulty agents." |
| NLSOM の VQA：王制 66.20 %、民主制 63.41 % | https://arxiv.org/abs/2305.17066 | Table 3 | 66.20 / 63.41 |
| 王制ではリーダーが答えを選ぶ | https://arxiv.org/abs/2305.17066 | §2.1 | "Finally, the leader reads this summary and selects the answer to the original question." |
| VQA は画像についての質問応答で、A-OKVQA で評価した | 同上 | §2.1 | "We evaluate our system on the A-OKVQA dataset" |
| 民主制では、エージェントがほかの答えを見て投票する | 同上 | §2.1 | "a democratic setting, where agents have the right to observe the answer given by other agents and to vote for such answers." |
| 階層の深さを段階的に変えた比較は見つからなかった | 調査の範囲 | — | — |
| LbMAS は問題ごとに分野の専門家を作る | https://arxiv.org/abs/2507.01701 | §3.1 | "an agent generating agent (AG) is executed to randomly generate n expert prompts from domains related to query q" |
| 工程と知識の分担を同じタスクで比べた研究は見つからなかった | 調査の範囲 | — | — |
| MAST は 7 つのフレームワークの実行記録を集めた | https://arxiv.org/abs/2503.13657 | 要旨 | "1600+ annotated traces collected across 7 popular MAS frameworks." |
| 実行記録は 1,642 件 | 同上 | Figure 1 | "1642 MAS execution traces" |
| 14 の失敗、3 区分 | 同上 | 要旨 | "This process identifies 14 unique modes, clustered into 3 categories" |
| 注釈者の一致は κ = 0.88 | 同上 | 要旨 | "validated by high inter-annotator agreement (κ = 0.88)." |
| 失敗率は 41〜86.7 % | 同上 | §1 | "41% to 86.7% failure rate on 7 state-of-the-art (SOTA) open-source MAS" |
| 区分の割合 44.2 / 32.3 / 23.5 % | 同上 | Figure 1 | 44.2% / 32.3% / 23.5% |
| FM-1.3 15.7、FM-1.5 12.4、FM-1.1 11.8、FM-1.2 1.5 % | 同上 | §3、Figure 1 | "failing to follow task requirements (FM-1.1, 11.8%) or agent roles (FM-1.2, 1.5%), step repetitions (FM-1.3, 15.7%)" |
| FM-1.5 は終了条件に気付かないこと | https://arxiv.org/abs/2503.13657 | §3 | "not recognizing task completion (FM-1.5, 12.4%)" |
| FM-2.6 13.2、FM-2.3 7.4、FM-2.2 6.8 % | 同上 | §3 | "task derailment (FM-2.3, 7.40%)" |
| FM-2.6 は推論と行動の食い違い、FM-2.2 は確かめずに誤った前提で進むこと | https://arxiv.org/abs/2503.13657 | §3 | "proceeding with wrong assumptions instead of seeking clarification (FM-2.2, 6.80%) ... mismatches between reasoning and action (FM-2.6, 13.2%)" |
| FM-3.3 9.1、FM-3.2 8.2、FM-3.1 6.2 % | 同上 | §3 | "premature termination (FM-3.1, 6.20%), no or incomplete verification (FM-3.2, 8.20%), or incorrect verification (FM-3.3, 9.10%)." |
| システムの設計の区分は、設計の決定と指示の仕様から生じる | 同上 | §3 FC1 | "Failures originate from system design decisions, and poor or ambiguous prompt specifications." |
| 役割の仕様を直すと ChatDev が +9.4 % | 同上 | §3 FC1 | "improving agent role specifications alone yields a +9.4% success rate increase for ChatDev" |
| タスクの目的の水準で確かめる検証を足すと +15.6 % | 同上 | §3 FC3 | "adding a high-level task objective verification step to ChatDev yields a +15.6% improvement in task success on ProgramDev" |
| CAMEL は役割の入れ替わり、指示の繰り返し、中身のない返事、無限ループを報告した | https://arxiv.org/abs/2303.17760 | §1 | "role flipping, assistant repeating instructions, flake replies, and infinite loop of messages." |

## リードエージェントが自分で行う作業

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| 委任の方式を専用のデータセットで比べた | https://openreview.net/forum?id=TDroqHqWN0 | 要旨 | "we use purpose-built datasets to compare various delegation modes." |
| Stojanovska らは NeurIPS 2026 の論文である | https://neurips.cc/virtual/2026/169037 | 会議のページ | 著者 Tamara Stojanovska, Elisabeth Kirsten, Leon Swazinna, Muhammad Bilal Zafar |
| 委任は正答率を有意に上げなかった | 同上 | 要旨 | "delegation provides no significant accuracy gains over non-delegated setups." |
| オーケストレーターが持たない知識が要ると委任は不正確になる場合があり、同じ LLM が自分でツールを使うほうがずっと良い | 同上 | 要旨 | "when tasks involve knowledge unavailable to the orchestrator, delegation can become highly inaccurate, while direct tool use with the same LLM performs much better." |
| 失敗の原因は委任した問いの歪みと、実行役の答えを疑うか退けること | 同上 | 要旨 | "distorted delegated queries and the questioning or rejection of executor answers" |
| リードエージェントの作業の割合を変えた比較は見つからなかった | 調査の範囲 | — | — |
| リードエージェントはサブエージェントに仕事を割り振る親のエージェントである | docs/translation/survey/split-translation.md | 「Anthropic の2つの記事」 | 親のエージェント（lead agent）がサブエージェントに仕事を割り振る構成 |
| このスキルでは、リードエージェントはメインエージェントに当たる | docs/society/prompts/topics/organization.md | 「メインエージェントが自分で行う作業」 | 先行研究では、リードエージェント（lead agent）がメインエージェントに当たる。 |
| 依頼は、オーケストレーションを人間が行うと書く | docs/society/prompts/surveyor.md | **オーケストレーションの担当** | 作業のオーケストレーションは人間が行う。 |
| 依頼の文「部下からも監視される」 | docs/society/prompts/surveyor.md | **監視の分担** | 依頼の文は「管理UI越しに「部下からも監視される」状態をオーケストレーターに強要する」である。 |

## 規範と制度

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| 規範的マルチエージェントシステムの定義 | https://orbilu.uni.lu/bitstream/10993/25302/1/download.pdf | §2 | "A normative multiagent system is a multiagent system together with normative systems in which agents on the one hand can decide whether to follow the explicitly represented norms, and on the other the normative systems specify how and in which extent the agents can modify the norms." |
| Artikis らは社会的な制約を4層で書く | https://www.doc.ic.ac.uk/research/technicalreports/2006/DTR06-5.pdf | §2.1 | "the sanctions and enforcement policies that deal with the performance of forbidden actions and non-compliance with obligations." |
| 4層のうち 1〜3 は、物理的にできること、制度上の権限、許可・禁止・義務である | https://www.doc.ic.ac.uk/research/technicalreports/2006/DTR06-5.pdf | §2.1 | "the physical capabilities, institutionalised powers, permissions, prohibitions and obligations of the agents" |
| 制度上の権限は、役割を担うエージェントが制度上の事実を作る力である | 同上 | §2.1.1 | "designated agents, often when acting in specific roles, are empowered to create or modify facts of special significance in that institution" |
| 電子制度は役割、対話の枠組み、シーン、規範の規則を持つ | 同上 | §1 | "The basic components of an e-institution include those of role ..., dialogic framework ..., scene ..., and normative rule" |
| シーンは制度の中の一つの活動である | https://www.iiia.csic.es/media/filer_public/b8/a0/b8a0f2a8-6ab7-49af-a6b8-597b95af9c18/iiia-2004-896.pdf | §2 | "networks of scenes (activities), the so-called performative structures" |
| performative structure はシーンと遷移をつないだグラフである | AMELI（前の表と同じ） | §2 | "A performative structure can be regarded as a graph whose nodes are both scenes and transitions (scene connectives), linked by directed arcs." |
| regimentation はシステムが行為を強いるかできなくする（Jones・Sergot 1993 の区別） | https://doi.org/10.4230/DFU.Vol4.12111.93 | §1 | "regimentation arises in a system that forces or precludes certain actions whereas regulation arises in a system that neither forces nor precludes the relevant actions" |
| enforcement は違反を許し、制裁、報酬、評判で決定に働きかける | 同上 | §5.1 | "enforcement ..., which consists of using mechanisms to influence the decisions agents make, letting them choose whether to fulfil or violate norms." |
| 制裁、報酬、評判の例 | 同上 | §5.1 | "sanctions (either normative or utilitarian), incentives, or reputation" |
| regimentation は完全に制御した場面でしか成り立たない | https://doi.org/10.4230/DFU.Vol4.12111.93 | §5.1 | "Regimented norms are only viable in totally controlled scenarios" |
| 電子制度の当初の設計は regimentation である | 同上 | §5.1 | "(this is the original approach to engineering electronic institutions [54, 21])" |
| enforcement には観測と監視が要る | 同上 | §5.1 | "norm promulgation, observability, monitoring and enforcement as the key elements to be addressed." |
| 有効な regimentation の機会は限られるので制裁の仕組みが要る | https://www.doc.ic.ac.uk/research/technicalreports/2006/DTR06-5.pdf | §2.1.2、PDF p.7 | "Sanctioning mechanisms are required because the opportunities for effective regimentation are usually very limited." |
| Grossi ら 2007 は二次引用 | https://doi.org/10.4230/DFU.Vol4.12111.93 | 参考文献 [37] | "Ubi Lex, Ibi Poena: Designing norm enforcement in e-institutions." |
| LLM の校正者には見逃しがある | docs/translation/survey/review.md | 「LLM が出す指摘の多さと見逃し」 | major の再現率 0.5〜0.75 |
| AMELI は宛先にかかわらず全ての発言をシーンの仕様で検査する | AMELI | §4、§5.2.1 | "guaranteeing that all agent interactions abide by the institutional rules." |
| MCP の内容の注釈 audience は読み手を指定する | https://modelcontextprotocol.io/specification/latest/server/tools | Tool Result | "annotations that provide metadata about audience, priority, and modification times" |
| 例の audience の値は ["user"] と ["user", "assistant"] | https://modelcontextprotocol.io/specification/latest/server/tools | Tool Result の例 | "audience": ["user"]、"audience": ["user", "assistant"] |
| MCP の要求と結果は JSON-RPC の id を持つ | 同上 | Calling Tools の例 | "jsonrpc": "2.0", "id": 2 |
| 送り先ごとにルールの集合を変えた例は見つからなかった | 調査の範囲 | — | — |

## メッセージに持たせる項目

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| KQML のメッセージは performative、内容を含む引数、内容と送り手と宛先を記述する任意の引数からなる | https://research.cs.umbc.edu/kqml/papers/kqmlacl.pdf | §The KQML Language | "a KQML message consists of a performative, its associated arguments which include the real content of the message, and a set of optional arguments transport which describe the content and perhaps the sender and receiver." |
| KQML の例は :content、:receiver、:language、:ontology を持つ | 同上 | §The KQML Language | (ask-one :content (PRICE IBM ?price) :receiver stock-server :language LPROLOG :ontology NYSE-TICKS) |
| KQML の performative は返事の受け方を示す | 同上 | §The KQML Language | "It also describes how the sender would like any reply to be delivered" |
| FIPA ACL の 13 の項目と5つの区分 | https://www.ppgia.pucpr.br/~fabricio/ftp/Aulas/Mestrado/AS/Aula3/SC00061G_FIPA_ACL.pdf | §2、Table 1 | performative, sender, receiver, reply-to, content, language, encoding, ontology, protocol, conversation-id, reply-with, in-reply-to, reply-by |
| FIPA ACL で必須なのは performative だけ | 同上 | §2 | "the only parameter that is mandatory in all ACL messages is the performative" |
| FIPA の行為は 22 種 | https://www.ppgia.pucpr.br/~fabricio/ftp/Aulas/Mestrado/AS/Aula3/SC00037J_FIPA_Performativas_Spec.pdf | §3.1〜3.22 | Accept Proposal から Subscribe まで 22 節 |
| failure、refuse、not-understood は FIPA の行為である | 同上 | §3.7、§3.17、§3.11 | 3.7 Failure, 3.11 Not Understood, 3.17 Refuse |
| A2A の版は 1.0.0 | https://a2a-protocol.org/latest/specification/ | 冒頭 | Latest Released Version 1.0.0 |
| A2A の Message の項目 | 同上 | §4.1.4 | messageId, contextId, taskId, role, parts, metadata, extensions, referenceTaskIds |
| A2A の role は送り手を示す（user か agent） | 同上 | §4.1.4、§5.5、§6.3 | "Identifies the sender of the message."（例：ROLE_USER、ROLE_AGENT） |
| A2A の Part は text、raw、url、data のどれか一つと mediaType を持つ | 同上 | §4.1.6 | "A Part MUST contain exactly one of the following: text, raw, url, data" |
| A2A の TaskState | 同上 | §4.1.3 | SUBMITTED, WORKING, COMPLETED, FAILED, CANCELED, INPUT_REQUIRED, REJECTED, AUTH_REQUIRED（ほかに UNSPECIFIED） |
| MCP の tools/call は method、params.name、params.arguments を持つ | https://modelcontextprotocol.io/specification/latest/server/tools | Calling Tools | "method": "tools/call", "params": {"name": ..., "arguments": ...} |
| MCP の要求は _meta に clientInfo を持つ | 同上 | 冒頭の注記 | "the request examples on this page omit the _meta request metadata (io.modelcontextprotocol/protocolVersion, io.modelcontextprotocol/clientInfo, and io.modelcontextprotocol/clientCapabilities)" |
| MCP の結果は content、structuredContent、isError を持つ | 同上 | Tool Result、Error Handling | "They are reported in tool results with isError: true" |
| MCP のツールは inputSchema と outputSchema を持つ | 同上 | Data Types: Tool | inputSchema, outputSchema |
| MCP のプロトコルの失敗は JSON-RPC の error で返す | 同上 | Error Handling | "They are returned as standard JSON-RPC errors" |
| MCP にはプロトコルの上のセッションがなく、状態を続けるにはサーバーが識別子を返す | 同上 | Stateful Tools | "MCP has no protocol-level session, so a server cannot rely on implicit per-connection state to relate one tool call to the next." |
| MAST は、MCP と A2A は形式をそろえるが、不整合は同じフレームワークの中の自然言語のやり取りでも起こると書く | https://arxiv.org/abs/2503.13657 | §3 FC2 | "the errors we observe in FC2 occur even when agents within the same framework communicate using natural language." |
| 検閲の結果を持つ項目は四つのどれにもない | 上の4つの仕様の項目の一覧 | — | — |
| 内容と、送り手か宛先は四つ全てにある。行為の種類、会話の識別子、状態か失敗は三つにある | 上の項目の行 | — | 行為の種類：KQML、FIPA、MCP。会話の識別子：FIPA、A2A、MCP。状態か失敗：FIPA、A2A、MCP |

## スウォームとエージェント・ソサエティ

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| swarm は多数の、ほぼ同じ個体からなる | http://www.scholarpedia.org/article/Swarm_intelligence | Properties of a Swarm Intelligence System | "the individuals are relatively homogeneous (i.e., they are either all identical or they belong to a few typologies)" |
| swarm は近くの情報を使う単純な行動規則で動く | 同上 | 同上 | "simple behavioral rules that exploit only local information" |
| swarm は調整役も外部の制御もなく、自己組織化する | 同上 | 同上 | "The characterizing property of a swarm intelligence system is its ability to act in a coordinated way without the presence of a coordinator or of an external controller." |
| agent society は開いた系で、エージェントが出入りする | https://doi.org/10.1017/S0269888905000317 | §7 | "Unlike some other organizational paradigms, agent societies are inherently open systems." |
| society のエージェントは目的、合理性、能力が違う | 同上 | §7 | "Agents will have different goals, varied levels of rationality, and heterogeneous capabilities" |
| society は社会の法、規範、慣習を課し、制裁で執行することもある | 同上 | §7 | "Penalties or sanctions may also exist to enforce these laws." |
| 執行の仕組みは中央の仕組みでも、ピアどうしの自己規制でもよい | https://doi.org/10.4230/DFU.Vol4.12111.93 | §2、PDF p.4 | "enforcement mechanisms that contend with violations; that is, how infractions are ascertained and then dealt with (e.g., a centralised mechanism, some law enforcement agents, self-regulated peer-to-peer control)." |
| 規則の集合は、規範の変更と追加を定めるメタ規範を含みうる | 同上 | §2、PDF p.4 | "(meta)norms that regulate how existing norms may be modified or revoked and how new norms may be introduced in the set." |
| OpenAI の Swarm は教育用のフレームワークで、エージェントと handoff で作る | https://github.com/openai/swarm | README | "It accomplishes this through two primitive abstractions: Agents and handoffs." |
| OpenAI の Swarm は教育用である | 同上 | README | "Educational framework exploring ergonomic, lightweight multi-agent orchestration." |
| GPTSwarm はエージェントを計算のグラフとして書き、最適化する | https://arxiv.org/abs/2402.16823 | 要旨 | "We unify these approaches by describing LLM-based agents as computational graphs." |
| CAMEL は役割を演じる対話で society を調べる | https://arxiv.org/abs/2303.17760 | 要旨 | "role-playing can be used to generate conversational data for studying the behaviors and capabilities of a society of agents" |
| Generative Agents は 25 体の町を作った | https://arxiv.org/abs/2304.03442 | 要旨 | "end users can interact with a small town of twenty-five agents using natural language." |
| NLSOM は王制と民主制を比べた | https://arxiv.org/abs/2305.17066 | 要旨 | "What would be the (dis)advantages of having a monarchical rather than a democratic structure?" |
| Minsky 1986 は二次引用 | https://arxiv.org/abs/2305.17066 | §1 | "Marvin Minsky built on this idea to explain intelligence and coined the expression “society of mind” (SOM)" |
| Bonabeau ら 1999 は二次引用 | http://www.scholarpedia.org/article/Swarm_intelligence | Clustering Behavior of Ants | "The same algorithm has also been used for solving combinatorial optimization problems reformulated as clustering problems (Bonabeau et al. 1999)." |
