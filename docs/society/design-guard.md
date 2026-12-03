# アクセス制御の設計（フェーズ 4）

## 範囲

このファイルは、[guard.md](guard.md) の形 A と形 B を実装する関数の、モジュールと入出力と、呼び出す順序を規定する。形 A は、PreToolUse によるツールの呼出しの拒否である。形 B は、人間だけが実行できる操作の API（Application Programming Interface）の認可である。判定の式は guard.md と [guard-exempt.md](guard-exempt.md) にある。関数を置くモジュールは、[design.md](design.md)「guard.md との違い」による。WAISO-Auth の決定 73 で、guard.md「変える関数」の表を、このモジュールに合わせた。ツールの動作について確認していない主張には、文の後に「（仮説）」を付ける。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [guard.md](guard.md) | $\Omega_r$、$\Lambda$、$\mathrm{str}(u)$、$\mathcal{T}_{\mathrm{ui}}$、$\kappa_h$、$\tau$、$\mathrm{accept}(r)$ |
| [guard-exempt.md](guard-exempt.md) | $\Xi$ と、$\Xi_{\mathrm{src}}$ の記号 $\mathcal{T}_{\mathrm{file}}$、$\mathrm{path}$、$\mathrm{real}$、$R_{\mathrm{src}}$、$D_\Sigma$、$\preceq$ |
| [formalization.md](formalization.md) | 「フックと強制」の表の判定の順序 |
| [design.md](design.md)、[design-records.md](design-records.md) | モジュールの構成と、`store.cause` |
| [design-operations.md](design-operations.md) | エージェントの停止と、`tools.call` の $\Omega_w$ の拒否 |
| [design-gui.md](design-gui.md) | 管理 GUI のペアリングと、403 の表示 |

## 呼び出す順序

### フック

`hooks.handle` の最初の処理を、次のように変える。

1. ソサエティーに登録したセッションの PreToolUse なら、`guard.guard_pre(session, agent, tool_name, tool_input)` を呼ぶ。値が None でなければ、`pre("deny", 値)` を返す。
2. 今の処理（`rewrite`、`watch_chat`、`pre_waso`、`HANDLERS`）に進む。

1 の判定は、[formalization.md](formalization.md)「フックと強制」の表のとおり、ほかの行の判定より先に行う。tool_name は、`mcp__` を先頭に有する名前も全体で引数にする。

### HTTP の要求

`server.Handler.do_POST` は、本体を参照し、`Handler.post` を呼ぶ。`Handler.post` と `Handler.human_post` は、要求を次の順に処理する。

1. /mcp と /hook は、今のまま処理する。
2. /api/pair は、`Handler.pair` が `human_api.pair` で処理する。
3. `human_api.needs_human("POST", path)` が真のときは、`human_api.human_ok(self.headers)` を呼ぶ。`human_ok` が偽を返したら、403 を返し、events に `human_api_refused` を追加する。
4. `Handler.human_post` は、`store.cause("POST " + path, "h")` の中で、`plugins.api_post`、`routes.post_route(session, path, body)` の順に呼ぶ。`plugins.api_post` が None を返したときだけ、`routes.post_route` を呼ぶ。
5. 成功したら、`trials.settle(session)` を呼ぶ（[design-trial.md](design-trial.md)）。

3 は、`plugins.api_post` と `routes.post_route` の前にある。そのため、ハーネスの POST /api/{ハーネスの名前}/... も、形 B の対象になる。

## 形 A：guard.py

### 定数と、Λ を作成する関数

| 名前 | 値 |
|---|---|
| `tools.OMEGA_R` | waso_inbox、waso_status、waso_state、waso_verdict、waso_judgment |
| `lambdas()` | $\Lambda_{\mathrm{addr}} \cup \Lambda_{\mathrm{state}} \cup \Lambda_{\mathrm{run}}$。$\Lambda_{\mathrm{addr}}$ は、`instance.port()` の値 $P$ から作成する |
| `STATE_ROUTES`、`state_routes()` | `STATE_ROUTES` は `.work/society` と `.work/ports` である。`state_routes()` は、$\Lambda_{\mathrm{state}}$ を返す |
| `RUN_ROUTES` | $\Lambda_{\mathrm{run}}$ |
| `UI_PREFIXES` | `mcp__claude-in-chrome__`、`mcp__computer-use__` |
| `PANE_PREFIX`、`PANE_JS` | `mcp__Claude_Browser__` と `mcp__Claude_Browser__javascript_tool` |
| `RUNNABLE_EXTENSIONS` | $X_{\mathrm{run}}$ の 11 個の拡張子 |
| `ensure_command()` | $c_{\mathrm{ens}}$。「集合 Ξ」の節にある |

