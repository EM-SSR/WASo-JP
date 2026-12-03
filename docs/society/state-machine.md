# エージェントソサエティーの状態機械、記録、API の定式化

## 範囲

このドキュメントは、[formalization.md](formalization.md)「状態機械」の積 $M$ について、次の四つを式で規定する。

- 状態機械ごとの状態と遷移
- サーバープッシュによる状態の表示と、それに使用する記録の値
- 管理システムの記録 $\Sigma$ の表
- 管理システムの API（Application Programming Interface）。管理 GUI（Graphical User Interface）とエージェントが、HTTP（Hypertext Transfer Protocol）で管理システムに送信する要求の一覧である

前提は、WAISO-Auth の次の 4 個の決定である。

| 決定 | 内容 |
|---|---|
| 56 | 管理システムがタスクの計画を記録する |
| 61 | 管理 GUI に、エージェントの停止、根拠の説明の要求、変更の取消し（ロールバック）の 3 個の操作を追加する |
| 62 | 管理システムが、状態の変化を画面に送信する |
| 63 | 管理 GUI の合否を、試験の SUS（System Usability Scale）の得点と応答時間で決定する |

状態の表と記録の表 trial_tasks は、この 4 個の決定の後に、WAISO-Auth の決定 73 で改訂した。

3 個の操作の前の状態と後の状態、記録に残る値の細目は、gui-operations.md にある。このドキュメントには、状態機械と記録の全体を列挙する。ツールの呼出しを断る判定は、[guard.md](guard.md) にある。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [formalization.md](formalization.md) | 状態機械の積、検閲の回、フックと強制 |
| [WAISO-Auth の決定の索引](../waiso-auth/decisions.md) | 決定 56、61、62、63、73 |
| [gui-operations.md](../waiso-auth/formalization/gui-operations.md) | 決定 61 の 3 個の操作の遷移 |
| [gui-usability.md](../waiso-auth/formalization/gui-usability.md) | 決定 62 のサーバープッシュと表示の遅延時間、決定 63 の合格基準と試験 |
| [management/formalization.md](../waiso-auth/management/formalization.md)、[management/checks.md](../waiso-auth/management/checks.md) | 決定 56 のタスクの記録と計画の式 |
| [../waiso-auth/survey/operator-gui.md](../waiso-auth/survey/operator-gui.md) | 米国原子力規制委員会（NRC）の指針 NUREG-0700 の表 2.4 と、/api/state の応答時間の測定 |
| [guard.md](guard.md) | ツールの呼出しを断る判定 |

## 記号

| 記号 | 意味 |
|---|---|
| $A$、$A_{\mathrm{sub}}$ | $\Sigma$ のエージェントの集合と、$A_{\mathrm{sub}} = A \setminus \{o\}$ |
| $D(a)$ | $a$ の子孫。起動の親子の推移閉包である |
| $\mathrm{live}(b)$ | $\mathrm{state}(b) \in \{\text{起動}, \text{作業中}, \text{検閲待ち}\}$ |
| $E_h$ | 人間が管理 GUI から行う操作のイベントの集合。gui-operations.md の $E_h$ は、このうち $\mathrm{stop}$、$\mathrm{ask}$、$\mathrm{revert}$ の 3 個である |
| $\eta$、$\mathcal{H}$ | 遷移の記録 1 件と、その集合 |
| $V(c)$、$n(c)$ | コンテクスト $c$ の版の列 $(v_0, \dots, v_{n(c)})$ と、最後の版の番号 |
| $T$、$E_{\mathcal{P}}$ | タスクの集合と、タスクの間の依存の辺の集合 |
| $\nu$ | $\Sigma$ への書き込みの回数 |
| $t_{\mathrm{disp}}$ | $\Sigma$ が変わってから、その変化が管理 GUI のページに表示されるまでの時間 |

## 遷移

### イベントの集合

```math
E = E_{\mathrm{hook}} \cup E_{\mathrm{MCP}} \cup E_h, \qquad
E_h = \{\mathrm{decide}(m),\ \mathrm{close}(r),\ \mathrm{grant},\ \mathrm{instr}(x),\ \mathrm{task}(t),\ \mathrm{edit}(c),\ \mathrm{stop}(a),\ \mathrm{ask}(a, x),\ \mathrm{revert}(c, u),\ \mathrm{trial}\}
```

