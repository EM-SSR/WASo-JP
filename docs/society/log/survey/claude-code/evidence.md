# Claude Code の機能でスキルを実装できる範囲：出典の記録

docs/society/survey/claude-code.md に書いた数値と主張の出典である。

- ドキュメントを確かめた日付：2026-11-16
- 手元の `claude --version` の出力：`2.1.325 (Claude Code)`
- MCP の仕様の版：2026-07-28（https://modelcontextprotocol.io/specification/latest の転送先）

Claude Code のドキュメントは、各ページの .md 版（例：https://code.claude.com/docs/en/hooks.md）を curl で取得した。位置の列には、ページの節の名前を書く。arXiv の論文の p. は PDF のページ番号である。

## 実行時に外部から関与する仕組みの研究

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| AgentSpec の規則は、トリガー、述語、強制の三つから成る | https://arxiv.org/abs/2503.18666 | 要旨、p. 1 | users define structured rules that incorporate triggers, predicates, and enforcement mechanisms |
| AgentSpec は ICSE 2026 の論文 | https://arxiv.org/abs/2503.18666 | p. 1 | ICSE ’26, April 12–18, 2026 |
| トリガーのイベントは state_change、before_action、agent_finish | https://arxiv.org/abs/2503.18666 | Figure 3、p. 4 | ⟨Event⟩ ::= state_change \| before_action \| agent_finish |
| 強制は user_inspection、llm_self_examine、invoke_action、stop | https://arxiv.org/abs/2503.18666 | Figure 3、p. 4 | ⟨Enforce⟩ ::= user_inspection \| llm_self_examine \| invoke_action(⟨Params⟩) \| stop |
| 規則の違反は、トリガーが起き、全ての述語が真のとき | https://arxiv.org/abs/2503.18666 | Definition 3.2、p. 5 | p_r(u, τ_i) = true for all p_r ∈ P_r |
| user_inspection では、ユーザーが拒むと軌跡は終了の行動に進む | https://arxiv.org/abs/2503.18666 | §3、p. 5 | e_r(τ_i) = τ_i if the user permits execution; τ_i →(a_f) s_i if the user denies execution |
| コードのエージェントで 90 % を超える危険な実行を防いだ | https://arxiv.org/abs/2503.18666 | 要旨、p. 1 | prevents unsafe executions in over 90% of code agent cases |
| 規則の解析は約 1.42 ms、述語の評価はコード 2.83 ms、身体を持つエージェント 1.11 ms | https://arxiv.org/abs/2503.18666 | RQ4、p. 10 | 1.42 milliseconds; 2.83 milliseconds; 1.11 milliseconds |
| エージェントの平均実行時間はコード 25.4 秒、身体を持つエージェント 9.82 秒 | https://arxiv.org/abs/2503.18666 | RQ4、p. 10 | 25.4 seconds; 9.82 seconds |
| user_inspection の遅れはユーザーの応答時間で決まる | https://arxiv.org/abs/2503.18666 | RQ4、p. 10 | For user_inspection, the delay depends on the user’s response time |
| Progent の方針は、ツール名と引数についての記号的な規則で、決定的な手順で検査する | https://arxiv.org/abs/2504.11703 | 要旨、p. 1 | Every tool call is checked against such a policy through a deterministic procedure |
| 方針の更新は、狭める場合は自動で、広げる場合は明示の承認で適用する | https://arxiv.org/abs/2504.11703 | 要旨、p. 1 | either a narrowing (applied automatically) or an expansion (requiring explicit approval) |
| 規則の効果は allow と forbid、止めた後の動作は実行の終了、ユーザーの確認、メッセージを返す、の三つ | https://arxiv.org/abs/2504.11703 | Figure 2b、p. 5 | f ::= terminate execution \| request user inspection \| return msg |
| forbid の規則を allow の規則より先に評価する | https://arxiv.org/abs/2504.11703 | §4.2、p. 5 | place forbid rules before allow rules such that the forbid ones take effect first |
| 既定では、理由を書いたメッセージをエージェントに返し、作業を続けさせる | https://arxiv.org/abs/2504.11703 | §4.1、p. 5 | The tool call is not allowed due to {reason}. |
| AgentDojo で攻撃の成功率を 39.9 % から 1.0 % に、ASB で 70.3 % から 3.9 % に下げた | https://arxiv.org/abs/2504.11703 | §1、p. 2 | from 39.9% to 1.0% on AgentDojo, and from 70.3% to 3.9% on ASB |
| 人手の承認のモードでは攻撃の成功率が 0 % | https://arxiv.org/abs/2504.11703 | §8.2、p. 10 | the Manual Approval mode reduces the ASR to 0% with human review |
| AEGIS はツールの実行の経路に入り、allow、block、pending を決める | https://arxiv.org/abs/2603.12621 | §2、p. 2 | three-stage pipeline (extract, scan, policy) producing allow/block/pending decisions |
| pending では実行を止め、2 秒ごとに人の判断を問い合わせる（5 分で時間切れ） | https://arxiv.org/abs/2603.12621 | §2.2、p. 2 | the SDK suspends execution and polls for an operator decision (2 s interval, 5 min timeout) |
| pending の間は、ツールも LLM の呼出しも進まない | https://arxiv.org/abs/2603.12621 | §2.2、p. 2 | no tools execute and no further LLM calls proceed |
| 攻撃 48 件を全て実行前に止め、無害な 500 件の誤検出率は 1.2 %、遅れの中央値は 8.3 ms | https://arxiv.org/abs/2603.12621 | 要旨、p. 1 | blocks all attacks in the suite before execution; 1.2% false positive rate; 8.3 ms median latency |
| 実行後の記録は、副作用が起きる前に止められない | https://arxiv.org/abs/2603.12621 | 要旨、p. 1 | Post-execution observability can record these actions, but it cannot stop them before side effects occur. |
| Magentic-UI の仕組みは co-planning、co-tasking、action approval、answer verification、memory、multi-tasking | https://arxiv.org/abs/2507.22358 | §1、p. 3 | co-planning, co-tasking, action approval, answer verification, memory, and multi-tasking |
| ユーザーはいつでも実行を一時停止し、手直しして再開できる | https://arxiv.org/abs/2507.22358 | §4 User Oversight and Interruptions、p. 7 | Users may pause the task execution at any point |
| ActionGuard は、開発者が行動ごとに付けた取り消せなさの区分（always、maybe、never irreversible）と LLM の判定器の二段で、人の承認を求めるかを決める | https://arxiv.org/abs/2507.22358 | §6.4、p. 14 | Any agent action in Magentic-UI carries with it a pre-defined irreversibility heuristic set by the developer with three possible values |
| maybe irreversible の行動は LLM の判定器に渡す | https://arxiv.org/abs/2507.22358 | §6.4、p. 14 | we pass the action proposal to the ActionGuard judge |
| GAIA で、模擬ユーザーの助けがあると完了率が 30.3 % から 51.9 % に上がった | https://arxiv.org/abs/2507.22358 | §7.3、p. 19 | from a 30.3% task-completion rate to a 51.9% task-completion rate |
| 助けを求めたのは 10 % の課題 | https://arxiv.org/abs/2507.22358 | §7.3、p. 19 | only asks for help from the simulated user in 10% of tasks |
| AEGIS の論文は 2026 年 3 月の arXiv の第 1 版 | https://arxiv.org/abs/2603.12621 | p. 1 の欄外 | arXiv:2603.12621v1 [cs.CR] 13 Mar 2026 |
| Magentic-UI の論文は 2025 年 7 月の arXiv の第 1 版 | https://arxiv.org/abs/2507.22358 | p. 1 の欄外 | arXiv:2507.22358v1 [cs.AI] 30 Jul 2025 |
| AgentSpec の規則は、トリガー、述語、強制で書く | https://arxiv.org/abs/2503.18666 | §3、p. 4 | rules composed of a triggering event, predicate conditions and enforcement |
| AgentSpec の著者は Haoyu Wang、Christopher M. Poskitt、Jun Sun | https://arxiv.org/abs/2503.18666 | p. 1 | Haoyu Wang, Christopher M. Poskitt, and Jun Sun |
| Progent の第一著者は Tianneng Shi | https://arxiv.org/abs/2504.11703 | p. 1 | Tianneng Shi, Jingxuan He, Zhun Wang, Hongwei Li, Linyu Wu, Wenbo Guo, Dawn Song |
| AEGIS の第一著者は Aojie Yuan | https://arxiv.org/abs/2603.12621 | p. 1 | Aojie Yuan, Zhiyuan Su, Yue Zhao |
| Magentic-UI の第一著者は Hussein Mozannar | https://arxiv.org/abs/2507.22358 | p. 1 | Hussein Mozannar, Gagan Bansal, Cheng Tan, … |
| ASB は Agent Security Bench | https://arxiv.org/abs/2504.11703 | 参考文献 [57]、p. 14 | Agent security bench (ASB) |
| AEGIS の三段は、引数からの文字列の抽出、危険の検査（パターン）、方針の検証 | https://arxiv.org/abs/2603.12621 | 要旨、p. 1 | (i) deep string extraction from tool arguments, (ii) content-first risk scanning, and (iii) composable policy validation |
| AEGIS の危険の検査は 7 区分 22 のパターンを使う | https://arxiv.org/abs/2603.12621 | §2.2、Table 1、p. 2–3 | against 22 detection patterns in 7 categories |
| AgentSpec の軌跡は、状態と行動を交互に並べた列 | https://arxiv.org/abs/2503.18666 | §3、p. 4–5 | Given current trajectory τ_i = ⟨s_0 →(a_0) s_1 →(a_1) s_2 … →(a_{i−1}) s_i⟩ |
| Progent は、呼ばれたツールを対象にする規則の部分集合だけを評価する | https://arxiv.org/abs/2504.11703 | §4.2、p. 5 | we consider only a subset P_t that targets tool t |
| AgentDojo はプロンプトインジェクションのベンチマーク | https://arxiv.org/abs/2504.11703 | §8.1、p. 8 | AgentDojo [11], a state-of-the-art prompt injection benchmark |
| GAIA は 465 問の質問と答えの組で、問いにファイルや画像が付くことがある | https://arxiv.org/abs/2507.22358 | §7.1、p. 15 | GAIA [47], which consists of 465 question–answer pairs |