`state_routes()` は、`STATE_ROUTES` に、今の状態のディレクトリー $d_\Sigma$ = `instance.state_dir()` の 2 個のパスを追加する。

```math
\Lambda_{\mathrm{state}} = \{\texttt{.work/society},\ \texttt{.work/ports},\ \mathrm{norm}(\mathrm{real}(d_\Sigma)),\ \mathrm{norm}(d_\Sigma)\}
```

$\mathrm{real}$ は `os.path.realpath` である。`WASO_STATE_DIR` が .work/ の外を指すときも、後の 2 個の要素で $\Sigma$ のファイルへの経路を拒否する。

$\Lambda$ は、`route_hit` を呼ぶたびに作成する。$P$ は、サーバーのプロセスの `instance.port()` の値である（[instance.md](instance.md)）。hooks/hook.py は、.work/ports/{セッション ID} があるセッションでは、そのポートを `WASO_PORT` にしてサーバーを起動する。

### 関数

| 関数 | 入力 | 出力 |
|---|---|---|
| `input_text(tool, tool_input)` | ツールの名前と入力 | $\mathrm{norm}(\mathrm{str}(u))$ |
| `route_hit(tool, tool_input)` | ツールの名前と入力 | 該当した $\lambda$、`T_ui`、`j_pane` のどれか。該当しなければ None |
| `exempt(session, agent, tool, tool_input)` | 呼出し $u$ | $u \in \Xi$ |
| `stopped_reason(session, agent)` | 停止したエージェント | 拒否の理由の文 |
| `guard_pre(session, agent, tool, tool_input)` | 呼出し $u$ | 拒否の理由の文か None。`hooks.handle` が、理由の文を `hooks.pre("deny", 理由)` にして返す |

`input_text` は、guard.md の $\mathrm{str}(u)$ の表を、次のように実装する。

| ツール | 連結する値 |
|---|---|
| Read、Grep、Glob、Agent、`mcp__waso__` を先頭に有するツール | なし（空の文字列） |
| Edit、Write、NotebookEdit、MultiEdit | file_path か notebook_path。拡張子が `RUNNABLE_EXTENSIONS` に入るときは、content、new_string、new_source と、edits の各要素の new_string も連結する |
| ほかの全てのツール | 入力の dict と list を再帰的にたどった、全ての文字列の値 |

値は改行でつなぐ。$\mathrm{norm}$ は、小文字にし、\ を / に替える。

`guard_pre` は、次の式を計算する。$\mathrm{state}(\mathrm{ag}(u))$ は、agents の行の state である。

```math
\mathrm{deny}(u) \iff \underbrace{\mathrm{state}(\mathrm{ag}(u)) = \text{停止} \land \mathrm{base}(\mathrm{tool}(u)) \notin \Omega_r}_{\mathrm{deny}_{\mathrm{stop}}} \ \lor\ \underbrace{u \notin \Xi \land \mathrm{route\_hit}(u) \ne \text{None}}_{\mathrm{deny}_h^{\mathrm{A}}}
```

$\mathrm{base}$ は、今の `hooks.tool_base` である。拒否したら、events に `guard_deny` を追加する。値は、ツール、`route_hit` の値（$\mathrm{deny}_{\mathrm{stop}}$ では stopped）、エージェントである。

### 拒否の理由の文

| 判定 | 理由の文 |
|---|---|
| $\mathrm{deny}_{\mathrm{stop}}$ | `stopped_reason` の文。最後の停止の通知 $n_b$ の本文、呼べるツール $\Omega_r$、「作業を完了する」という手順である |
| $\mathrm{deny}_h^{\mathrm{A}}$ | 該当した $\lambda$ と、「Σ は waso_state と waso_status で読む」という手順である |

