# 記録とサーバープッシュの設計（フェーズ 4）

## 範囲

このファイルは、フェーズ 4 で管理システムの記録 $\Sigma$ に加える変更と、その記録を画面に送信するサーバープッシュを規定する。対象は、次の四つである。

- society/store.py の、変える表と追加する表
- 遷移の記録 $\eta$ を、全ての遷移で 1 か所から記載する方法
- 書き込みの回数 $\nu$
- GET /api/events のサーバープッシュ（Server-Sent Events、以下 SSE）と、/api/state に追加する項目

モジュールの構成は、[design.md](design.md) にある。式と記号は、[state-machine.md](state-machine.md) と、WAISO-Auth の gui-usability.md による。ツールの動作について確認していない主張には、文の後に「（仮説）」を付ける。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [design.md](design.md) | モジュールの構成 |
| [state-machine.md](state-machine.md) | 状態、遷移の記録 $\eta$、変える表と追加する表 |
| [gui-usability.md](../waiso-auth/formalization/gui-usability.md) | サーバープッシュの手順と、表示の遅延時間の最大値 |
| [design-gui.md](design-gui.md) | 画面の側の受信 |
| [design-operations.md](design-operations.md) | `many` を使用する 3 個の操作の関数 |
| [design-trial.md](design-trial.md) | trial_tasks の列 target の値 |
| [guard.md](guard.md) | 形 B の、上の帯に表示する起動の回数 |

## 記録の表

### 変える表

| 表 | 変更 |
|---|---|
| agents | state の値に「停止」を追加する。列は変えない |
| messages | act の値に ask と stop を、state の値に「取下げ」を追加する。列は変えない |
| reviews | エージェントの停止でも、レビューの state が「取下げ」に移る。列は変えない |
| jobs、rebuttals | state の値に cancelled を追加する。列は変えない |

### 追加する表

store.py の `SCHEMA` に、次の 5 個の表を追加する。タスクの計画を記録する 4 個の表は、フェーズ 3 の waiso_for_management が作成する。

| 表 | 列 |
|---|---|
| transitions | id INTEGER PRIMARY KEY、session TEXT、at REAL、machine TEXT、object_id TEXT、from_state TEXT、to_state TEXT、event TEXT、actor TEXT |
| context_versions | id INTEGER PRIMARY KEY、context_id INTEGER、version INTEGER、points TEXT、files TEXT、instruction TEXT、author TEXT、reverts INTEGER、created REAL |
| trials | id INTEGER PRIMARY KEY、session TEXT、gui_version INTEGER、started REAL、ended REAL、sus REAL、tlx REAL、sa REAL、pass INTEGER、worse TEXT |
| trial_tasks | id INTEGER PRIMARY KEY、trial INTEGER、task INTEGER、target TEXT、t_start REAL、t_end REAL、success INTEGER、errors INTEGER |
| timings | id INTEGER PRIMARY KEY、trial INTEGER、row TEXT、seconds REAL、at REAL |

$\eta$ の 7 個の値 $(t, \mathrm{obj}, \mathit{id}, \mathrm{from}, \mathrm{to}, e, \mathrm{actor})$ は、列 at、machine、object_id、from_state、to_state、event、actor に追加する。from と to は SQL の予約語と重なるので、列の名前を from_state と to_state にした。trial_tasks の列 target は、WAISO-Auth の決定 73 で、state-machine.md の表に追加した。列 target は、次の 2 個の値を JSON で有する。

- 課題の終わりの条件に使用する対象の ID
- 課題を開始したときの、その対象の値

値の詳細は、[design-trial.md](design-trial.md)「課題の対象と、終わりの条件」にある。`JSON_COLUMNS` に worse と target を追加する。

`connect` は、版の行を有しないコンテクストに、今の内容の版 $v_0$ を追加する。この処理で、フェーズ 4 の前に作成したコンテクストも、版の列 $V(c)$ を有する。

## 遷移の記録を記載する 1 か所

$\mathcal{H}$ への記録は、SQLite のトリガーで記載する。追跡する列の集合は、次の $\mathcal{K}$ である。

| 表 | 列 | obj |
|---|---|---|
| agents | state | agent |
| messages | state | msg |
| tasks | state | task |
| reviews | state | review |
| jobs | state | job |
| rebuttals | state | rebut |
| contexts | status | ctx |

`SCHEMA` は、$\mathcal{K}$ の要素ごとに 2 個のトリガーを、表 `TRACKED` から作成する。

```math
\mathrm{INSERT}(r) \implies \eta = \bigl(t,\ \mathrm{obj},\ \mathit{id}(r),\ \bot,\ r.\mathit{col},\ e,\ \mathrm{actor}\bigr), \qquad
\mathrm{UPDATE}(r, r') \land r.\mathit{col} \ne r'.\mathit{col} \implies \eta = \bigl(t,\ \mathrm{obj},\ \mathit{id}(r),\ r.\mathit{col},\ r'.\mathit{col},\ e,\ \mathrm{actor}\bigr)
```

context_versions の INSERT のトリガーは、$\mathrm{version} = n \ge 1$ の行で、$\eta = (t, \text{ctx}, c, \text{版}\ n-1, \text{版}\ n, e, \mathrm{actor})$ を記載する。トリガーは、store.py の関数を通らない SQL（例えば、hooks.py の `end_notified` の UPDATE）でも動く。そのため、$\Sigma$ のどの書き込みで状態が変わっても、次の式が成り立つ。

```math
\delta(s, e) = s' \implies \mathcal{H}' = \mathcal{H} \cup \{\eta\}
```