## Claude Code の四つの仕組み

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| フックを書ける場所は、設定ファイル 3 種、managed settings、プラグインの hooks/hooks.json、スキルのフロントマター、サブエージェントのフロントマター | https://code.claude.com/docs/en/hooks | Hook locations | Location 表の 7 行 |
| スキルのフックは、スキルを呼んだ後、セッションの終わりまで動く | https://code.claude.com/docs/en/hooks | Hook locations | The rest of the session once the skill is invoked |
| サブエージェントのフックは、そのサブエージェントが動く間だけ動き、Stop は SubagentStop に変わる | https://code.claude.com/docs/en/hooks | Hooks in skills and agents | Claude Code converts a `Stop` hook here to `SubagentStop` |
| 設定ファイル、managed settings、プラグインのフックはサブエージェントの中でも動き、入力に agent_id と agent_type が入る | https://code.claude.com/docs/en/hooks | Hook locations | the input carries the `agent_id` and `agent_type` common input fields that identify the subagent |
| プロジェクトのサブエージェントのフロントマターのフックは、ワークスペースの信頼の後に動き、`-p` のセッションは信頼に数えない | https://code.claude.com/docs/en/hooks | Hooks in skills and agents | A `-p` session doesn't count as accepting it. |
| プラグインのサブエージェントでは hooks、mcpServers、permissionMode を無視する | https://code.claude.com/docs/en/sub-agents | Choose the subagent scope | plugin subagents don't support the `hooks`, `mcpServers`, or `permissionMode` frontmatter fields |
| プラグインの作者は、フックを hooks/hooks.json に、MCP サーバーを .mcp.json に入れる | https://code.claude.com/docs/en/sub-agents | Choose the subagent scope | ship the hooks in the plugin's `hooks/hooks.json` and the MCP servers in its `.mcp.json` |
| プラグインには skills、agents、hooks、mcpServers、channels などを入れられる | https://code.claude.com/docs/en/plugins-reference | Manifest の項目の表 | `channels`, `skills`, `agents`, `hooks`, `mcpServers` |
| スキルには SKILL.md のほか、参照ファイルと実行するスクリプトを置ける | https://code.claude.com/docs/en/skills | Add supporting files | scripts/helper.py (utility script - executed, not loaded) |
| スキルのフロントマターに hooks、context、agent を書ける | https://code.claude.com/docs/en/skills | Frontmatter reference | `hooks`, `context: fork`, `agent` |
| Agent SDK は Claude Code の組込みツール、フック、サブエージェント、MCP、権限、セッションを Python と TypeScript で使えるライブラリ | https://code.claude.com/docs/en/agent-sdk/overview | Capabilities | A library that runs the Claude Code binary |
| SDK のフックの一部は TypeScript だけにある（例：MessageDisplay、SessionStart） | https://code.claude.com/docs/en/agent-sdk/hooks | Available hooks | Python SDK: No / TypeScript SDK: Yes |
| SDK のフックは、コールバックの関数として定義する | https://code.claude.com/docs/en/agent-sdk/hooks | How hooks work | Define a hook callback that receives tool call details |
| managed settings は組織が配る設定で、自分の設定ファイルや --settings では上書きできない | https://code.claude.com/docs/en/settings | Settings precedence | Nothing in your own settings files or `--settings` overrides a managed key |