$o$ が Bash か PowerShell を呼び、停止したライターがいるときは、$\mathrm{deny}_h^{\mathrm{A}}$ の理由に $c_{\mathrm{ens}}$ を加える。$o$ は、この文で、拒否されないコマンドを知る。

### 集合 Ξ

`exempt` は、[guard-exempt.md](guard-exempt.md) の $\Xi_{\mathrm{ens}}$、$\Xi_{\mathrm{pane}}$、$\Xi_{\mathrm{src}}$ を計算する。$\Xi_{\mathrm{src}}$ は、WAISO-Auth の決定 72 で加えた集合である。

```math
u \in \Xi \iff \mathrm{ag}(u) = o \land \Bigl( \bigl(\mathrm{tool}(u) \in \{\text{Bash}, \text{PowerShell}\} \land \mathrm{in}(u).\mathit{command} = c_{\mathrm{ens}} \land \exists b :\ \mathrm{role}(b) = \text{ライター} \land \mathrm{state}(b) = \text{停止}\bigr) \lor \mathrm{tool}(u) \in \mathcal{T}_{\mathrm{pane}} \setminus \{j_{\mathrm{pane}}\} \lor \mathrm{src}(u) \Bigr)
```

```math
\mathrm{src}(u) \iff \mathrm{tool}(u) \in \mathcal{T}_{\mathrm{file}} \land R_{\mathrm{src}} \preceq q \land \forall d \in D_\Sigma :\ d \not\preceq q, \qquad q = \mathrm{norm}(\mathrm{real}(\mathrm{path}(u)))
```

`exempt` は、$\mathrm{real}$ を `os.path.realpath` で、$R_{\mathrm{src}}$ を定数 `HARNESS` から、$D_\Sigma$ を `instance.state_dir()` とリポジトリーのルートの .work/ports から作成する。$\mathrm{path}(u)$ は、Edit と Write では file_path、NotebookEdit では notebook_path である。

$c_{\mathrm{ens}}$ は、新しいスクリプト hooks/ensure.py を呼ぶコマンドである。

```math
c_{\mathrm{ens}} = \texttt{py -3.12 "}\mathit{HARNESS}\texttt{/hooks/ensure.py" }P\texttt{ "}d_\Sigma\texttt{"}
```

$\mathit{HARNESS}$ と $d_\Sigma$ は、定数 `society.HARNESS` と `instance.state_dir()` の値を、/ で区切ったパスにしたものである。hooks/ensure.py は、引数のポートと状態のディレクトリーを `WASO_PORT` と `WASO_STATE_DIR` に設定した環境の写しで、`launch.ensure_server(env=…)` を呼ぶ。hooks/ensure.py の終了コードは、`ensure_server` が真を返したとき（サーバーが動いていたか、起動したとき）に 0、偽を返したときに 1 である。`ensure_server` は、GET /api/identity で、サーバーが動いているかを確認する。動いていなければ、`ensure_server` は `launch.spawn` でサーバーを起動する（[instance.md](instance.md)「サーバーの起動」）。この 2 個の処理は、$\mathcal{A}_h$、/hook、/mcp に要求を送らないので、guard.md の認可の式を保つ。

先頭の語が `py` で、引数を二重引用符で囲んだコマンドは、Bash と PowerShell の両方で同じ意味になる（仮説）。比べるのは文字列の一致なので、$o$ は $c_{\mathrm{ens}}$ を変えずに実行する。

### 停止したエージェント

$\mathrm{deny}_{\mathrm{stop}}$ は、Claude Code から呼ぶ全てのツールを対象にする。`tools.call` の $\Omega_w$ の拒否は、PreToolUse を通らない POST /mcp の呼出しを対象にする（[design-operations.md](design-operations.md)）。$\Omega_w \cap \Omega_r = \emptyset$ なので、二つの判定は矛盾しない。

### 形 A の結果

形 A は、$o$ にも適用する。そのため、ソサエティーに登録したセッションで、次の呼出しを拒否する。