| イベント | 内容 |
|---|---|
| $\mathrm{decide}(m)$ | 確認待ちのメッセージの承認か差戻し |
| $\mathrm{close}(r)$ | レビューを閉じる決定 |
| $\mathrm{grant}$ | 終了の許可 |
| $\mathrm{instr}(x)$ | 人間の指示 |
| $\mathrm{task}(t)$ | タスクを追加するか、状態を変える操作 |
| $\mathrm{edit}(c)$ | コンテクストの保存 |
| $\mathrm{stop}(a)$、$\mathrm{ask}(a, x)$、$\mathrm{revert}(c, u)$ | 人間の 3 個の操作。下の「人間の 3 個の操作による遷移」にある |
| $\mathrm{trial}$ | 管理 GUI の試験の記録 |

$E_h$ のイベントを起こすのは、管理 GUI の API（POST /api/...）だけである。

```math
e \in E_h \implies \mathrm{actor}(e) = h
```

この式を、エージェントのツールの呼出しに対して成り立たせる判定は、guard.md「人間だけが実行できる操作のアクセス制御」にある。

### 状態機械ごとの状態

| 状態機械 | 状態 |
|---|---|
| エージェント | 起動、作業中、検閲待ち、停止、終了 |
| メッセージ | 下書き、強いルールで差戻し、検閲中（$k$）、差戻し（$k$）、改訂済み、送信済み、確認待ち、取下げ |
| タスク | 未着手、作業中、完了、取下げ |
| レビュー | 強いルール、検閲中、強いルールで差戻し、対応中、確認待ち、完了、取下げ |
| job | ready、launched、done、missed、cancelled |
| 反論 | ready、launched、judged、done、cancelled |
| コンテクスト | draft、sent、rejected。版の番号 $n(c)$ を有する |

改訂済み、強いルール、rejected の 3 個は、今のコードが使用する値で、WAISO-Auth の決定 73 で上の表に追加した。反論の judged は、カナリアのために追加した値である。次の表は、この 4 個の状態ごとに、その状態を有する状態機械と、管理システムがその状態に移す条件を示す。括弧の中は、状態を移す関数である。レビューの状態「強いルール」は、レビューの最初の回で強いルールの検査を開始したときに入り、検査を完了したときに出る。