## フックのイベント、出力、種類

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| フックのイベントは 33 種類 | https://code.claude.com/docs/en/hooks | Hook lifecycle の表 | SessionStart から SessionEnd までの 33 行 |
| フックの種類は command、http、mcp_tool、prompt、agent の五つ | https://code.claude.com/docs/en/hooks | Hook handler fields | There are five types |
| agent フックは試験的な機能 | https://code.claude.com/docs/en/hooks | Agent-based hooks | Agent hooks are experimental. |
| agent フックは Read、Grep、Glob を使うサブエージェントを起動し、最大 50 ターンで ok を返す | https://code.claude.com/docs/en/hooks | How agent hooks work | After up to 50 turns, the subagent returns a structured `{ "ok": true/false }` decision |
| prompt と agent を含む五つの種類が使えるイベントは PreToolUse、PostToolUse、Stop、SubagentStop など 12 | https://code.claude.com/docs/en/hooks | Prompt-based hooks | Events that support all five hook types の 12 行 |
| SubagentStart と MessageDisplay と ConfigChange は command、http、mcp_tool だけ | https://code.claude.com/docs/en/hooks | Prompt-based hooks | Events that support `command`, `http`, and `mcp_tool` hooks but not `prompt` or `agent` |
| 既定の timeout は command、http、mcp_tool が 600 秒、prompt が 30 秒、agent が 60 秒 | https://code.claude.com/docs/en/hooks | Common fields | Defaults: 600 for `command`, `http`, and `mcp_tool`; 30 for `prompt`; 60 for `agent` |
| MessageDisplay の既定の timeout は 10 秒 | https://code.claude.com/docs/en/hooks | Common fields | to 10 on MessageDisplay |
| HTTP フックは入力の JSON を POST し、応答の本文を同じ JSON の形で読む | https://code.claude.com/docs/en/hooks | HTTP hook fields | The response body uses the same JSON output format as command hooks. |
| HTTP フックは v2.1.63 で加わった | https://code.claude.com/docs/en/changelog | 2.1.63 | Added HTTP hooks, which can POST JSON to a URL and receive JSON |
| mcp_tool のフックは v2.1.118 で加わった | https://code.claude.com/docs/en/changelog | 2.1.118 | Hooks can now invoke MCP tools directly via `type: "mcp_tool"` |
| SessionStart の起動時と Setup の mcp_tool フックは飛ばされる | https://code.claude.com/docs/en/hooks | Events that fire before MCP servers are available | Claude Code skips their `mcp_tool` hooks without calling the tool |
| 終了コード 2 で止められるイベントと止められないイベントがある | https://code.claude.com/docs/en/hooks | Exit code 2 behavior per event | 表の Can block? の列 |
| PostToolUse の終了コード 2 は、stderr を Claude に見せるだけで、ツールは実行済み | https://code.claude.com/docs/en/hooks | Exit code 2 behavior per event | Shows stderr to Claude; the tool already ran |
| SubagentStart は終了コード 2 で止められない | https://code.claude.com/docs/en/hooks | Exit code 2 behavior per event | Shows stderr to user only |
| MessageDisplay は止められず、元の文を表示する | https://code.claude.com/docs/en/hooks | Exit code 2 behavior per event | The original text is displayed |
| PreToolUse の判定は permissionDecision の allow、deny、ask、defer | https://code.claude.com/docs/en/hooks | Decision control | `permissionDecision` (allow/deny/ask/defer) |
| 複数の PreToolUse フックの判定の優先順位は deny > defer > ask > allow | https://code.claude.com/docs/en/hooks | PreToolUse decision control | precedence is `deny` > `defer` > `ask` > `allow` |
| deny の理由は Claude に見え、ask の理由はユーザーに見える | https://code.claude.com/docs/en/hooks | PreToolUse decision control | For `"ask"`, shown to the user in the permission prompt. … For `"deny"`, shown to Claude. |
| updatedInput は入力全体を置き換える | https://code.claude.com/docs/en/hooks | PreToolUse decision control | Replaces the entire input object |
| 入力を書き換えられるのは PreToolUse、PermissionRequest、PostToolUse（updatedToolOutput）で、UserPromptSubmit はプロンプトを置き換えられない | https://code.claude.com/docs/en/hooks | Decision control | `UserPromptSubmit`: can't replace the prompt; it only injects `additionalContext` alongside it |
| updatedToolOutput が全てのツールで使えるのは v2.1.121 から | https://code.claude.com/docs/en/changelog | 2.1.121 | PostToolUse hooks can now replace tool output for all tools via `hookSpecificOutput.updatedToolOutput` |
| additionalContext は system reminder で包まれ、イベントで決まる位置に入る | https://code.claude.com/docs/en/hooks | Add context for Claude | Claude Code wraps the string in a system reminder |
| SessionStart と SubagentStart の additionalContext は会話の始め、最初のプロンプトの前に入る | https://code.claude.com/docs/en/hooks | Add context for Claude | at the start of the conversation, before the first prompt |
| PreToolUse と PostToolUse の additionalContext はツールの結果の隣に入る | https://code.claude.com/docs/en/hooks | Add context for Claude | next to the tool result |
| additionalContext などの文字列は 1 万字まで | https://code.claude.com/docs/en/hooks | JSON output | capped at 10,000 characters |
| 文字列は事実の文で書くよう勧めている | https://code.claude.com/docs/en/hooks | Add context for Claude | Write the text as factual statements rather than imperative system instructions. |
| continue: false は Claude の処理を止める。PreToolUse の呼出しを止めるには deny も返す | https://code.claude.com/docs/en/hooks | JSON output | It doesn't block a `PreToolUse` tool call, so to do that, also return `permissionDecision: "deny"` |
| 非同期のフックは判定に効かない | https://code.claude.com/docs/en/hooks | Run hooks in the background | Async hooks can't block or control Claude's behavior |
| PreToolUse の判定は deny と ask のルールを飛ばさない | https://code.claude.com/docs/en/permissions | Precedence among rules, hooks, and mods | PreToolUse hook decisions don't bypass permission rules. |
| 終了コード 2 のフックは、allow のルールより先にツールの呼出しを止める | https://code.claude.com/docs/en/permissions | Precedence among rules, hooks, and mods | A hook that exits with code 2 stops the tool call before permission rules are evaluated |
| prompt フックは、入力とプロンプトを Claude のモデルに送り、1回で判定させる | https://code.claude.com/docs/en/hooks | Hook handler fields | send a prompt to a Claude model for single-turn evaluation |
| agent フックは発火するたびにサブエージェントを起動する | https://code.claude.com/docs/en/hooks | How agent hooks work | Claude Code spawns a subagent with your prompt and the hook's JSON input |
| UserPromptSubmit の終了コード 2 はプロンプトを止める | https://code.claude.com/docs/en/hooks | Exit code 2 behavior per event | Blocks the prompt, so it never reaches Claude. |
| UserPromptSubmit の additionalContext はプロンプトの隣に入る | https://code.claude.com/docs/en/hooks | Add context for Claude | alongside the submitted prompt |
| Stop と SubagentStop の additionalContext はターンの終わりに入る | https://code.claude.com/docs/en/hooks | Add context for Claude | at the end of the turn |
| PermissionRequest は decision.behavior で allow か deny を返し、allow のとき updatedInput で入力を変える | https://code.claude.com/docs/en/hooks | PermissionRequest decision control | `"allow"` grants the permission, `"deny"` denies it |
| TaskCreated は終了コード 2 でタスクの作成を取り消し、TaskCompleted は完了を止める | https://code.claude.com/docs/en/hooks | Exit code 2 behavior per event | Rolls back the task creation / Prevents the task from being marked as completed |
| ConfigChange の終了コード 2 は設定の変更を止める（policy_settings を除く） | https://code.claude.com/docs/en/hooks | Exit code 2 behavior per event | Blocks the configuration change from taking effect (except `policy_settings`) |
| MessageDisplay は displayContent で表示の文を置き換える | https://code.claude.com/docs/en/hooks | Decision control | `displayContent` replaces the displayed text on screen |
| SessionStart と Setup は command と mcp_tool だけを使え、ほかのイベントは少なくとも command、http、mcp_tool を使える | https://code.claude.com/docs/en/hooks | Prompt-based hooks | They don't support `http`, `prompt`, or `agent` hooks. |
| prompt と agent のフックは `$ARGUMENTS` でフックの入力の JSON をプロンプトに入れる | https://code.claude.com/docs/en/hooks | Prompt and agent hook fields | Use `$ARGUMENTS` as a placeholder for the hook input JSON. |
| command フックはシェルのコマンドを動かす | https://code.claude.com/docs/en/hooks | Hook handler fields | run a shell command |
| prompt と agent を使える 12 のイベントは PermissionDenied、PostToolBatch、PostToolUse、PostToolUseFailure、PreToolUse、Stop、SubagentStop、TaskCompleted、TaskCreated、TeammateIdle、UserPromptExpansion、UserPromptSubmit | https://code.claude.com/docs/en/hooks | Prompt-based hooks | Events that support all five hook types の一覧 |

