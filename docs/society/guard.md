# エージェントソサエティーのアクセス制御と、ツールの呼出しを拒否する条件の定式化

## 範囲

このドキュメントは、エージェントのツールの呼出しを拒否する二つの条件を式で規定する。

- 停止したエージェントが呼ぶツールの拒否：管理 GUI（Graphical User Interface）でエージェントの停止（WAISO-Auth の決定 61）を受けたエージェントが、Edit、Write、Bash などのツールを呼ぶ経路を断つ
- 人間だけが実行できる操作のアクセス制御（認可）：人間だけが実行できる操作を、エージェントが Bash などから管理 GUI の API（Application Programming Interface）で呼ぶ経路を断つ

結論は、次のとおりである。

- 形 A（PreToolUse によるツールの呼出しの拒否）と形 B（API の認可）の両方が必要である。
- 両方を追加した後に拒否できない呼出しは、形 A が見逃す呼出しのうち、/hook か /mcp を呼ぶか、$\Sigma$ のファイルに記載する呼出しである。

状態と記録の記号は、[formalization.md](formalization.md) と [state-machine.md](state-machine.md) による。変えるコードは、society/ の関数の名前と、追加する判定の式で記載する。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [formalization.md](formalization.md) | 「フックと強制」の表、Stop の条件 |
| [state-machine.md](state-machine.md) | 状態、$E_h$、API のエンドポイントと「人間」の列 |
| [gui-operations.md](../waiso-auth/formalization/gui-operations.md) | エージェントの停止の対象 $B$、停止の通知 $n_b$、$\Omega_w$ |
| [gui-usability.md](../waiso-auth/formalization/gui-usability.md) | 管理 GUI の試験の「測定の手順」 |
| [survey/claude-code.md](survey/claude-code.md) | 「通信と設定の保護」。deny のルールは、Bash から動くスクリプトに効かない |
| [guard-exempt.md](guard-exempt.md) | 形 A で拒否しない呼出しの集合 $\Xi$ の式と、$\Xi$ の呼出しが $E_h$ を起こさない理由 |
| [design.md](design.md)、[design-guard.md](design-guard.md) | フェーズ 4 の設計。関数を置くモジュール |

## 記号

| 記号 | 意味 |
|---|---|
| $u$ | ツールの呼出し 1 件。$u = (\mathrm{ag}(u),\ \mathrm{tool}(u),\ \mathrm{in}(u))$ で、呼んだエージェント、ツールの名前（`mcp__` を先頭に有する名前は全体）、入力である |
| $\Omega_r$ | 停止したエージェントが呼べるツールの集合 |
| $\mathcal{A}_h$ | 人間だけが実行できる操作の API の集合。state-machine.md「管理システムの API」の「人間」の列が「はい」の行である |
| $\Lambda$ | 管理システムに達する経路を表す文字列の集合 |
| $\mathcal{T}_{\mathrm{ui}}$ | 人間の Chrome のブラウザーと、人間のデスクトップのアプリケーションを操作するツールの集合。Claude in Chrome と computer use のツールである |
| $\mathrm{str}(u)$ | 判定に参照する $\mathrm{in}(u)$ の文字列の値を連結した文字列 |
| $\mathrm{norm}(s)$ | $s$ を小文字にし、\ を / に替えた文字列 |
| $\sqsubseteq$ | 部分文字列の関係 |
| $\kappa_h$、$\tau$ | 人間のセッショントークンと、それを受け取るためのワンタイムトークン |
| $P$ | 管理システムのポート番号。society/instance.py の `port` が、呼ぶたびに次の順で参照する（[instance.md](instance.md)）。<br>1. 環境変数 `WASO_PORT`<br>2. 状態のディレクトリーのファイル port<br>3. 既定の値 8765<br>サーバーがポートを選択する式は、instance.md にある |
| MCP | Model Context Protocol。エージェントが管理システムのツールを呼ぶプロトコル |
| API | Application Programming Interface。ここでは、管理システムが HTTP（Hypertext Transfer Protocol）で受け付ける要求の口である |
| GUI | Graphical User Interface |

## 前提