| 状態機械 | 状態 | 入る条件 |
|---|---|---|
| メッセージ | 改訂済み | 差戻しのメッセージ $m$ について、$\mathit{revises}(m') = \mathit{id}(m)$ のメッセージ $m'$ が出たとき（`censor.open_message`） |
| レビュー | 強いルール | レビューの最初の回で、強いルールの検査を開始したとき（`censor.open_review`） |
| コンテクスト | rejected | `compose.create` で、コンテクストの長さが最大値 $L_{\max}$ を超えたとき |
| 反論 | judged | 本物の反論に判定が来て、同じプロンプトに列挙したジャッジのカナリアの判定を待つ間（`censor.submit_judgment`）。遷移は、[canary.md](canary.md)「本物の反論とカナリアの行の状態の遷移」にある |

管理 GUI でエージェントを停止したときに入る状態は、次の三つである。

- エージェントの停止
- メッセージとレビューの取下げ
- job と反論の cancelled


### 状態機械ごとの遷移を起こすもの

| 状態機械 | 遷移を起こすもの |
|---|---|
| エージェント | Agent の PreToolUse と PostToolUse、SubagentStop、$\mathrm{stop}(a)$ |
| メッセージ | `send`、`post`、`report`、`verdict`、$\mathrm{decide}(m)$、$\mathrm{stop}(a)$、$\mathrm{ask}(a, x)$ |
| タスク | `task`、`done`、$\mathrm{task}(t)$、$\mathrm{stop}(a)$ |
| レビュー | `review`、`rebut`、`verdict`、`judgment`、$\mathrm{close}(r)$、$\mathrm{stop}(a)$ |
| job | Agent の PreToolUse、`verdict`、$\mathrm{stop}(a)$ |
| 反論 | Agent の PreToolUse、`judgment`、$\mathrm{stop}(a)$ |
| コンテクスト | `compose`、Agent の PreToolUse、$\mathrm{edit}(c)$、$\mathrm{revert}(c, u)$ |

### 人間の 3 個の操作による遷移

エージェントの停止 $\mathrm{stop}(a)$ の前の条件は、$a \in A_{\mathrm{sub}} \land \mathrm{live}(a)$ である。停止の対象の集合 $B$ は、$a$ と、$a$ の子孫のうち動いているエージェントから成る。

```math
B = \{a\} \cup \{\, b \in D(a) : \mathrm{live}(b) \,\}
```

根拠の説明の要求 $\mathrm{ask}(a, x)$ の前の条件は、$a \in A \land \mathrm{live}(a) \land x \neq \varepsilon$ である。管理システムは、行為が ask のメッセージ $m_q$ を追加する。$a$ の返事 $m_r$ は、$\mathit{reply}(m_r) = \mathit{id}(m_q)$ のメッセージで、formalization.md「検閲の回」の検閲を通る。

変更の取消し（ロールバック）$\mathrm{revert}(c, u)$ の前の条件は、次の三つが全て成り立つことである。

- $\mathrm{status}(c) = \text{draft}$
- $0 \le u < n(c)$
- $v_u$ が `compose` の検査を通る

管理システムは版を 1 個追加し、前の版は変えない。

```math
V'(c) = V(c) \cdot v_{n+1}, \qquad \mathrm{content}(v_{n+1}) = \mathrm{content}(v_u), \qquad \mathrm{reverts}(v_{n+1}) = u
```

| イベント | 状態機械 | 遷移 |
|---|---|---|
| $\mathrm{stop}(a)$ | エージェント | 起動、作業中、検閲待ち → 停止（$b \in B$） |
| $\mathrm{stop}(a)$ | メッセージ | 下書き、強いルールで差戻し、検閲中、差戻し → 取下げ（$\mathit{snd}(m) \in B$） |
| $\mathrm{stop}(a)$ | レビュー | 検閲中、対応中、強いルールで差戻し → 取下げ（所有者が $B$） |
| $\mathrm{stop}(a)$ | job、反論 | ready、launched → cancelled（取り下げたメッセージとレビューのもの） |
| $\mathrm{stop}(a)$ | タスク | 作業中のまま、所有者を $h$ にする（所有者が $B$） |
| SubagentStop | エージェント | 停止 → 終了 |
| $\mathrm{ask}(a, x)$ | メッセージ | $\bot$ → 送信済み（行為 ask） |
| $\mathrm{revert}(c, u)$ | コンテクスト | 版 $n$ → $n + 1$ |

エージェントの停止では、管理システムは、$b \in B$ ごとに、行為が stop の通知 $n_b$ を追加する。宛先のエージェントが次にツールを呼ぶと、管理システムは、その PostToolUse で $n_b$ と $m_q$ をエージェントに配達する。停止の状態のエージェントが呼べるツールは、guard.md「停止したエージェントのツールの呼出しの拒否」で決定される。

### タスクを作業中に移す条件

タスクを作業中に移すのは、タスクの計画が受理され、先に完了するタスクが全て完了したときである（WAISO-Auth の決定 56）。$\mathrm{accept}(\mathcal{P})$ は、management/checks.md の、計画の修正の手順の節にある受理の条件である。$\mathcal{P}_{\mathrm{micro}}$ は、下の「記録」のタスクの 4 個の記録から作成する計画である。

```math
\text{未着手} \to \text{作業中} \iff \mathrm{accept}(\mathcal{P}_{\mathrm{micro}}) \ \land\ \forall (t', t) \in E_{\mathcal{P}} :\ \mathrm{state}(t') = \text{完了}
```

## サーバープッシュ

管理システムは、状態の変化を、サーバープッシュ（Server-Sent Events、SSE）で管理 GUI のページに送信する（WAISO-Auth の決定 62）。サーバープッシュは、ブラウザーが要求を再送信せずに、サーバーが開いたままの接続でデータを送信する方式である。SSE は、WHATWG（Web Hypertext Application Technology Working Group）の HTML Living Standard の 9.2 節が規定する方式である。SSE を選択した理由は、gui-usability.md「サーバープッシュの方式の選定」にある。

送る手順の細目と、表示の遅延時間の最大値の式は、gui-usability.md の「サーバープッシュの手順」と「最大値」にある。このドキュメントでは、記録と API に関わる次の 2 点を記載する。

- 管理システムは、全ての書き込みを society/store.py の `run` で行う。`run` は、commit のたびに $\nu$ を 1 増やす。$\nu$ は、GET /api/state の `write_count` である。
- GET /api/events の接続は、接続した直後と、$\nu$ が増えるごとに、`state()` の JSON を 1 個のイベントで送信する。

## 記録

### 来歴の形

$\Sigma$ は、W3C（World Wide Web Consortium）の PROV-DM（PROV Data Model）の形で来歴を有する。

| PROV-DM | $\Sigma$ の表 |
|---|---|
| entity | ファイル、コンテクスト $C_a$、メッセージ |
| activity | エージェントの 1 回の実行、検閲の 1 回、人間によるエージェントの停止 |
| derivation | $C_a$ を作成した連結、修正したメッセージと前の版、根拠の返事と質問 |
| revision（derivation の一種） | 変更の取消しで作成したコンテクストの版と、内容を写した元の版 |
| invalidation | エージェントの停止で取り下げたメッセージとレビュー |
| delegation | 起動の親子 |

### 遷移の記録

$\delta$ による全ての遷移は、記録 $\eta$ を 1 件ずつ $\mathcal{H}$ に追加する。$\mathcal{H}$ には追加するだけで、削除しない。

```math
\eta = (t,\ \mathrm{obj},\ \mathit{id},\ \mathrm{from},\ \mathrm{to},\ e,\ \mathrm{actor}), \qquad
\delta(s, e) = s' \implies \mathcal{H}' = \mathcal{H} \cup \{\eta\}
```

$\mathrm{obj}$ は状態機械の種類で、$e$ は遷移を起こしたイベントである。$\mathrm{actor}$ は、$h$、エージェントの名前、管理システムのどれかである。

### 変える表

| 表 | 変更 | 決定 |
|---|---|---|
| agents | state に「停止」を追加する | 61 |
| messages | act に ask と stop を、state に「取下げ」を追加する | 61 |
| reviews | state の値に「取下げ」を追加し、エージェントの停止でもこの値に移るようにする | 61 |
| jobs、rebuttals | state に cancelled を追加する | 61 |
| rebuttals | state に judged を追加する。下の表の 4 個の列を追加する | なし |

rebuttals に追加する列は、次の 4 個である。

| 列 | 値 |
|---|---|
| canary_of | カナリアの行では、カナリアを列挙した本物の反論の ID。本物の反論の行では空 |
| canary | カナリアの段落、ソース、主か試行中かの区別、生成的カナリアの ID を有する JSON |
| retry | ジャッジの再実行の回数 |
| valid | 本物の反論への判定を採ったか |

### 追加する表

| 表 | 列 | 決定 |
|---|---|---|
| context_versions | id、context_id、version、points、files、instruction、author、reverts、created | 61 |
| transitions | $\eta$ の 7 個の値と session | 61、62 |
| task_edges | pred（先に完了するタスク）、succ（後のタスク）、kind（辺の種類）、lag（秒） | 56 |
| task_estimates | task、d_lo、d_ml、d_hi（所要時間の楽観、最頻、悲観の値。秒）、written | 56 |
| task_resources | task、resource（tokens、agents）、lo、ml、hi | 56 |
| task_budgets | task、amount（トークン）、account（作業分解構成 WBS（Work Breakdown Structure）のコード） | 56 |
| trials | id、session、gui_version $v$、started、ended、sus、tlx、sa、pass、worse | 63 |
| trial_tasks | trial、task $\tau$、target $g_\tau$、t_start、t_end、success $s_\tau$、errors $e_\tau$ | 63、73 |
| timings | trial、row $r$、seconds $t_{r,j}$、at | 63 |
| canaries | id、kind（editor か judge）、censor、rule、text、quote、basis、reason、state（trial、active、rejected）、hits、misses、job_id、created | なし |

決定の列が「なし」の 2 行は、カナリアの記録である。表 canaries は生成的カナリアを有し、rebuttals の 4 列はジャッジのカナリアを有する。式は [canary.md](canary.md) にある。

trials、trial_tasks、timings は、管理 GUI の試験の記録である。式は gui-usability.md「合格基準」にある。trial_tasks の列 target には、課題 $\tau$ の対象 $g_\tau$ を、JSON の文字列で記載する。$g_\tau$ は、課題の終わりの条件に使用する対象の ID と、課題を開始したときのその対象の値の 2 個である。細目は、[design-trial.md](design-trial.md)「課題の対象と、終わりの条件」にある。

タスクの 4 個の記録の記号は、次のとおりである。$t, u \in T$ はタスクである。lo と hi は楽観と悲観の値、ml は最頻の値である。辺の種類は、management/checks.md「略語」にある。

| 表 | 記号 |
|---|---|
| task_edges | $(t, u) \in E_{\mathcal{P}}$、$\mathrm{lag}_{tu}$ |
| task_estimates | $d_t = (d^{-}_t,\ \hat d_t,\ d^{+}_t)$ |
| task_resources | $\rho_{t,r}$ |
| task_budgets | $b_t$、$h(t)$ |

管理システムは、タスクの 4 個の記録から、計画 $\mathcal{P}_{\mathrm{micro}}$ と実績の値を作成する。その式は、management/checks.md「管理システムのタスクの計画」にある。

## 管理システムの API

「人間」の列が「はい」のエンドポイントは、guard.md の人間の操作の集合 $\mathcal{A}_h$ に入る。

| エンドポイント | 本体か条件 | 応答 | 人間 |
|---|---|---|---|
| GET /api/state | なし | 状態の JSON。`launches`、`rebuttals`、`write_count`（$\nu$）を追加し、`censor_jobs` にレビューの job を含める | いいえ |
| GET /api/events | なし | SSE。接続の直後と、$\nu$ が増えるごとに状態を送信する | いいえ |
| GET /api/history?obj=&id=&actor=&since= | 絞る条件 | $\mathcal{H}$ を条件で絞った記録 | いいえ |
| GET /api/context/{id}/versions | なし | $V(c)$ | いいえ |
| POST /api/decide | メッセージと決定 | 確認待ちのメッセージの状態 | はい |
| POST /api/review/{id} | 決定 | レビューの状態 | はい |
| POST /api/grant | 許可 | 終了の許可 $\mathrm{grant}$ のイベント | はい |
| POST /api/instruction | 文 | 人間の指示 | はい |
| POST /api/task、/api/task/{id} | 題名か状態 | タスク | はい |
| POST /api/context/{id}、/api/context/{id}/preview | ファイル、要点、指示 | 保存か、保存の前の表示 | はい |
| POST /api/agent/{id}/stop | `{"note": 文}`、`{"dry_run": true}` | 変わる対象の一覧 $\mathrm{Eff}$。前の条件が偽なら 400 と理由 | はい |
| POST /api/agent/{id}/ask | `{"text": x}` | $m_q$ の ID | はい |
| POST /api/context/{id}/revert | `{"version": u}` | $v_{n+1}$ の番号。前の条件が偽なら 400 と理由 | はい |
| POST /api/trial、/api/trial/{id}/task、/timing、/answer | 試験の値 | 試験の ID か記録の結果 | はい |
| GET /api/trial/{id} | なし | 得点、区間の最大、$\mathrm{pass}(G_v)$、$\mathrm{worse}(G_v)$ | いいえ |
| POST /api/{ハーネスの名前}/... | ハーネスごと | ハーネスごと | はい |
| POST /api/pair | 1 回限りの値 $\tau$ | 人間の鍵 $\kappa_h$ のクッキー | 鍵を発行する（guard.md） |

`dry_run` が真のとき、管理システムは一覧を返すだけで、遷移を起こさない。

MCP（Model Context Protocol）のツールは、次のように変える（WAISO-Auth の決定 61）。

| ツール | 変更 |
|---|---|
| `waso_send` | 宛先 `h` を受け付ける。根拠の返事に使用する |
| `waso_inbox` | 行為の種類 stop と ask のメッセージも配達する |
| `waso_verdict`、`waso_judgment` | cancelled の対象には、エージェントの ID だけを記録し、結果を捨てる |
| 全てのツール | 停止したエージェントが呼ぶ書き込みのツールを断る（guard.md） |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-28 | 最初の版。formalization.md の状態機械と記録に、WAISO-Auth の決定 56、61、62、63 を追加するために分割した |
| 2026-11-28 | 用語の規則に合わせて、操作の名前、節の名前、語を修正した |
| 2026-11-28 | gui-usability.md の節への参照を、今の節の名前「合格基準」と「サーバープッシュの方式の選定」にした。記録の列の名前 ver と t を、version と seconds にした |
| 2026-11-28 | 「サーバープッシュと表示の遅延時間」の節から、gui-usability.md と同じ手順と式を除き、参照にした |
| 2026-11-28 | 標題に API を追加し、節の名前を「サーバープッシュ」にした |
| 2026-11-29 | WAISO-Auth の決定 73 に従い、状態の表に、改訂済み、強いルール、rejected を追加し、入る条件の表を追加した。追加する表の trial_tasks に、列 target を追加した。レビューの指摘に従い、範囲の節に決定 73 の改訂を記載し、W3C の元の用語と、task_edges と task_estimates の列の説明を追加した |
| 2026-11-29 | 反論の状態に judged を追加した。変える表に rebuttals の 4 列（canary_of、canary、retry、valid）を、追加する表に canaries を追加した。レビューの指摘に従い、rebuttals の列を表にし、参照の決定に 73 を加え、grant の行と停止の対象の文を修正した |