## 検閲：送る前のブロックと保留

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| MCP ツールは mcp__<server>__<tool> の名前で PreToolUse の matcher に当たる | https://code.claude.com/docs/en/hooks | Match MCP tools | MCP tools follow the naming pattern `mcp__<server>__<tool>` |
| 同期のフックは、終わるまで Claude の実行を止める | https://code.claude.com/docs/en/hooks | Run hooks in the background | By default, hooks block Claude's execution until they complete. |
| Stop の入力には stop_hook_active と last_assistant_message が入る | https://code.claude.com/docs/en/hooks | Stop input | Stop hooks receive `stop_hook_active`, `last_assistant_message` |
| Stop は Claude が応答を終えたときに動く | https://code.claude.com/docs/en/hooks | Hook lifecycle の表 | When Claude finishes responding |
| decision: "block" と reason で、Claude は止まらずに続ける | https://code.claude.com/docs/en/hooks | Stop decision control | `"block"` prevents Claude from stopping |
| Stop フックが続けて 8 回差し戻すと、次の block は無視される | https://code.claude.com/docs/en/hooks | Stop input | after stop hooks have continued the turn eight times in a row, Claude Code overrides the next block and ends the turn |
| 回数はツールを呼ぶたびに 0 に戻り、CLAUDE_CODE_STOP_HOOK_BLOCK_CAP で上限を変えられる | https://code.claude.com/docs/en/hooks | Stop input | The count of consecutive continuations resets each time Claude calls a tool. |
| トランスクリプトは非同期に書かれ、最新のメッセージが入っていないことがある | https://code.claude.com/docs/en/hooks | Common input fields | The transcript file is written asynchronously and may lag the in-memory conversation |
| MessageDisplay はアシスタントの文が流れる間に、行のまとまりごとに動く | https://code.claude.com/docs/en/hooks | MessageDisplay | each time a batch of newly completed lines is ready to render, the hook runs once |
| MessageDisplay は表示だけを変え、トランスクリプトと Claude が見る文は元のまま | https://code.claude.com/docs/en/hooks | MessageDisplay | The transcript and what Claude sees keep the original text |
| MessageDisplay はフックが返るまで各まとまりの表示を待つ | https://code.claude.com/docs/en/hooks | MessageDisplay | Claude Code holds each batch until your hook returns |
| MessageDisplay は失敗か時間切れで元の文を表示する | https://code.claude.com/docs/en/hooks | MessageDisplay | If the hook fails or times out, Claude Code displays the original text. |
| MessageDisplay は matcher を持たず、文を流す全てのアシスタントのメッセージで動く | https://code.claude.com/docs/en/hooks | MessageDisplay | fires for every assistant message that streams text |
| `-p` と SDK では、MessageDisplay はメッセージごとに 1 回、全文で動く | https://code.claude.com/docs/en/hooks | MessageDisplay | MessageDisplay runs once per assistant message instead of once per batch of lines |
| MessageDisplay は v2.1.152 で加わった | https://code.claude.com/docs/en/changelog | 2.1.152 | Added a `MessageDisplay` hook event |
| AskUserQuestion は PreToolUse の入力に questions が入る | https://code.claude.com/docs/en/hooks | PreToolUse input、AskUserQuestion | Questions to present, each with a `question` string |
| SubagentHandback を deny すると、Claude Code はサブエージェントに 3 回まで再送を求める | https://code.claude.com/docs/en/hooks | PreToolUse `ask` decisions in auto mode | Claude Code then tells the subagent, up to three times, that its report wasn't delivered |
| SubagentHandback は auto モードでだけ与えられる | https://code.claude.com/docs/en/tools-reference | Tools の表 | Provided only in auto mode |
| defer は `-p` の非対話モードで、ターンに 1 回のツールの呼出しのときだけ効く | https://code.claude.com/docs/en/hooks | Defer a tool call for later | only in non-interactive mode with the `-p` flag, and only when Claude makes a single tool call in the turn |
| defer で止めた呼出しは、`claude -p --resume` で PreToolUse がもう一度動く | https://code.claude.com/docs/en/hooks | Defer a tool call for later | The same tool call fires `PreToolUse` again. |
| defer には時間切れも再試行の上限もない | https://code.claude.com/docs/en/hooks | Defer a tool call for later | There is no timeout or retry limit. |
| defer は v2.1.89 で加わった | https://code.claude.com/docs/en/changelog | 2.1.89 | Added `"defer"` permission decision to `PreToolUse` hooks |
| ask はユーザーに確認を求め、表示に設定の出どころの印が付く | https://code.claude.com/docs/en/hooks | PreToolUse decision control | `[settings]` / `[plugin:<name>]` / `[skill]` |
| チャンネルは、許可を求めるプロンプトを別の端末へ中継できる | https://code.claude.com/docs/en/channels-reference | Relay permission prompts | Claude Code applies whichever answer arrives first and closes the other |
| stop_hook_active は、Stop フックの差戻しで続いているときに true | https://code.claude.com/docs/en/hooks | Stop input | The `stop_hook_active` field is `true` when Claude Code is already continuing as a result of a stop hook. |
| last_assistant_message は最後の応答の文を持つ | https://code.claude.com/docs/en/hooks | Stop input | The `last_assistant_message` field contains the text content of Claude's final response |
| ask の理由は許可のプロンプトでユーザーに見え、`-p` で答える人がいないと呼出しは拒否になる | https://code.claude.com/docs/en/hooks | PreToolUse decision control | When Claude Code denies the call in a `-p` run where no one can answer that prompt, Claude reads the reason in the tool result instead. |
| PermissionRequest は Claude Code が許可を求める直前に動く | https://code.claude.com/docs/en/hooks | PermissionRequest | Runs when Claude Code is about to ask you for permission to use a tool. |