PreToolUse のフックは、matcher が「*」で、全てのツールの前に hooks/hook.py を呼ぶ（.claude/settings.json）。hook.py は、イベントを POST /hook で管理システムに送信する。`society.hooks.handle` は、そのイベントへの判定を返す。そのため、フックの登録と hook.py を変えずに、society の関数だけでツールの呼出しを拒否できる。

エージェントのツールは、人間と同じ OS（オペレーティングシステム）のユーザーで動く。管理システムが参照できるファイルは、エージェントの Bash から動くスクリプトも参照できる。そのため、ファイルに置いた秘密の値は、エージェントと人間を識別する根拠にならない。

## 停止したエージェントのツールの呼出しの拒否

### 判定

停止したエージェントが呼ぶツールは、参照するだけのツールと、cancelled の対象への結果の提出を除いて、全て拒否する。

```math
\Omega_r = \{\texttt{waso\_inbox},\ \texttt{waso\_status},\ \texttt{waso\_state},\ \texttt{waso\_verdict},\ \texttt{waso\_judgment}\}
```

```math
\mathrm{deny}_{\mathrm{stop}}(u) \iff \mathrm{state}(\mathrm{ag}(u)) = \text{停止} \ \land\ \mathrm{tool}(u) \notin \Omega_r
```

拒否の理由の文には、停止の通知 $n_b$ の本文を追加する。エージェントは、次のどちらかで停止を知る。

- 停止した時点で動いていたツールの呼出しに対する PostToolUse
- 次に拒否されたツールの呼出しに対する、拒否の理由の文


$\Omega_r$ に `waso_verdict` と `waso_judgment` を追加する理由は、停止したエディターとジャッジを終了させるためである。エージェントの停止は、エディターとジャッジの job と反論を cancelled にする。cancelled の対象への提出は、呼んだエージェントの ID を記録し、指摘と判定を捨てる（gui-operations.md「停止の後の動作」）。SubagentStop の今の処理は、この ID の記録があれば、エディターとジャッジを終了させる。

### 二つの判定の関係

| 判定 | 置く関数 | 参照する値 | 拒否の対象 |
|---|---|---|---|
| $\mathrm{deny}_{\mathrm{stop}}$ | `society.guard.guard_pre`（PreToolUse） | フックの入力の `agent_id` と `tool_name` | 全てのツール。Edit、Write、Bash、Agent を含む |
| $\Omega_w$ の拒否 | `society.tools.call`（MCP） | ツールの引数の `_agent` | 管理システムの書き込みのツール |

$\Omega_w \cap \Omega_r = \emptyset$ なので、二つの判定は矛盾しない。PreToolUse の判定は、停止したエージェントが Claude Code から呼ぶツールのうち、$\Omega_r$ に入らないツールを全て拒否する。`tools.call` の判定は、PreToolUse を通らない POST /mcp の呼出しを拒否する。エージェントの停止の対象は $A_{\mathrm{sub}} = A \setminus \{o\}$ である。そのため、停止の状態に入るのはサブエージェントだけである。

## 人間だけが実行できる操作のアクセス制御

### 認可の式

state-machine.md の $E_h$ のイベントを起こすのは $h$ である。エージェントのツールの呼出し $u$ について、次の式を成り立たせる。

```math
\forall u :\ \mathrm{ag}(u) \in A \implies \neg\,\mathrm{causes}(u,\ E_h)
```

$\mathrm{causes}(u, E_h)$ は、$u$ を実行した結果、$E_h$ のイベントが $\Sigma$ に記録されることである。$A$ は $o$ を含む。例えば、$o$ が Bash から POST /api/grant を呼ぶと、$o$ は人間の許可なしに終われる。$o$ が POST /api/decide を呼ぶと、$o$ の確認待ちの報告を $o$ が承認できる。

$E_h$ が $\Sigma$ に入る経路は、次の三つである。

1. $\mathcal{A}_h$ の API への要求
2. POST /hook と POST /mcp への、フックと MCP の中継を通らない要求。例えば、偽の UserPromptSubmit は、人間の指示として記録される
3. $\Sigma$ のデータベースのファイルへの直接の書き込み

### 形 A：PreToolUse によるツールの呼出しの拒否