| 呼出し | 該当する $\lambda$ |
|---|---|
| src/WASo-JP-harness/ の外の .py のファイルに、`from society` か `import society` を含む内容を Edit か Write で記載する呼出し | `from society`、`import society` |
| 管理システムの API を curl などで呼ぶコマンド | `127.0.0.1:`$P$ など |
| state.db を sqlite3 などで参照するコマンド | `.work/society` |

2026-11-28 の society の 16 個のモジュールのうち 14 個は、行頭が `from society` の行を有する。有しないのは、\_\_init\_\_.py と rarity.py である。そのため、$\Xi_{\mathrm{src}}$ がなければ、$o$ は society のモジュールと試験を書けない。WAISO-Auth の決定 72 で、$o$ が src/WASo-JP-harness/ の下のファイルを Edit、Write、NotebookEdit で記載する呼出しは、$\Xi_{\mathrm{src}}$ に入る。そのため、フェーズ 4 の後も、$o$ は、ソサエティーに登録したセッションで society のコードを変えられる。サブエージェントの同じ呼出しは、今までどおり拒否する。試験のコマンド `py -3.12 -m unittest discover tests -v` は、$\Lambda$ の文字列を含まないので、拒否されない。このコマンドで、$o$ が $\Xi_{\mathrm{src}}$ で記載したスクリプトも動く。この呼出しは、guard.md の $\mathrm{Miss}_{\mathrm{A}}$ に入る（guard-exempt.md「書いたスクリプトを実行する呼出し」）。

今の `hooks.on_pre` の Bash の判定（サブエージェントによる、ハーネスのパスへの書き込みの拒否）は、変えずに保持する。この判定は、ハーネスのファイルを守る。形 A は、管理システムへの経路を断つ。二つの判定の目的は違う。

## 形 B：human_api.py

### 状態

human_api.py は、$\kappa_h$、$\tau$、$\mathrm{used}(\tau)$ を、モジュールの変数としてメモリーに保持する。ファイルには記録しない。サーバーのログにも、$\tau$ を記載しない。今の `serve` が記載する URL（Uniform Resource Locator）の行は、フラグメントを含まない形にする。

### 関数