## 校正者の起動と受け取るもの

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| サブエージェントは、既定でメインの会話から 3 層下までサブエージェントを起動できる | https://code.claude.com/docs/en/sub-agents | Let subagents spawn their own subagents | up to three layers below the main conversation |
| 深さは CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH で変え、1 で入れ子を止める | https://code.claude.com/docs/en/sub-agents | Let subagents spawn their own subagents | Set `1` to turn nesting off. |
| 既定の深さ 3 は v2.1.219 から | https://code.claude.com/docs/en/changelog | 2.1.219 | Subagents can now spawn nested subagents up to depth 3 by default |
| 同時に動くサブエージェントは既定で 20 体まで | https://code.claude.com/docs/en/sub-agents | Concurrent subagent limit | when 20 subagents are running in a session, spawning another with the Agent tool fails |
| サブエージェントの定義では、Agent(type) の型の一覧は無視される | https://code.claude.com/docs/en/sub-agents | Restrict which subagents can be spawned | any type list inside the parentheses is ignored |
| 起動したサブエージェントを読み取りだけにするには、tools から Agent を外す | https://code.claude.com/docs/en/sub-agents | Let subagents spawn their own subagents | omit `Agent` from its `tools` list or add it to `disallowedTools` |
| Agent ツールの呼出しは毎回新しいインスタンスを作る | https://code.claude.com/docs/en/sub-agents | Resume subagents | Each subagent invocation creates a new instance rather than continuing an earlier one. |
| SendMessage は終わったサブエージェントを、会話の履歴を持ったまま再開する | https://code.claude.com/docs/en/sub-agents | Resume subagents | Resumed subagents retain their full conversation history |
| SendMessage は agent teams を有効にしなくても使える | https://code.claude.com/docs/en/sub-agents | Resume subagents | `SendMessage` doesn't require agent teams to be enabled |
| サブエージェントは、親の会話の履歴、呼んだスキル、読んだファイルを見ない | https://code.claude.com/docs/en/sub-agents | What loads at startup | It doesn't see your conversation history, the skills you've already invoked, or the files Claude has already read. |
| 最初のコンテクストは、システムプロンプト、タスクのメッセージ、CLAUDE.md、git status、事前に読み込むスキル、ほかのエージェントの一覧 | https://code.claude.com/docs/en/sub-agents | What loads at startup | A non-fork subagent's initial context contains の 6 項目 |
| システムプロンプトは定義ファイルの本文に環境の情報を足したもので、Claude Code のシステムプロンプトは入らない | https://code.claude.com/docs/en/sub-agents | What loads at startup | the agent's own prompt plus environment details that Claude Code appends, not the Claude Code system prompt |
| omitClaudeMd を付けると、CLAUDE.md は managed policy のファイルだけになる | https://code.claude.com/docs/en/sub-agents | What loads at startup | loads only the managed policy files |
| git status を受け取るかは変えられず、Explore と Plan だけが飛ばす | https://code.claude.com/docs/en/sub-agents | What loads at startup | You can't change which subagents receive git status. |
| ほかのエージェントの一覧は、tools に SendMessage があるときだけ入る | https://code.claude.com/docs/en/sub-agents | What loads at startup | The roster appears only when the subagent's tools include `SendMessage` |
| メインの会話の自動メモリーはサブエージェントに入らない | https://code.claude.com/docs/en/sub-agents | What loads at startup | the main conversation's auto memory isn't loaded |
| omitClaudeMd は v2.1.271 で加わった | https://code.claude.com/docs/en/changelog | 2.1.271 | `omitClaudeMd` |
| skills に挙げたスキルは全文を起動時に入れる（32 個まで） | https://code.claude.com/docs/en/sub-agents | Preload skills into subagents | up to the first 32 distinct names in the list |
| tools と disallowedTools でツールを決め、両方あれば disallowedTools を先に適用する | https://code.claude.com/docs/en/sub-agents | Restrict which tools a subagent can use | `disallowedTools` is applied first |
| Write(path) のルールはパスで照合されず、Edit(path) で書く | https://code.claude.com/docs/en/permissions | `Write(path)`, `Glob(path)`, and `Grep(path)` rules don't match | use `Edit(docs/**)` in place of `Write(docs/**)` |
| Read と Edit の deny のルールは、Python や Node のスクリプトのように間接にファイルを開くサブプロセスには効かない | https://code.claude.com/docs/en/permissions | What `Read` and `Edit` rules cover | arbitrary subprocesses that read or write files indirectly, like a Python or Node script |
| SubagentStop の decision: "block" は、reason を次の指示としてサブエージェントに渡し、動かし続ける | https://code.claude.com/docs/en/hooks | SubagentStop | keeps the subagent running and delivers `reason` to the subagent as its next instruction |
| SubagentStop の入力には agent_transcript_path と last_assistant_message が入る | https://code.claude.com/docs/en/hooks | SubagentStop input | `agent_transcript_path`, and `last_assistant_message` |
| SubagentStop は Claude Code 自身の内部のエージェントでも動き、そのとき agent_type は空になりうる | https://code.claude.com/docs/en/hooks | SubagentStop input | SubagentStop fires when one of those finishes too |
| Agent ツールの入力は prompt、description、subagent_type、model | https://code.claude.com/docs/en/hooks | PreToolUse input、Agent | `prompt`, `description`, `subagent_type`, `model` |
| Edit のルールは、ファイルを編集する全ての組込みツールに効く | https://code.claude.com/docs/en/permissions | What `Read` and `Edit` rules cover | `Edit` rules apply to all built-in tools that edit files. |
| managed policy の CLAUDE.md は、IT 部門か DevOps が管理する組織全体の指示 | https://code.claude.com/docs/en/memory | Choose where to put CLAUDE.md files の表 | Organization-wide instructions managed by IT/DevOps |