`society.guard.guard_pre` は、ツールの呼出しの入力に、管理システムに達する経路の文字列があれば拒否する。

```math
\Lambda = \Lambda_{\mathrm{addr}} \cup \Lambda_{\mathrm{state}} \cup \Lambda_{\mathrm{run}}
```

| 集合 | 要素 | 経路 |
|---|---|---|
| $\Lambda_{\mathrm{addr}}$ | `127.0.0.1:`$P$、`localhost:`$P$、`[::1]:`$P$、`0.0.0.0:`$P$ | 1 と 2 |
| $\Lambda_{\mathrm{state}}$ | `.work/society`、`.work/ports`、$\mathrm{norm}(\mathrm{real}(d_\Sigma))$、$\mathrm{norm}(d_\Sigma)$ | 3 |
| $\Lambda_{\mathrm{run}}$ | `hooks/hook.py`、`-m society`、`import society`、`from society` | 2 と 3 |

$d_\Sigma = \mathrm{state\_dir}(e)$ である（[instance.md](instance.md)）。後の 2 個は、`WASO_STATE_DIR` が .work/ の外を指すときの経路である（`society.guard.state_routes`）。

$\mathrm{str}(u)$ に追加する値は、ツールで決定する。

| ツール | $\mathrm{str}(u)$ |
|---|---|
| Read、Grep、Glob、Agent、`mcp__waso__` のツール | 空。入力を実行しないからである |
| Edit、Write、NotebookEdit、MultiEdit | 記載するファイルのパス。拡張子が $X_{\mathrm{run}}$ に入るファイルでは、記載する内容も追加する（design-guard.md「関数」） |
| ほかの全てのツール | 入力の全ての文字列の値 |

$X_{\mathrm{run}}$ は、実行できるファイルの拡張子の集合 {.py、.ps1、.psm1、.bat、.cmd、.sh、.js、.mjs、.cjs、.ts、.html} である。記載する内容を追加する理由は、スクリプトを記載してから Bash で実行する経路を断つためである。「ほかの全てのツール」には、次のツールが入る。

- Bash、PowerShell
- WebFetch
- 端末でコマンドを実行するツール
- ブラウザーのペインのツール
- ほかの MCP サーバーの、コードを実行するツール

$\mathcal{T}_{\mathrm{ui}}$ は、名前が `mcp__claude-in-chrome__` か `mcp__computer-use__` を先頭に有するツールの集合である。この二つは、人間の Chrome のブラウザーと、人間のデスクトップのアプリケーションを操作する。人間のブラウザーには、管理 GUI のタブと、セッショントークン $\kappa_h$ のクッキーがある。フックの入力は、操作するタブや窓の origin を含まないので、フックは管理 GUI のタブへの操作を見分けられない。そのため、ソサエティーのセッションでは、この二つの全てのツールを拒否する。

```math
\mathrm{deny}_{h}^{\mathrm{A}}(u) \iff \mathrm{tool}(u) \in \mathcal{T}_{\mathrm{ui}} \ \lor\ \exists \lambda \in \Lambda :\ \lambda \sqsubseteq \mathrm{norm}(\mathrm{str}(u))
```

この判定は、$o$ にも、サブエージェントにも適用する。今の `on_pre` の Bash の判定は、サブエージェントだけに適用し、書き込みの語があるときだけ拒否する。$\mathrm{deny}_{h}^{\mathrm{A}}$ は、参照するだけのコマンドも拒否する。

### 形 B：API の認可

管理システムは、起動のときに $\kappa_h$ と $\tau$ を作成し、メモリーにだけ置く。どちらも 256 ビットの乱数である。

```math
\kappa_h, \tau \leftarrow \{0, 1\}^{256}, \qquad \mathrm{used}(\tau) = \text{偽}
```

