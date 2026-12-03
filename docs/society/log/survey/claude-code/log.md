# Claude Code の機能でスキルを実装できる範囲の調査：作業のログ

docs/society/survey/claude-code.md を書いた作業の経緯である。指示は docs/society/prompts/surveyor.md と docs/society/prompts/topics/claude-code.md にある。

## 資料の取得と読んだ範囲

Claude Code と Agent SDK のドキュメントは、各ページの .md 版を 2026-11-16 に curl で取得した。ページは長いので、見出しの一覧を取り、問いに関わる節を読んだ。changelog は版ごとに分け、機能の名前で最も古い版を探した。MCP の仕様は https://modelcontextprotocol.io/specification/latest の転送先が 2026-07-28 版で、その版の .md を取得した。

`claude --version` は PATH になかった。デスクトップ アプリが動かしている CLI（%LOCALAPPDATA%\Claude-Data の下）で実行し、`2.1.325 (Claude Code)` を得た。

arXiv の論文は curl で PDF を取り、PyMuPDF でテキストにした。読んだのは要旨、序論、主張に使った節と表である。

| 範囲 | 資料 |
|---|---|
| 本文の一部 | AgentSpec、Progent、AEGIS、Magentic-UI。Claude Code の hooks、skills、sub-agents、plugins-reference、permissions、permission-modes、settings、memory、mcp、channels、channels-reference、cross-session-messaging、agent-teams、monitoring-usage、tools-reference、changelog。Agent SDK の overview、hooks、streaming-vs-single-mode。MCP の仕様の Transports と Tools |
| 取得して出典の記録だけに使ったもの | Claude Code の plugins、managed-settings、headless、hooks-guide、Agent SDK の subagents、permissions、user-input。MCP の仕様の Sampling、Elicitation、Resources、Overview |

## 検索した語

- runtime enforcement LLM agent tool call interception policy human-in-the-loop oversight arXiv
- human oversight multi-agent LLM system interrupt intervene agents interface co-planning action guards

手掛かりの AgentSpec と Progent に加え、検索で AEGIS（ツールの呼出しの前で保留する仕組み）と Magentic-UI（人が計画と実行に関与する仕組み）を選んだ。AARM（arXiv:2602.09433）も検索に出たが、読んでいない。

## 書いたときの判断

- 公式ドキュメントに直接書かれていない推論は、出典の記録の二つ以上の行から導けるものに限って本文に書いた。例は、Agent の PostToolUse と `agent_id` から親子の木を作る方法である。導けないものは「これから確かめる問い」に移した（チャンネルのサーバーと Web アプリを一つのプロセスで動かすこと、など）。
- `agent_id` がメインのセッションのフックの入力にないことは、フックのドキュメントに書かれていない。メインエージェントの区別には、ドキュメントに書かれた `agent_type` を使った。
- 字数の上限 1.4 万字に収めるため、レビューの各回で周辺の文を削った。最後の字数は 13,983 字である。

## レビュー

各回の指摘と対応は r{k}-{category}.json と r{k}-actions.json にある。レビューエージェントは、指示書の形にない `note` の項目を足すことがあった。

| 回 | 指摘の件数 | 修正 | 反論（判定） |
|---|---:|---:|---|
| 1 | 60 | 59 | 1（認める） |
| 2 | 58 | 55 | 3（全て認める） |
| 3 | 24 | 24 | 0 |
| 4 | 27 | 27 | 0 |

反論は全て Ⅲ-4-イ（結論を早めに示す）への指摘で、各節の終わりの「まとめると」の段落が対象だった。この位置は surveyor.md の「ドキュメントの形」が決めている。4回目でも $E_4$ が残ったので、27 件を直してメインエージェントに渡す。