## 状態の記録

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| 共通の入力は session_id、prompt_id、transcript_path、cwd、permission_mode、hook_event_name など | https://code.claude.com/docs/en/hooks | Common input fields | 表の行 |
| SubagentStart の入力は agent_id と agent_type で、親を示す項目は書かれていない | https://code.claude.com/docs/en/hooks | SubagentStart input | SubagentStart hooks receive `agent_id` … and `agent_type` |
| SubagentStart は止められないが、サブエージェントにコンテクストを足せる | https://code.claude.com/docs/en/hooks | SubagentStart input | SubagentStart hooks can't block subagent creation, but they can inject context into the subagent. |
| Agent ツールの PostToolUse は tool_response に agentId、status、content、totalToolUseCount などを受け取る | https://code.claude.com/docs/en/hooks | PreToolUse input、Agent | `status`, `agentId`, `content`, `totalToolUseCount` |
| バックグラウンドのサブエージェントでは、起動の時点で async_launched と agentId が返る | https://code.claude.com/docs/en/hooks | PreToolUse input、Agent | It has `status: "async_launched"`, `agentId` |
| サブエージェントのトランスクリプトは subagents/agent-{agentId}.jsonl | https://code.claude.com/docs/en/sub-agents | Resume subagents | Each transcript is stored as `agent-{agentId}.jsonl`. |
| トランスクリプトの形式は Claude Code の内部のもので、版で変わる | https://code.claude.com/docs/en/monitoring-usage | Event correlation attributes | The transcript entry format is internal to Claude Code and changes between versions |
| OpenTelemetry のイベントは agent_id と parent_agent_id を持つ（parent_agent_id は v2.1.310 以降） | https://code.claude.com/docs/en/monitoring-usage | Standard attributes | `parent_agent_id`: … Requires Claude Code v2.1.310 or later |
| subagent_completed のイベントは種類、ツールの回数、実行時間を持つ | https://code.claude.com/docs/en/monitoring-usage | Subagent completed event | `agent_type`, `total_tool_uses`, `duration_ms` |
| OTEL_LOG_RAW_API_BODIES で、システムプロンプト、メッセージ、ツールを含むリクエストの本文を記録できる | https://code.claude.com/docs/en/monitoring-usage | API request body event | JSON-serialized Messages API request parameters, such as the system prompt, messages, and tools |
| トレースは試験版で、サブエージェントのスパンは親の Agent ツールのスパンの下に入る | https://code.claude.com/docs/en/monitoring-usage | Traces (beta)、Span hierarchy | the subagent's API and tool spans nest under the parent's |
| TaskCreated の入力は task_id、task_subject、task_description など | https://code.claude.com/docs/en/hooks | TaskCreated input | `task_id`, `task_subject`, and optionally `task_description` |
| TaskCreated は Task のツールがないセッションでは動かない | https://code.claude.com/docs/en/hooks | TaskCreated | In a session without the Task tools, this event doesn't fire. |
| InstructionsLoaded は CLAUDE.md か .claude/rules のファイルを読み込んだときに動く | https://code.claude.com/docs/en/hooks | Hook lifecycle の表 | When a CLAUDE.md or `.claude/rules/*.md` file is loaded into context |
| 端末では、入れ子のサブエージェントを木の形でパネルに表示する | https://code.claude.com/docs/en/sub-agents | Let subagents spawn their own subagents | Claude Code shows nested subagents as a tree in the subagent panel |
| agent_type は、`--agent` を使うセッションか、サブエージェントの中でフックが動くときに入る | https://code.claude.com/docs/en/hooks | Common input fields | Present when the session uses `--agent` or the hook fires inside a subagent. |
| agent_id は、フックが動いたサブエージェントかチームのメンバーを示す | https://code.claude.com/docs/en/hooks | Common input fields | Unique identifier for the subagent or in-process teammate the hook fires in. |