$e$ と $\mathrm{actor}$ は、遷移を起こした呼出しで決定される。`connect` は、SQLite の関数 `cause_event()` と `cause_actor()` を `create_function` で登録する。2 個の関数は、スレッドごとの値を返す。トリガーは、書き込みを実行したスレッドで、この関数を呼ぶ（仮説）。`cause(e, actor)` は、この値を設定する Python のコンテクストマネージャー（with 文で使用するオブジェクト）である。設定する箇所は、次の 3 個である。

| 箇所 | $e$ | $\mathrm{actor}$ |
|---|---|---|
| `hooks.handle` | フックのイベントの名前とツールの名前（例：PostToolUse:Agent） | `tools.name_of` が返す名前 |
| `tools.call` | ツールの名前 | `tools.name_of` が返す名前 |
| `server.Handler.do_POST` | API のパス（例：POST /api/agent/{id}/stop） | h |

ほかのスレッドの書き込みでは、$e$ は system、$\mathrm{actor}$ は「管理システム」である。

今のコードは、次の 3 個の状態の値も使用する。WAISO-Auth の決定 73 で、この 3 個を state-machine.md の状態の表に追加した。トリガーは、この値もほかの値と同じに記録する。状態機械のビューは、この値を、定義した状態として描く（design-gui.md「状態機械のビュー」）。

| 表 | 値 | 使用する関数 |
|---|---|---|
| messages | 改訂済み | `censor.open_message`（revises のとき） |
| reviews | 強いルール | `censor.open_review`（最初の回の、強いルールの検査の間） |
| contexts | rejected | `compose.create`（長さが $L_{\max}$ を超えたとき） |

## 書き込みの回数 ν

`run`、`script`、`many` は、commit の後に、ロックの中で次の三つを行う。

1. $\nu \leftarrow \nu + 1$
2. 最後の書き込みの時刻 $w \leftarrow$ `time.time()`
3. `threading.Condition` の `notify_all`

`many` は、文の列を 1 回の commit で実行する新しい関数である。[design-operations.md](design-operations.md) の 3 個の操作の関数は、1 回の操作で行う全ての書き込みを、1 回の `many` の呼出しにまとめる。

`writes()` は $(\nu, w)$ を返す。`wait_write(after, timeout)` は、$\nu > \mathit{after}$ になるか、timeout 秒が過ぎるまで待ち、$\nu$ を返す。$\nu$ はメモリーの値である。管理システムは、起動するたびに、$\nu$ の計数を 0 から再開する。そのため、`state()` は、起動の回を表す値 boot を返す。boot は、events の表で最後に追加した `server_start` の行の ID である。

## サーバープッシュ

### GET /api/events の手順

`server.Handler.get` は、GET /api/events で `push.stream(self, state)` を呼ぶ。`stream` は、gui-usability.md「サーバープッシュの手順」を次の順に行う。

1. 状態の行、ヘッダー（`Content-Type: text/event-stream; charset=utf-8`、`Cache-Control: no-cache`）、空行を記載する。Content-Length は記載しない。
2. `retry: 1000` を記載する。
3. $(\nu_s, w) \leftarrow$ `store.writes()` とし、`frame(ν_s, state())` を記載する。
4. `store.wait_write(ν_s, 15)` で待つ。$\nu$ が増えていなければ、コメントの行 `: ping` を記載する。増えていれば、$t_c = 0.1$ 秒待つ。次に、$\nu_s$ を新しい値にして、`frame(ν_s, state())` を記載する。
5. 書き込みで例外 `OSError` が発生したら、接続が切れたので終了する。

`frame(write_count, state)` は、`id: {write_count}`、`event: state`、`data: {state の JSON}` の 3 行と空行を、UTF-8 のバイト列にする。`http.server` の既定の版は HTTP/1.0 である。HTTP/1.0 の応答の本体は、接続を閉じるまで続く。`EventSource` は、この応答を受信できる（仮説）。`ThreadingHTTPServer` のスレッドは daemon なので、接続が残っていても、管理システムは終われる（仮説）。

再接続のとき、ブラウザーは `Last-Event-ID` を送信する。`stream` は、この値を使用せずに、手順 3 で今の状態を送信する。状態は全体の JSON なので、間の変化を再送信する必要がない。

### state() に追加する項目

| 項目 | 値 |
|---|---|
| write_count、written_at | `store.writes()` の $\nu$ と $w$ |
| boot | 最後の `server_start` の events の ID |
| server_starts | events の `server_start` の数。上の帯に表示する（guard.md「形 B」） |
| launches | `agent_id IS NULL` の起動の行 |
| rebuttals | セッションの全ての反論 |
| context_versions | 版の番号と、作成した者と、reverts。内容は GET /api/context/{id}/versions で参照する |
| transition_counts | `history.counts(session)` の値。$(x, s, s')$ ごとの記録の数 $N_x(s \to s')$。$x$ は状態機械、$s$ は遷移の前の状態、$s'$ は遷移の後の状態である |
| trial | 開いている試験の ID と、開いている課題。なければ null |

今の `state()` の censor_jobs は、レビューの job も含む。そのため、今の `state()` は、state-machine.md の「censor_jobs にレビューの job を含める」を、変更しなくても満たす。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-29 | 最初の版。design.md から、記録とサーバープッシュの 4 個の節を移した |
| 2026-11-29 | WAISO-Auth の決定 73 に従い、列 target と 3 個の状態の値を、state-machine.md に追加した値として記載した |
