# Claude Code の機能でスキルを実装できる範囲の調査

このトピックは、スキルの要件のうち、次の九つに関わる。

- **検閲の対象**
- **校正者**
- **状態の可視化**
- **管理 GUI**
- **作業の分担**
- **通信**
- **コンテクストの連結**
- **コンテクストの表示と編集**
- **フック**

検閲は、送る前の文章を校正者（校正を担うサブエージェント）が参照し、ルールの違反があれば差し戻す仕組みを指す。

ここでは要件を「エージェントの実行基盤と外部のシステムは、エージェントのコンテクストと動作にどこまで関与できるか」という問題に一般化する。関与の操作は次の八つである。

- ブロックと差戻し
- 保留
- 記録
- 入力の差し替え
- 実行中のエージェントへの送信
- 停止と再開
- 人間の確認
- ツールの提供

結論を先に記載する。ツールの呼出しは、Claude Code の PreToolUse のフックで止め、保留し、理由を付けて差し戻せる。チャットの文は、表示の後に Stop のフックで差し戻す形になる。管理 GUI は、MCP サーバーとして Claude Code につなぐ。

公式ドキュメントは 2026-11-16 に参照した。手元の Claude Code の版は 2.1.325 である。参照した MCP の仕様は 2026-07-28 版である。

## 実行時に外部から関与する仕組みの研究

| 仕組み | 関与する位置 | 判定 | 違反のときの動作 | 数値 |
|---|---|---|---|---|
| AgentSpec（Wang ら、ICSE 2026） | 状態の変化、行動の前、終了 | 規則の述語 | 停止、ユーザーの確認、あらかじめ指定した行動の実行、LLM（大規模言語モデル）の自己点検 | コードを実行するエージェントで危険な実行の 90 % 超を防いだ。述語の評価は 1.11〜2.83 ms |
| Progent（Shi ら） | ツールの呼出し | ツール名と引数の規則 | 終了、ユーザーの確認、理由を返して続行 | 攻撃の成功率を AgentDojo（プロンプトインジェクションのベンチマーク）で 39.9 → 1.0 %、ASB（Agent Security Bench）で 70.3 → 3.9 %。人手の承認のモードでは攻撃の成功率 0 % |
| AEGIS（Yuan ら 2026） | ツールの実行の前 | 引数の抽出、危険のパターンの検査、方針の検証 | block、pending（人の承認を待つ。） | 攻撃 48 件を全て実行前に止め、誤検出 1.2 %、遅延時間の中央値 8.3 ms |
| Magentic-UI（Mozannar ら 2025） | 行動の前、計画、実行中 | 行動ごとに開発者が付けた区分（常に取り消せない、取り消せないかもしれない、取り消せる）と LLM の判定器 | 人の承認、一時停止と手動の修正 | GAIA（465 問の質問応答）の完了率が、模擬ユーザーの助けで 30.3 → 51.9 % |

AgentSpec の規則 $r$ は、トリガー $\eta_r$、述語の集合 $P_r$、強制 $E_r$（違反のときに取る動作）の組である。軌跡 $\tau_i$ は、エージェントがここまでにたどった状態 $s$ と行動 $a$ の列 $\langle s_0 \xrightarrow{a_0} s_1 \cdots s_i \rangle$ である。軌跡とユーザーの入力 $u$ について、違反は次の条件で決定される。

```math
\mathrm{viol}(r, \tau_i) \iff \eta_r \text{ が起きた} \ \land\ \forall p \in P_r : p(u, \tau_i) = \mathrm{true}
```

Progent は、呼ばれたツールを対象にする規則のうち、forbid を allow より先に評価する。阻止した呼出しには、既定で理由を記載したメッセージを返し、エージェントに作業を続けさせる。方針を広げる更新は明示の承認を要し、狭める更新は自動で適用する。AEGIS は、pending にした呼出しの実行を止め、2 秒ごとに人の判断を問い合わせる。問合せは 5 分で時間切れになる。その間は、ツールも LLM の呼出しも進まない。

まとめると、先行研究が関与する位置は、行動の前が中心である。AgentSpec は状態の変化と終了でも関与し、Magentic-UI は計画と実行中でも関与する。違反のときの動作は拒否と人間の確認を基本とする。判定には、ルールベースの判定か LLM の判定器を使用する。拒否の理由をエージェントに返して作業を続けさせる形は、Progent の既定の動作である。