## 管理 GUI と MCP、セッションへの指示

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| Claude Code の MCP のトランスポートは http、sse、stdio、ws | https://code.claude.com/docs/en/mcp | Installing MCP servers | Option 1 から Option 4 |
| SSE のトランスポートは非推奨 | https://code.claude.com/docs/en/mcp | Option 2 | The SSE (Server-Sent Events) transport is deprecated. |
| MCP の仕様の標準のトランスポートは stdio と Streamable HTTP | https://modelcontextprotocol.io/specification/2026-07-28/basic/transports | Overview | stdio / Streamable HTTP |
| サーバーは JSON-RPC のリクエストを始めない | https://modelcontextprotocol.io/specification/2026-07-28/basic/transports | Messages | servers do not initiate JSON-RPC requests and clients do not send JSON-RPC responses |
| Sampling は 2026-07-28 の版で非推奨 | https://modelcontextprotocol.io/specification/2026-07-28/client/sampling | 冒頭 | The Sampling feature is deprecated as of protocol version `2026-07-28` |
| ツールの呼出しには、拒否できる人間が入るべきである | https://modelcontextprotocol.io/specification/2026-07-28/server/tools | 冒頭の注 | there SHOULD always be a human in the loop with the ability to deny tool invocations |
| `_meta["anthropic/requiresUserInteraction"]` のツールは毎回確認を求め、フックの allow でも飛ばせない | https://code.claude.com/docs/en/mcp | Require approval for a specific tool | Claude Code shows that tool's permission prompt on every call |
| MCP のリソースは @ で参照し、一覧と読込みのツールが自動で付く | https://code.claude.com/docs/en/mcp | Use MCP resources | Claude Code automatically provides tools to list and read MCP resources |
| チャンネルはリサーチプレビュー | https://code.claude.com/docs/en/channels | 冒頭の注 | Channels are in research preview. |
| チャンネルは同じマシンで動く MCP サーバーで、stdio でつながる | https://code.claude.com/docs/en/channels-reference | Overview | Claude Code spawns it as a subprocess and communicates over stdio. |
| Webhook のチャンネルは、ローカルの HTTP のポートで受けた内容を Claude に送る | https://code.claude.com/docs/en/channels-reference | Overview | your server listens on a local HTTP port |
| 自作のチャンネルは許可の一覧になく、--dangerously-load-development-channels で試す | https://code.claude.com/docs/en/channels-reference | What you need | Use `--dangerously-load-development-channels` to test locally. |
| イベントは届いた順に処理し、忙しい間に届いたものは次のターンにまとめて渡す | https://code.claude.com/docs/en/channels-reference | Notification format | they're delivered together on the next turn |
| Claude Code は通知を受けたことを返さない | https://code.claude.com/docs/en/channels-reference | Notification format | Claude Code doesn't acknowledge notifications. |
| セッション間のメッセージは、Windows では v2.1.234 以降で使える | https://code.claude.com/docs/en/cross-session-messaging | 冒頭の注 | On native Windows, it requires Claude Code v2.1.234 or later. |
| 受け手は、動いているターンではツールの呼出しの合間に読み、待機中なら新しいターンを始める | https://code.claude.com/docs/en/cross-session-messaging | Message delivery | When the receiving session is idle, Claude Code starts a new turn with the message. |
| 受信のソケットは、Windows では名前付きパイプで、トークンの認証が要る | https://code.claude.com/docs/en/cross-session-messaging | The session's inbox socket | a named pipe on native Windows |
| ソケットのパスとトークンは、フックと Bash のコマンドに環境変数で渡る | https://code.claude.com/docs/en/cross-session-messaging | The session's inbox socket | Claude Code exports it to hooks and Bash commands |
| 別のセッションからのメッセージは承認にならず、設定を変えさせない | https://code.claude.com/docs/en/cross-session-messaging | How a session treats an incoming message | It can't approve anything |
| Agent SDK のストリーミング入力では、メッセージを順に入れ、中断できる | https://code.claude.com/docs/en/agent-sdk/streaming-vs-single-mode | Benefits | send multiple messages that process sequentially, with ability to interrupt |
| Monitor ツールは WebSocket を開き、届くメッセージをイベントとして Claude に渡せる | https://code.claude.com/docs/en/tools-reference | Tools の表 | Can also open a WebSocket and treat each incoming message as an event. |
| TaskStop は動いているバックグラウンドのタスクと名前の付いたエージェントを止める | https://code.claude.com/docs/en/tools-reference | Tools の表 | Stops a running background task by ID. |
| 人が /tasks で止めたサブエージェントは自動で再開しない | https://code.claude.com/docs/en/sub-agents | Resume subagents | doesn't auto-resume |
| 端末では、サブエージェントのトランスクリプトを開き、追加のメッセージを送れる | https://code.claude.com/docs/en/sub-agents | Observe and steer running forks | With a fork's or subagent's transcript open, follow-up messages and skills go to that agent. |
| チャンネルは notifications/claude/channel の通知でイベントを送る | https://code.claude.com/docs/en/channels-reference | What you need | Emit `notifications/claude/channel` events when something happens |
| チャンネルは、動いているセッションにイベントを送る MCP サーバー | https://code.claude.com/docs/en/channels | 冒頭 | A channel is an MCP server that pushes events into your running Claude Code session |
| SDK の stop_task で止めたサブエージェントは自動で再開しない | https://code.claude.com/docs/en/sub-agents | Resume subagents | A subagent you stopped yourself, with `x` in `/tasks` or an SDK `stop_task` request, doesn't auto-resume. |
| トランスポートは、サーバーが送る応答と通知をクライアントに届ける | https://modelcontextprotocol.io/specification/2026-07-28/basic/transports | Messages | A binding MUST deliver client-sent requests and notifications to the server, and server-sent responses and notifications to the client. |