1. `society.server.serve` は、人間の既定のブラウザーで `http://127.0.0.1:`$P$`/#pair=`$\tau$ を開く（Python の `webbrowser.open`）。
2. 管理 GUI のページは、URL のフラグメントから $\tau$ を参照し、POST /api/pair で送信する。フラグメントは URL から削除する。
3. 管理システムは、この手順の後に示す式 $\mathrm{pair}(\tau')$ が真のとき、$\kappa_h$ をクッキーで返す。クッキーの属性は `HttpOnly`、`SameSite=Strict`、`Path=/` である。
4. その後の要求には、ブラウザーがクッキーで $\kappa_h$ を付ける。

```math
\mathrm{pair}(\tau') \iff \tau' = \tau \ \land\ \neg\,\mathrm{used}(\tau), \qquad \mathrm{pair}(\tau') \implies \mathrm{used}'(\tau) = \text{真}
```

管理システムは、$\mathcal{A}_h$ への要求を、次の式が真のときだけ受け付ける。$O$ は管理 GUI の origin `http://127.0.0.1:`$P$ である。

```math
\mathrm{accept}(r) \iff \mathrm{route}(r) \notin \mathcal{A}_h \ \lor\ \bigl(\mathrm{cookie}(r) = \kappa_h \ \land\ \mathrm{Origin}(r) = O\bigr)
```

偽のときは 403 を返し、events に `human_api_refused` を追加する。値は、パスと、偽になった項である。$\tau$ が既に使用されていたときも 403 を返し、events に `pair_refused` を追加する。管理 GUI は、このとき「ほかのクライアントが、先にセッショントークンを受け取った」と表示する。$h$ がこの表示を確認したら、管理システムを再起動する。再起動で、$\kappa_h$ と $\tau$ は新しい値になる。管理システムの起動ごとに、events に `server_start` を追加する。管理 GUI は、ページの最上部の帯に、管理システムの起動の回数を表示する。この帯は、セッションと管理システムの情報を表示する行である。

### 形 A で拒否しないツールの呼出し

上の $\mathrm{deny}_{h}^{\mathrm{A}}$ は、$o$ の次の 3 種類の呼出しも拒否する。

- （a）ライターの停止中に、管理システムのサーバーを再起動する呼出し
- （b）組み込みのブラウザーで、管理 GUI の動作を検証する呼出し
- （c）src/WASo-JP-harness/ の下の society のモジュールと試験の .py のファイルを、Edit か Write で記載する呼出し

そこで、拒否しない呼出しの集合 $\Xi = \Xi_{\mathrm{ens}} \cup \Xi_{\mathrm{pane}} \cup \Xi_{\mathrm{src}}$ を規定する。3 個の集合は、順に（a）、（b）、（c）の呼出しである。3 個の集合の式と、$\Xi$ の呼出しが $E_h$ を起こさない理由は、[guard-exempt.md](guard-exempt.md) にある。$\Xi$ を追加した後の判定 $\mathrm{deny}_{h}^{\mathrm{A}}$ の式も、guard-exempt.md にある。その式で、組み込みのブラウザーのページで JavaScript を実行するツール `mcp__Claude_Browser__javascript_tool`（$j_{\mathrm{pane}}$）の呼出しは、呼んだエージェントによらず拒否する。

### 二つの形の比較

| | 形 A（ツールの呼出しの拒否） | 形 B（API の認可） |
|---|---|---|
| 参照するもの | ツールの呼出しの入力の文字列 | 管理システムへの全ての HTTP の要求 |
| 拒否できない呼出し $\mathrm{Miss}$ | 経路の文字列を実行のときに構築するスクリプト。符号化した文字列。既にあるスクリプトを、名前を変えて実行するコマンド。$o$ が $\Xi_{\mathrm{src}}$ で記載したスクリプトを、$\Lambda$ の文字列を含まないコマンドで実行する呼出し | 人間のブラウザーを操作して送る要求。クッキーが付くからである。POST /hook と POST /mcp への偽の要求。$\Sigma$ のファイルへの直接の書き込み |
| 根拠 | deny のルールと同じく、Bash から動くスクリプトの内容は読めない（survey/claude-code.md） | フックと MCP の中継は、エージェントと同じ OS（オペレーティングシステム）のユーザーで動く。中継だけが参照できる秘密の値を置く場所がない |

形 A の $\mathrm{Miss}$ のうち、$\mathcal{A}_h$ への要求は、$\kappa_h$ を有しないので、形 B が拒否する。形 B の $\mathrm{Miss}$ は、形 A が次のように拒否する。

- 人間のブラウザーの操作：$\mathcal{T}_{\mathrm{ui}}$ で拒否する。
- /hook、/mcp、$\Sigma$ のファイルへの経路：$\Lambda$ で拒否する。

そのため、両方の形が必要である。両方を追加した後に拒否できない呼出しは、二つの $\mathrm{Miss}$ の共通部分である。

```math
\mathrm{Miss}_{\mathrm{A}} \cap \mathrm{Miss}_{\mathrm{B}} = \{\, u \in \mathrm{Miss}_{\mathrm{A}} :\ u \text{ が /hook か /mcp を呼ぶか、} \Sigma \text{ のファイルに書く} \,\}
```

$\mathrm{Miss}_{\mathrm{A}}$ は、上の表の形 A の列の 4 種類の呼出しである。$\mathcal{A}_h$ の API への経路は、この共通部分に入らない。

## 変える関数

関数を置くモジュールは、フェーズ 4 の設計（[design.md](design.md)「guard.md との違い」）による。形 A の関数は新しいモジュール society/guard.py に、形 B の関数は新しいモジュール society/human_api.py に置く。cancelled の対象への提出の扱いは、job と反論の状態を確認する society/censor.py に置く。入出力と呼び出す順序は、[design-guard.md](design-guard.md) にある。

| 関数 | 変更 |
|---|---|
| `society.hooks.handle` | ソサエティーに登録したセッションの PreToolUse では、`pre_waso` と `on_pre` に分割する前に `society.guard.guard_pre` を呼ぶ。`guard_pre` が理由の文を返したら、`hooks.pre("deny", 理由)` を返す |
| `society.guard.guard_pre`（新しい関数） | $\mathrm{deny}_{\mathrm{stop}}(u) \lor \mathrm{deny}_{h}^{\mathrm{A}}(u)$ のとき、拒否の理由の文を返す。偽のときは None を返す。拒否したら、events に `guard_deny` を追加する。値は、ツール、`route_hit` の値か stopped、エージェントである |
| `society.guard.input_text`（新しい関数） | $\mathrm{norm}(\mathrm{str}(u))$ を作成する |
| `society.guard.route_hit`（新しい関数） | `input_text` の値から、該当した $\lambda$ を返す。$\mathrm{tool}(u) \in \mathcal{T}_{\mathrm{ui}} \cup \{j_{\mathrm{pane}}\}$ のときは、そのことを返す |
| `society.guard.exempt`（新しい関数） | $u \in \Xi$ を計算する |
| `society.guard.stopped_reason`（新しい関数） | 停止したエージェント宛ての $n_b$ の本文から、拒否の理由の文を作成する |
| `society.tools.call` | 停止の状態のエージェントからの $\Omega_w$ の呼出しを拒否する（gui-operations.md） |
| `society.censor.submit_verdict`、`submit_judgment` | cancelled の対象には、エージェントの ID だけを記録し、結果を捨てる（gui-operations.md）。`society.tools.t_verdict` と `t_judgment` は、今のままこの 2 個を呼ぶ |
| `society.tools.deliver` | 行為の種類 stop と ask のメッセージも配達する（gui-operations.md） |
| `society.server.serve` | `society.human_api.start` で $\kappa_h$ と $\tau$ を作成し、ブラウザーで管理 GUI を開く。events に `server_start` を追加する |
| `society.server.Handler.post` | `needs_human` が真の要求では、`Handler.human_post`（`plugins.api_post` と `routes.post_route` を呼ぶ）の前に `human_ok` を呼ぶ。偽なら 403 を返す |
| `society.human_api.start`（新しい関数） | $\kappa_h$ と $\tau$ を作成し、$\mathrm{used}(\tau)$ を偽にする |
| `society.human_api.needs_human`（新しい関数） | $\mathrm{route}(r) \in \mathcal{A}_h$ を計算する |
| `society.human_api.human_ok`（新しい関数） | $\mathrm{accept}(r)$ の第 2 項を計算する |
| `society.human_api.pair`（新しい関数） | POST /api/pair で $\mathrm{pair}(\tau')$ を計算し、真ならクッキーを返す |

$c_{\mathrm{ens}}$ は、ライターの停止中に、$o$ が hooks/ensure.py で管理システムのサーバーを起動するコマンドである（guard-exempt.md「Ξ_ens と Ξ_pane」）。

管理 GUI では、gui/app.js が、読み込みのときにフラグメントの $\tau$ を POST /api/pair で送信する。403 の応答を受けると、app.js は、ページの最上部の帯に拒否の理由を表示する。

## 残る点

- $\mathrm{Miss}_{\mathrm{A}} \cap \mathrm{Miss}_{\mathrm{B}}$ の呼出しは拒否できない。この呼出しで記載された記録は、人間の指示か、エージェントの記録として $\Sigma$ に残る。
- エージェントが管理システムのプロセスを停止すると、hook.py が管理システムを再起動し、新しい $\tau$ でブラウザーを開く。エージェントが、ブラウザーより先に $\tau$ を参照して POST /api/pair を送信すると、$\kappa_h$ を受け取れる。このとき、人間のページは、`pair_refused` の表示を出力する。また、人間のページは、最上部の帯に、1 増えた起動の回数を表示する。$h$ は、この二つの表示で、ほかのクライアントがセッショントークンを受け取ったことを知る。
- 形 A は、参照するだけのコマンドも拒否する。$\Sigma$ を参照するには、`waso_state` と `waso_status` を使用する。
- $\Xi_{\mathrm{src}}$ で記載したスクリプトを、$\Lambda$ の文字列を含まないコマンドで実行する $o$ の呼出しは、$\mathrm{Miss}_{\mathrm{A}}$ に入る。このスクリプトが /hook か /mcp を呼ぶか、$\Sigma$ のファイルに記載すると、形 A と形 B のどちらも拒否できない。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-28 | 最初の版。WAISO-Auth の決定 61 のエージェントの停止と、人間だけが実行できる操作のアクセス制御（認可）を規定した |
| 2026-11-28 | 用語の規則に合わせて、標題、節の名前、語を修正した |
| 2026-11-28 | 「形 A で拒否しないツールの呼出し」の節を追加した。$o$ のサーバーの再起動と、組み込みのブラウザーでの管理 GUI の検証を、集合 $\Xi$ で拒否しない |
| 2026-11-28 | 範囲に結論を記載した。参照の節の名前と、手順 3 の式の指し方を修正した |
| 2026-11-29 | WAISO-Auth の決定 72 に従い、$\Xi$ に $\Xi_{\mathrm{src}}$ を追加した。$\mathrm{Miss}_{\mathrm{A}}$ に、$\Xi_{\mathrm{src}}$ で記載したスクリプトを実行する呼出しを追加し、残る点に記載した。決定 73 に従い、「変える関数」の表を、フェーズ 4 の設計のモジュール（guard.py、human_api.py、censor.py）に合わせた。字数が F-1 の最大値を超えたので、$\Xi$ の式と理由を guard-exempt.md に移した。レビューの指摘に従い、$\mathcal{T}_{\mathrm{ui}}$ の説明、ページの最上部の帯の説明、$c_{\mathrm{ens}}$ の説明を追加した。$\Xi_{\mathrm{src}}$ と $\mathrm{deny}_{h}^{\mathrm{A}}$ の式で改行に化けていた `\not` と `\notin` を修正し、「変える関数」の節の先頭の空の表を除いた |
| 2026-11-29 | 記号 $P$ の読み方を、society/instance.py の `port` に合わせ、参照する順を箇条書にした。レビューの指摘に従い、GUI と API の元の用語を記載した |
| 2026-11-29 | 段階 2 のコード（society/guard.py の `state_routes`）に合わせ、$\Lambda_{\mathrm{state}}$ に状態のディレクトリーの 2 個のパスを追加し、「変える関数」の表の `hooks.handle`、`guard_pre`、`Handler.post` の行と、$\mathrm{str}(u)$ の表の Edit の行を修正した |
| 2026-11-30 | 形 A で拒否しない呼出しの節から、guard-exempt.md と重なる Ξ_src と deny_h^A の式を除き、guard-exempt.md への参照にした。語彙を分野の標準の用語に修正した |