| 関数 | 入力 | 出力 |
|---|---|---|
| `start()` | なし | $\tau$。$\kappa_h, \tau \leftarrow$ `secrets.token_hex(32)`（256 ビット）とし、$\mathrm{used}(\tau) \leftarrow$ 偽にする |
| `needs_human(method, path)` | メソッドとパス | $\mathrm{route}(r) \in \mathcal{A}_h$。method が POST で、path が /api/ で始まり、/api/pair と違うとき真 |
| `human_ok(headers)` | 要求のヘッダー | （真か偽、偽になった項）。項は cookie か origin である |
| `pair(token)` | 要求の本体の token | Set-Cookie の値。$\mathrm{pair}(\tau')$ が偽なら、例外 `PermissionError` を発生させる |

`human_ok` は、guard.md の $\mathrm{accept}(r)$ の第 2 項を計算する。

```math
\mathrm{human\_ok}(r) \iff \mathrm{cookie}(r)[\texttt{waso\_h}] = \kappa_h \ \land\ \mathrm{Origin}(r) = O, \qquad O = \texttt{http://127.0.0.1:}P
```

クッキーの値の比較には、`hmac.compare_digest` を使用する。クッキーは `http.cookies.SimpleCookie` で参照する。

`pair` は、$\tau' = \tau \land \lnot\mathrm{used}(\tau)$ のとき、$\mathrm{used}(\tau) \leftarrow$ 真にして、次の値を返す。2 個の処理は、モジュールのロックの中で行う。

```
waso_h_P=κ_h; HttpOnly; SameSite=Strict; Path=/
```

サーバーは、起動のときに、ペアリングの URL（$\tau$ を含む）を既定のブラウザーで開き、同じ URL を $\Sigma$ のディレクトリーのファイル pair.txt に書く。既定のブラウザーが人間の使うブラウザーと違うとき、人間はこの URL を自分のブラウザーに貼り付ける。$\Sigma$ のディレクトリーは、フックがエージェントの読み取りを拒否する。`pair` は、成功したときに pair.txt を削除する。2026-12-02 に、既定のブラウザーにタブが開かず、人間がペアリングできなかったので追加した。

P は、サーバーが待ち受けるポートである。ブラウザーは、クッキーをホストで区別し、ポートでは区別しない（RFC 6265 の 8.5）。名前にポートを含めないと、同じ端末で 2 個のサーバーを起動したとき、後でペアリングしたサーバーの鍵が前の鍵を上書きする。2026-12-02 に、ポート 8765 と 8969 のサーバーで、この上書きが起きた。

`Handler.send` に、ヘッダーを追加する引数 headers を加える。/api/pair の応答は、この引数で Set-Cookie を送信する。`PermissionError` のときは、403 を返し、events に `pair_refused` を追加する。値は、偽になった項（使用済みか、値の不一致）である。

### 起動

`server.serve(state_path)` は、次の順に処理する。state_path は、コマンドの引数 --state の値である（[design-trial.md](design-trial.md)）。引数がなければ None である。

1. state_path が None で、`launch.alive()` が真なら、起動せずに終了する（[instance.md](instance.md)「サーバーの起動」）。
2. `store.connect(state_path)`、`plugins.init(store)` を呼ぶ。state_path が None なら、`store.connect` は既定のパスを使用する。
3. $\tau \leftarrow$ `human_api.start()` とする。
4. $P \leftarrow$ `instance.choose_port()` とし、`Server((HOST, P), Handler)` でソケットを開く。
5. events に `server_start` を追加する。値は $P$ である。
6. `webbrowser.open("http://127.0.0.1:" + P + "/#pair=" + τ)` を呼ぶ。ソケットを開いた後に呼ぶので、ブラウザーの要求は受け付けられる。
7. `serve_forever` を呼ぶ。

手順 1 の前に、`launch.without_console()` が真で、state_path が None なら、`serve` は `launch.spawn()` で新しいサーバーのプロセスを起動して完了する。`launch.spawn` は、表示しないコンソールを有するプロセスを起動する。このプロセスで呼んでも、`webbrowser.open` は既定のブラウザーを開く（仮説）。

### 残る点

guard.md「残る点」のとおり、$\mathrm{Miss}_{\mathrm{A}} \cap \mathrm{Miss}_{\mathrm{B}}$ の呼出しは拒否できない。この設計に固有の経路として、ブラウザーのプロセスのコマンドラインがある。`webbrowser.open` で開いた URL は、ブラウザーのプロセスの引数に残る（仮説）。エージェントは、この引数から $\tau$ を参照できる。次に、POST /api/pair の要求を送信するスクリプトを実行すると、エージェントは $\kappa_h$ を受け取れる。スクリプトは、宛先の文字列を、スクリプトの実行中に構築できる。その場合、ツールの呼出しの入力に $\lambda$ が出ないので、形 A はこの呼出しを拒否できない。このとき、人間のページは `pair_refused` を表示し、上の帯の起動の回数は増えない。そのため、$h$ は、ペアリングの失敗の表示で、この経路を知る。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-28 | 最初の版 |
| 2026-11-29 | WAISO-Auth の決定 72 に従い、`exempt` に $\Xi_{\mathrm{src}}$ を追加し、「形 A の結果」を改訂した。決定 73 に合わせて、範囲の節の guard.md との関係の文を修正した。参照するドキュメントの表に guard-exempt.md を追加した |
| 2026-11-29 | 段階 2 のコードに合わせ、POST の処理の順序を `Handler.post`、`Handler.human_post`、`routes.post_route` にした。定数の表を、guard.py の `lambdas`、`state_routes`、`ensure_command` と tools.py の `OMEGA_R` に合わせ、$\Lambda_{\mathrm{state}}$ に状態のディレクトリーの 2 個のパスを追加した。`guard_pre` の値を、拒否の理由の文か None にした。$c_{\mathrm{ens}}$ と $D_\Sigma$ を `instance.state_dir()` で記載し、`ensure_server` の確認を GET /api/identity にした。「起動」の節に、`serve` が同じ $\Sigma$ のサーバーが動いていれば起動しないことと、`instance.choose_port` を記載し、ソケットを開く手順と `server_start` の順を修正した |