## 通信、権限、設定の保護

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| SendMessage はツールの一つで、チームのメンバー、再開するサブエージェント、ほかのセッションに送る | https://code.claude.com/docs/en/tools-reference | Tools の表 | Sends a message to another agent |
| PreToolUse は EndConversation を除く全てのツールで動く | https://code.claude.com/docs/en/permissions | Extend permissions with hooks | PreToolUse hooks run before the permission prompt, for every tool except EndConversation |
| agent teams は試験的で、既定で無効 | https://code.claude.com/docs/en/agent-teams | 冒頭の注 | Agent teams are experimental and disabled by default. |
| チームのメールボックスは ~/.claude/teams/{team-name}/inboxes/{agent-name}.json | https://code.claude.com/docs/en/agent-teams | Architecture | Each agent's mailbox is a JSON file |
| `-p` と SDK のセッションではチームのメンバーを起動しない | https://code.claude.com/docs/en/agent-teams | Enable agent teams | Claude doesn't spawn teammates |
| auto モードの分類器は、エージェントの間の各メッセージを届ける前に見る | https://code.claude.com/docs/en/agent-teams | Messages between agents | It reviews each message before Claude Code delivers it |
| TeammateIdle、TaskCreated、TaskCompleted は終了コード 2 で止めて差し戻せる | https://code.claude.com/docs/en/agent-teams | Enforce quality gates with hooks | Exit with code 2 to prevent completion and send feedback. |
| エージェントからのメッセージは、許可の設定、CLAUDE.md、設定を変えられない | https://code.claude.com/docs/en/sub-agents | Resume subagents | no agent message can change a subagent's permission settings, `CLAUDE.md`, or configuration |
| 設定の優先順位は managed、コマンドライン、ローカル、プロジェクト、ユーザー | https://code.claude.com/docs/en/settings | Settings precedence | managed settings, command line, project local, shared project, user |
| permissions.allow のような一覧は、上書きせずに合わせる | https://code.claude.com/docs/en/settings | Lists merge instead of overriding | Claude Code combines the lists instead of picking one |
| フックの項目は、設定の階層をまたいで合わさる | https://code.claude.com/docs/en/hooks | Hook locations | Hook entries merge across settings levels rather than replacing each other |
| allowManagedHooksOnly は、ユーザー、プロジェクト、ローカル、プラグインのフックを止める | https://code.claude.com/docs/en/hooks | Hook locations | Your user, project, local, and plugin hooks are blocked. |
| .claude は保護されたパスで、default と acceptEdits では確認を求め、dontAsk では拒み、bypassPermissions では許す | https://code.claude.com/docs/en/permission-modes | Protected paths | `default`, `acceptEdits`: Prompted; `dontAsk`: Denied; `bypassPermissions`: Allowed |
| allow のルールは保護されたパスへの書込みを事前に許さない | https://code.claude.com/docs/en/permission-modes | Protected paths | `permissions.allow` rules in settings files do not pre-approve protected-path writes. |
| ConfigChange はユーザー、プロジェクト、ローカルの設定とスキルのファイルの変更で動き、止められる（policy_settings を除く） | https://code.claude.com/docs/en/hooks | ConfigChange | `policy_settings` changes can't be blocked. |
| ConfigChange で止めた変更は、ユーザーにも Claude にも知らされない | https://code.claude.com/docs/en/hooks | ConfigChange decision control | A blocked change surfaces no message to you or to Claude |
| Agent(名前) の deny のルールで、使えるサブエージェントを減らせる | https://code.claude.com/docs/en/permissions | Agent (subagents) | Use `Agent(AgentName)` rules to control which subagents Claude can use |

## 既存の調査

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| additionalContext の位置と、事実の文で書く勧めは既存の調査で扱った | docs/society/survey/context-order.md | 「フックと Claude Code が足すコンテクストの位置」 | 位置はイベントで決まる |
| 検閲は経路の上では regimentation で、弱いルールなどは enforcement の性質を持つ | docs/society/survey/organization.md | 「このスキルの検閲の位置付け」 | 校正を通らない文章は送り先に届かない |
| サブエージェントは成果をファイルに書き、親にはファイルの場所を返す | docs/translation/survey/split-translation.md | 「Anthropic の2つの記事」 | 既存の調査の記述 |
| 翻訳の手順のレビューエージェントの入力 $C_{\mathrm{rev}}$ は、ルール、用語集、見出しと原文と訳文の組 | docs/translation/standard/context.md | 「各エージェントの入力」 | C_rev(b, k, f) = (R_{k,f}, T, {(h(u), s(u), j_{k-1}(u))}) |