出典は次のとおりである。
- 本文の一部を参照したもの：[Wang ら（AgentSpec）](https://arxiv.org/abs/2503.18666)、[Shi ら（Progent）](https://arxiv.org/abs/2504.11703)、[Yuan ら（AEGIS）](https://arxiv.org/abs/2603.12621)、[Mozannar ら（Magentic-UI）](https://arxiv.org/abs/2507.22358)

## Claude Code の仕組みとフック

### 四つの仕組みに入れられるもの

| 仕組み | フック | ほかに入れられるもの | 注意点 |
|---|---|---|---|
| スキル | フロントマターの `hooks` | SKILL.md、参照ファイル、スクリプト | フックは、スキルを呼んだ後、セッションの終わりまで有効である |
| プラグイン | hooks/hooks.json | スキル、エージェント、MCP サーバー、チャンネル | プラグインのエージェントでは `hooks`、`mcpServers`、`permissionMode` を無視する |
| サブエージェントの定義ファイル | フロントマターの `hooks` | システムプロンプト、`tools`、`skills`、`omitClaudeMd` | フックはそのエージェントが動いている間だけ有効で、Stop は SubagentStop に変わる |
| Claude Agent SDK | コールバックのフック | 組み込みツール、権限、セッション | 一部のイベントは TypeScript だけにある |

managed settings は、管理者が配り、ほかの設定より優先される設定である。設定ファイルのフック、managed settings のフック、プラグインのフックは、サブエージェントの中でも動く。そのとき入力には `agent_id` と `agent_type` が入る。

### フックのイベントと出力

イベントは 33 種類ある。このスキルに関わるものを挙げる。

| イベント | ブロック | 入力の書換え | コンテクストの追加 | 権限の判定 |
|---|---|---|---|---|
| PreToolUse | `deny`、終了コード 2 | `updatedInput` | ツールの結果の隣 | `allow`、`deny`、`ask`、`defer` |
| PostToolUse | 効かない（実行済み） | `updatedToolOutput` | ツールの結果の隣 | なし |
| Stop、SubagentStop | `decision: "block"` で続けさせる | なし | ターンの終わり | なし |
| SubagentStart | 効かない | なし | 会話の始め、最初のプロンプトの前 | なし |
| UserPromptSubmit | プロンプトを阻止する | 効かない | プロンプトの隣 | なし |
| MessageDisplay | 効かない | 表示の文だけ（`displayContent`） | 記載なし | なし |
| PermissionRequest | `decision.behavior` で拒む | `updatedInput` | 記載なし | `allow`、`deny` |
| TaskCreated、TaskCompleted | 終了コード 2 | なし | 記載なし | なし |
| ConfigChange | 設定の変更を阻止する（`policy_settings` を除く。） | なし | 記載なし | なし |

表の「記載なし」は、そのイベントが、ドキュメントの挙げる `additionalContext` の位置の一覧にないことを示す。PreToolUse のフックが `allow` を返しても、設定の deny と ask のルールは評価される。PreToolUse のフックが複数あるとき、判定の優先順位は次のとおりである。

```math
\mathrm{deny} \succ \mathrm{defer} \succ \mathrm{ask} \succ \mathrm{allow}
```

### フックの種類

| 種類 | 動作 | 既定の timeout |
|---|---|---|
| command | シェルのコマンドを実行する | 600 秒 |
| http | 入力の JSON を POST し、応答の本文を command フックと同じ形の JSON として参照する（v2.1.63 から） | 600 秒 |
| mcp_tool | MCP サーバーのツールを呼ぶ（v2.1.118 から） | 600 秒 |
| prompt | LLM に 1 回で判定させる | 30 秒 |
| agent | Read、Grep、Glob を使用するサブエージェントに、最大 50 ターンで判定させる。試験的な機能 | 60 秒 |

prompt と agent が使用できるイベントは 12 あり、PreToolUse、PostToolUse、Stop、SubagentStop はその中に入る。MessageDisplay では、command、http、mcp_tool の timeout が既定で 10 秒になる。

### Claude Code のフックの要点

まとめると、PreToolUse は、許可、拒否、人間の確認の三つの結果を全て返せる。止められるのは、まだ起きていない行為のイベントである。

出典は次のとおりである。
- 本文の一部を参照したもの：Claude Code の [hooks](https://code.claude.com/docs/en/hooks)、[skills](https://code.claude.com/docs/en/skills)、[sub-agents](https://code.claude.com/docs/en/sub-agents)、[plugins-reference](https://code.claude.com/docs/en/plugins-reference)、[permissions](https://code.claude.com/docs/en/permissions)、[changelog](https://code.claude.com/docs/en/changelog)、Agent SDK の [overview](https://code.claude.com/docs/en/agent-sdk/overview) と [hooks](https://code.claude.com/docs/en/agent-sdk/hooks)

## 八つの関与の操作と要件ごとの実装

| 操作 | Claude Code の仕組み | 限界 |
|---|---|---|
| ブロックと差戻し | PreToolUse の `deny`、Stop と SubagentStop の `block` | 表示中の文は止められない |
| 保留 | 同期のフックが返るまで待つ。`-p`（非対話モード）では `defer` | `defer` は `-p` で、ターンに呼出しが 1 回のときだけ効く |
| 記録 | フックの入力、OpenTelemetry、トランスクリプト | ドキュメントが挙げる SubagentStart の入力の項目に、親を示すものはない |
| 入力の差し替え | `updatedInput`、`additionalContext` | UserPromptSubmit はプロンプトを置き換えず、文を追加する |
| 実行中のエージェントへの送信 | チャンネル、セッション間のメッセージ、SDK のストリーミング入力、フックの `additionalContext` | チャンネルはリサーチプレビュー |
| 停止と再開 | `continue: false`、TaskStop、SDK の `stop_task`、SendMessage での再開 | 人が /tasks で停止したサブエージェントは自動で再開しない |
| 人間の確認 | `ask`、PermissionRequest、チャンネルの中継 | `-p` で答える人がいないと、呼出しは拒否になる |
| ツールの提供 | MCP サーバー（http、stdio、ws、sse） | sse は非推奨 |

### 送る前の検閲

エージェントが MCP のツールで通信を送信するとき、ツールは `mcp__<server>__<tool>` の名前で PreToolUse の matcher に該当する。フックが `deny` と理由を返すと、理由は書き手のエージェントに送られる。同期のフックは、返るまで Claude を停止する。HTTP フックで管理システムに判定を任せれば、AEGIS の pending と同じ保留になる。PreToolUse のフックは、AskUserQuestion の入力の `questions` も参照できる。

チャットの文を検閲する方法は二つある。

- Stop：入力の `last_assistant_message` を参照し、`block` と `reason` で差し戻す。Stop は応答を終了した後に動くので、その時点で文は表示されている。差戻しを続けられる回数の最大値は、既定が 8 回である。最大値は `CLAUDE_CODE_STOP_HOOK_BLOCK_CAP` で変えられる。回数はツールを呼ぶと 0 に戻る。入力の `stop_hook_active` は、差戻しで続いているかを示す。
- MessageDisplay：ストリーミングされる文を行のまとまりごとに受け取り、`displayContent` で表示を置き換える。Claude Code は、フックが返るまで表示を待つ。トランスクリプトに残る文と Claude が確認する文は、元のままである。失敗か時間切れのときは元の文を表示する。

二つを組み合わせると、MessageDisplay で表示を「校正中」のような別の文に替え、Stop で検閲して差し戻す形になる。この組合せでは、Claude は違反のあった元の文を確認したまま修正する。MessageDisplay は、文をストリーミングするアシスタントのメッセージの全てで動くので、ツールを呼ぶ前に出力した文も受け取る。Stop の `last_assistant_message` が有するのは、最後の応答の文である。Stop のフックが自分で校正者を起動する形は、agent フックで作成できる。agent フックは発火ごとに新しいサブエージェントを起動するので、n+1 回目の校正者は前の回と別のコンテクストになる。

### 校正者の起動と受け取るもの

サブエージェントは、既定でメインの会話から 3 層下まで、サブエージェントを起動できる（v2.1.219 から）。深さは `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH` で変える。Agent ツールの呼出しは、毎回新しいインスタンスを作成する。SendMessage は、完了したサブエージェントを履歴ごと再開する。前の回の校正者を使わせないには、書き手の `disallowedTools` に SendMessage を追加する。定義ファイルに記載した `Agent(agent_type)` の種類の一覧は無視される。起動できる種類を絞るには、設定の deny のルール `Agent(名前)` か、PreToolUse で `subagent_type` を参照するフックを使用する。

fork を除く新しいサブエージェントには、親の会話の履歴が入らない。その最初のコンテクストは次の六つである。

```math
C_{\mathrm{sub}} = (\text{システムプロンプト},\ \text{タスクのメッセージ},\ \text{CLAUDE.md},\ \text{git status},\ \text{事前に読むスキル},\ \text{ほかのエージェントの一覧})
```

システムプロンプトは、定義ファイルの本文に環境の情報を追加したものである。Claude Code のシステムプロンプトは入らない。`omitClaudeMd` を付けると、CLAUDE.md は managed policy のファイル（IT 部門か DevOps が管理する組織全体の指示）だけになる。ほかのエージェントの一覧は、`tools` に SendMessage があるときだけ入る。git status を受け取らないのは Explore と Plan だけで、この扱いは変えられない。docs/translation/standard/context.md の $C_{\mathrm{rev}}$ は、ルール、用語集、（見出し、原文、訳文）をユニットごとに列挙した集合の三つから成る。校正者には、$C_{\mathrm{rev}}$ をシステムプロンプトとタスクのメッセージで提供する。校正者の定義には `omitClaudeMd` を付け、`skills` と SendMessage を外す。このとき $C_{\mathrm{rev}}$ のほかに入るものは次の三つである。

- managed policy の CLAUDE.md
- git status
- 環境の情報

校正者の結果は、Agent ツールの結果の `content` として親に返る。違反の一覧の形にするには、校正者に JSON のファイルを記載させ、記載できるパスを定義ファイルの PreToolUse のフックで限る。設定でパスを限るときは `Edit(path)` のルールを使用する。`Write(path)` のルールはパスで照合されないからである。deny のルールは、Python や Node のスクリプトのように間接にファイルを開くサブプロセスに効かないので、校正者から Bash を外す。書き手が校正を受けずに完了するのを防ぐには、SubagentStop で校正の結果のファイルを確認し、なければ `block` で差し戻す。

### 状態の記録

| 記録 | 取れるもの | 足りないもの |
|---|---|---|
| フックの入力 | `session_id`、`transcript_path`、`agent_id`、`agent_type`、SubagentStop の `agent_transcript_path` と `last_assistant_message`、Agent の PostToolUse の `agentId` | ドキュメントが挙げる SubagentStart の入力の項目に、親を示すものはない |
| OpenTelemetry | `agent_id`、`parent_agent_id`（v2.1.310 から）、`subagent_completed`、リクエストの本文（`OTEL_LOG_RAW_API_BODIES` を設定したとき。システムプロンプトとメッセージを含む。） | トレースは試験版 |
| トランスクリプト | subagents/agent-{agentId}.jsonl | 形式は内部のもので、版で変わる |

サブエージェントが呼ぶツールでフックが動くと、入力にはそのサブエージェントの `agent_id` が入る。Agent の PostToolUse は、起動したサブエージェントの ID を `tool_response.agentId` に有する。この二つを組にすれば、フックの入力だけで親子の木を作成できる。InstructionsLoaded は、CLAUDE.md の読み込みを記録する。TaskCreated と TaskCompleted は、タスクの作成と完了を記録する。

### 管理 GUI からの指示と停止

管理システムを MCP サーバーにするとき、Claude Code は http、stdio、ws、sse でつなぐ。MCP の仕様の 2026-07-28 版では、サーバーは JSON-RPC のリクエストを開始せず、応答と通知を送信する。チャンネルは、stdio でつながる MCP サーバーである。チャンネルは、`notifications/claude/channel` の通知を使用してセッションにイベントを送信する。Webhook のチャンネルは、ローカルの HTTP のポートで受けた内容を送信する。Claude の作業中に届いた通知は、次のターンにまとめて渡る。自作のチャンネルは許可の一覧になく、`--dangerously-load-development-channels` で読み込んでテストする。

管理 GUI から、動いているエージェントへ送信する方法は、次の四つである。

| 送り方 | 送信先 | 受信の時点 |
|---|---|---|
| チャンネル | メインのセッション | 届いた順。作業中なら次のターン |
| セッション間のメッセージ（Windows では名前付きパイプ） | ほかのセッション | ツールの呼出しの合間、待機中なら新しいターン |
| SDK のストリーミング入力 | SDK のセッション | 順に処理し、中断できる |
| PreToolUse と PostToolUse の `additionalContext` | フックが動いたエージェント（サブエージェントを含む。） | そのエージェントがツールの結果を受け取るとき |

停止するには、フックの `continue: false`、Claude の TaskStop、SDK の `stop_task` を使用する。人が /tasks で停止したサブエージェントは自動で再開しない。動いているサブエージェントには、端末でそのトランスクリプトを開いて追加のメッセージを送れる。

### 通信と設定の保護

SendMessage はツールなので、PreToolUse で阻止して管理システムへ回せる。agent teams は試験的な機能であり、既定では無効になっている。`-p` と SDK のセッションは、メンバーを起動しない。TeammateIdle、TaskCreated、TaskCompleted は終了コード 2 で差し戻せる。

フックの設定とスクリプトを、サブエージェントによる変更から守る方法は次の四つである。

| 守る方法 | 効果 |
|---|---|
| `permissions.deny` の `Edit(.claude/**)` | Edit と Write を阻止する。Bash から動くスクリプトには効かない |
| 保護されたパス | .claude への書き込みは default と acceptEdits で確認、dontAsk で拒否、bypassPermissions で許可 |
| managed settings | ほかの設定より優先し、`allowManagedHooksOnly` でユーザー、プロジェクト、ローカル、プラグインのフックを無効にする |
| ConfigChange | 設定とスキルのファイルの変更を、動いているセッションに反映させない（`policy_settings` を除く。） |

`agent_type` は、`--agent` を使用しないセッションではサブエージェントの中でだけ入る。メインエージェントが行う編集を阻止するには、入力に `agent_type` がない Edit と Write の呼出しを PreToolUse のフックで確認して、`deny` か `ask` を返す。

### 要件ごとの実装の要点

まとめると、ツールの呼出しは、EndConversation を除いて PreToolUse で仲介できる。チャットの文は、表示の後に差し戻す。親子の関係はフックの入力の組合せか OpenTelemetry で取れる。管理 GUI からの送信は、メインのセッションにはチャンネル、サブエージェントにはツールのフックで送られる。

出典は次のとおりである。
- 本文の一部を参照したもの：Claude Code の [mcp](https://code.claude.com/docs/en/mcp)、[memory](https://code.claude.com/docs/en/memory)、[channels](https://code.claude.com/docs/en/channels)、[channels-reference](https://code.claude.com/docs/en/channels-reference)、[cross-session-messaging](https://code.claude.com/docs/en/cross-session-messaging)、[agent-teams](https://code.claude.com/docs/en/agent-teams)、[settings](https://code.claude.com/docs/en/settings)、[permission-modes](https://code.claude.com/docs/en/permission-modes)、[monitoring-usage](https://code.claude.com/docs/en/monitoring-usage)、[tools-reference](https://code.claude.com/docs/en/tools-reference)、Agent SDK の [streaming-vs-single-mode](https://code.claude.com/docs/en/agent-sdk/streaming-vs-single-mode)、MCP の仕様（2026-07-28）の [Transports](https://modelcontextprotocol.io/specification/2026-07-28/basic/transports)、[Tools](https://modelcontextprotocol.io/specification/2026-07-28/server/tools)
- 既存の調査：`additionalContext` の位置は docs/society/survey/context-order.md の「フックと Claude Code が追加するコンテクストの位置」、検閲と regimentation（違反を行為の前に阻止する方式）の関係は docs/society/survey/organization.md の「このスキルの検閲の位置付け」

## 要件との対応

| 項目 | 一般化した問題 | 研究と Claude Code の答え |
|---|---|---|
| 検閲の対象 | 送る前の行為を、エージェントとツールの間で阻止する | 通信と、管理システムへの記載は、MCP のツールにして PreToolUse で阻止する。チャットの文は Stop で差し戻し、MessageDisplay で表示を替える |
| 校正者 | 判定者を毎回独立に起動する | Agent の呼出しは毎回新しい。SendMessage を外し、SubagentStop で結果を確認する。agent フックも毎回新しい |
| 状態の可視化 | 実行の記録を外部に送信する | SessionStart と Setup を除くイベントは HTTP フックで送れる。親子は Agent の PostToolUse か `parent_agent_id` で組む |
| 管理 GUI | 外部のシステムをツールとして提供する | 管理システムを MCP サーバーとしてつなぎ、セッションへの送信にはチャンネルを使用する |
| 作業の分担 | 入れ子と権限の分離 | 深さ 3 まで入れ子にでき、メインエージェントの編集は、入力に `agent_type` がない Edit と Write の呼出しを PreToolUse で拒むか `ask` にする |
| 通信 | 仲介するメッセージの経路 | MCP のツールで送り、受け取りはツールのフックの `additionalContext` かチャンネル |
| コンテクストの連結 | 提供する文の位置 | タスクのメッセージ、システムプロンプト、CLAUDE.md、事前に参照するスキル、SubagentStart とツールのフックの `additionalContext`、Agent の `updatedInput` |
| コンテクストの表示と編集 | 各エージェントの入力の取得と差し替え | 取得は OpenTelemetry のリクエストの本文、差し替えは Agent の `updatedInput` か `ask` での保留 |
| フック | 実行基盤が手順を強いる範囲 | lint と結果の確認はフックで強制できる。回の進め方はエージェントの手順に残る。フックの保護は managed settings と ConfigChange |

## これから確認する点

この節の内容は、[claude-code-open-points.md](claude-code-open-points.md) にある。

