# 3 個の操作の設計（フェーズ 4）

## 範囲

このファイルは、WAISO-Auth の決定 61 の 3 個の操作を起こす関数と API（Application Programming Interface）を規定する。3 個の操作は、エージェントの停止、根拠の説明の要求、変更の取消し（ロールバック）である。事前条件と遷移は、[gui-operations.md](../waiso-auth/formalization/gui-operations.md) と [state-machine.md](state-machine.md)「人間の 3 個の操作による遷移」にある。このファイルは、その遷移を、どのモジュールのどの関数で起こすかを記載する。モジュールの構成は [design.md](design.md) に、遷移の記録 $\eta$ を記載するトリガーは [design-records.md](design-records.md) にある。ツールの動作について確認していない主張には、文の後に「（仮説）」を付ける。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [design.md](design.md)、[design-records.md](design-records.md) | モジュールの構成、記録の表、トリガー、`store.many` |
| [gui-operations.md](../waiso-auth/formalization/gui-operations.md) | 事前条件、遷移後の状態、停止の後の動作、記録に残る値 |
| [state-machine.md](state-machine.md) | 遷移の表と、管理システムの API |
| [design-guard.md](design-guard.md) | 停止したエージェントのツールの呼出しの拒否 |
| [design-gui.md](design-gui.md) | 3 個の操作の画面 |

## 略語

| 略語 | 元の用語 |
|---|---|
| GUI | Graphical User Interface |
| JSON | JavaScript Object Notation |
| SQL | Structured Query Language |

## API と関数

| エンドポイント | 関数 | 応答 |
|---|---|---|
| POST /api/agent/{id}/stop | `operations.stop(session, agent_id, note, dry_run)` | $\mathrm{Eff}(\mathrm{stop}(a))$ の JSON |
| POST /api/agent/{id}/ask | `operations.ask(session, agent_id, text)` | `{"msg": id(m_q)}` |
| POST /api/context/{id}/revert | `compose.revert(context_id, version)` | `{"version": n+1}` |
| GET /api/context/{id}/versions | `compose.versions(context_id)` | $V(c)$ の JSON。各版の内容を含む |

society/routes.py は、POST の表と GET の表を保持する。表の 1 行は、パスの正規表現と関数の組である（[design.md](design.md)「society/ のモジュール」）。

| 関数 | 引く表 | 割り当てる API |
|---|---|---|
| `routes.post_route(session, path, body)` | POST の表 | 上の POST の 3 行、試験の API（[design-trial.md](design-trial.md)）、state-machine.md「管理システムの API」のほかの POST |
| `routes.get_route(session, path, query)` | GET の表 | 上の GET の 1 行、試験の結果、GET /api/identity、/api/history など |

どちらの関数も、表に該当しないパスでは None を返す。

`Handler.human_post` は、`plugins.api_post` と `routes.post_route` を呼び、例外と値を次の応答にする。

| 例外か値 | 応答 |
|---|---|
| `ValueError`。`compose.ComposeError` も含む | 400 と `{"error": 理由}` |
| `KeyError` | 404 |
| 2 個の関数が、どちらも None を返す | 404 |
| ほかの例外 | 500。`Handler.do_POST` が返す |

POST /api/decide の関数 `routes.decide`（[design.md](design.md)「society/ のモジュール」）は、msg_id のメッセージがないときと、メッセージが確認待ちでないときに、`ValueError` を発生させる。そのため、この 2 個の場合も 400 になる。管理 GUI は、400 の応答でも 500 の応答でも理由を表示する。

## エージェントの停止

### 停止の対象

`operations.targets(session, agent_id)` は、事前条件 $a \in A_{\mathrm{sub}} \land \mathrm{live}(a)$ を確認し、$B$ を返す。偽のときは、次の理由で例外 `ValueError` を発生させる。

| 偽になる項 | 理由の文 |
|---|---|
| $a \notin A$ | エージェント {id} は、このセッションにない |
| $a = o$ | メインエージェントは停止できない。チャットでセッションを中断する |
| $\lnot\mathrm{live}(a)$ | 状態が {状態} のエージェントは停止できない |

$B$ は、agents の parent をたどる幅優先の探索で作成する。$D(a)$ のうち $\mathrm{live}(b)$ のエージェントを追加する。

### 変わる対象の一覧

`operations.effects(session, B)` は、$\mathrm{Eff}$ を返す。$N(B) = \{\mathrm{name}(b) : b \in B\}$ は、$B$ のエージェントの名前の集合である。メッセージとレビューとタスクは、エージェントを名前で有するので、$N(B)$ で絞る。

```math
\begin{aligned}
M_B &= \{\, m : \mathit{snd}(m) \in N(B),\ q(m) \in \{\text{下書き}, \text{強いルールで差戻し}, \text{検閲中}, \text{差戻し}\} \,\} \\
R_B &= \{\, r : \mathrm{owner}(r) \in N(B),\ \mathrm{state}(r) \in \{\text{強いルール}, \text{検閲中}, \text{対応中}, \text{強いルールで差戻し}\} \,\} \\
J_B &= \{\, j : (\mathrm{target}(j), \mathrm{target\_id}(j)) \in (\{\text{msg}\} \times M_B) \cup (\{\text{review}\} \times R_B),\ \mathrm{state}(j) \in \{\text{ready}, \text{launched}\} \,\} \\
P_B &= \{\, \rho : \mathrm{review\_id}(\rho) \in R_B,\ \mathrm{state}(\rho) \in \{\text{ready}, \text{launched}\} \,\} \\
T_B &= \{\, t : \mathrm{owner}(t) \in N(B),\ \mathrm{state}(t) = \text{作業中} \,\}
\end{aligned}
```

$R_B$ には、gui-operations.md の 3 個の状態のほかに、今のコードの状態「強いルール」を追加する。この状態は、最初の回で強いルールを検査している間の状態である。応答の JSON は、`{"agents": B, "messages": M_B, "reviews": R_B, "jobs": J_B, "rebuttals": P_B, "tasks": T_B}` の ID の列である。

### 遷移を起こす手順

`operations.stop(session, agent_id, note, dry_run)` は、次の順に処理する。

1. `targets` と `effects` で $\mathrm{Eff}$ を作成する。
2. `dry_run` が真なら、$\mathrm{Eff}$ を返す。手順 1 で実行する SQL は SELECT の文なので、$\Sigma$ と $\nu$ は変わらない。
3. 次の文の列を、`store.many` で 1 回の commit にする。
   - $B$ の agents の state を「停止」にする
   - $M_B$ の state を「取下げ」に、$R_B$ の state を「取下げ」にする
   - $J_B$ と $P_B$ の state を cancelled にする
   - $T_B$ の owner を h にする
   - $b \in B$ ごとに、通知 $n_b$ を messages に追加する。列の値は、次のとおりである
     - snd：h
     - rcv：$\mathrm{name}(b)$
     - act：stop
     - state：送信済み
     - delivered：0
     - content：停止の定型の文と、$h$ のメモ
   - events に `human_stop` を追加する。値は、$a$、$\mathrm{Eff}$、メモである
4. $\mathrm{Eff}$ を返す。

手順 3 の UPDATE と INSERT は、トリガーで $\eta$ を記載する。$e$ は POST /api/agent/{id}/stop、$\mathrm{actor}$ は h である。タスクの owner の変更では、state の値が変わらないので、トリガーは $\eta$ を記載しない。この変更は、`human_stop` の events に残る。

### 停止の後の動作

| 動作 | 関数 | 変更 |
|---|---|---|
| ツールの呼出しの拒否 | `guard.guard_pre` | [design-guard.md](design-guard.md)「停止したエージェント」 |
| $\Omega_w$ の拒否 | `tools.call` | 呼び手の agents の state が「停止」で、ツールが $\Omega_w$ に入るとき、例外 `ToolError` を発生させる。$\Omega_w$ は、waso_send、waso_post、waso_report、waso_compose、waso_review、waso_rebut、waso_task、waso_done、waso_decide である |
| 通知の配達 | `tools.deliver` | 配達する act を、send、ask、stop の 3 個にする。act が stop の文は、停止の通知と、$\Omega_r$ と、「作業を完了する」という手順にする。act が ask の文は、「根拠の説明の要求」の節の手順にする |
| cancelled の job への結果 | `censor.submit_verdict` | job の state が cancelled なら、agent_id を記録して、指摘を捨てる。state は cancelled のままにし、`settle` を呼ばない。events に `verdict_discarded` を追加する |
| cancelled の反論への判定 | `censor.submit_judgment` | 反論の state が cancelled なら、agent_id を記録して、判定を捨てる。events に `judgment_discarded` を追加する |

SubagentStop の `hooks.on_subagent_stop` は変えない。エージェントの停止の後に、今の条件は次のように真になる。

- ライター：$M_B$ と $R_B$ を取り下げたので、検閲中のメッセージと、検閲中、対応中、強いルールで差戻しのレビューが残らない。
- エディター：`submit_verdict` が agent_id を記録したので、job の行が見付かる。
- ジャッジ：`submit_judgment` が agent_id を記録したので、反論の行が見付かる。

今の処理は、条件が真のとき、state を「終了」にする。そのため、$\delta(\text{停止}, \mathrm{SubagentStop}) = \text{終了}$ になる。

起動を許可した後で、エージェントの ID がまだ付いていない起動は、$B$ に入らない。その起動のエディターは、作業中の状態から開始する。job は既に cancelled なので、エディターの結果は `submit_verdict` が捨てる。

## 根拠の説明の要求

`operations.ask(session, agent_id, text)` は、次の順に処理する。

1. 事前条件 $a \in A \land \mathrm{live}(a) \land x \ne \varepsilon$ を確認する。事前条件が偽なら、偽になった項を理由にして、例外 `ValueError` を発生させる。$x$ は、前後の空白を除いた text である。$a = o$ のエージェントの ID は `o:{session}` で、名前はメインエージェントである。
2. messages に $m_q$ を追加する。列の値は、次のとおりである。
   - snd：h
   - rcv：$\mathrm{name}(a)$
   - act：ask
   - content：$x$
   - state：送信済み
   - findings：空の列
   - conv：質問ごとの新しい値 `ask-{時刻のミリ秒}`
3. events に `human_ask` を追加する。
4. `{"msg": id(m_q)}` を返す。

`tools.deliver` は、$m_q$ の文に、次の手順を添える。

> 根拠（参照したファイル、適用したルール、従った指示）を記載し、`waso_send(to="h", reply={ID})` で返す。

回答 $m_r$ は、`waso_send` で出力する。今の `tools.t_message` は、to が "h" のとき、rcv を "h" にする。そのため、`waso_send` は宛先 h を今のまま受け付ける。$m_r$ の検閲は、今の `censor.open_message` が開始する。4 回目でも指摘が残ったら、$m_r$ は確認待ちになる。今の `hooks.inbox_notes` は、メインエージェント以外の確認待ちのメッセージを、メインエージェントに知らせる。メインエージェントの確認待ちのメッセージは、今のとおり $h$ が管理 GUI で決定する。

$\mathrm{ans}(m_q)$ は、管理 GUI の model.js の関数 `answerState(mq, messages, agents)` が、/api/state の値から計算する（[design-gui.md](design-gui.md)）。

## 変更の取消し

### 版の記録

| 関数 | 区分 | 処理 |
|---|---|---|
| `compose.create` | 変える | 引数 author を追加する。既定の値はメインエージェントである。contexts の行を追加した後に、$v_0$ を context_versions に追加する。`tools.t_compose` は、呼び手の名前 `name_of(session, agent)` を引数 author にする |
| `compose.edit` | 変える | contexts の行の変更と、版 $v_{n+1}$ の追加と、events の `context_edit` を、`store.many` で 1 回の commit にする。author は h、reverts は NULL である |
| `compose.versions(context_id)` | 新しい | context_versions の行を version の順に返す |
| `compose.valid_version(context, version)` | 新しい | 版 $v$ が通らないテストの名前の列を返す。$\mathrm{ok}(v) \iff$ 列が空 |
| `compose.revert(context_id, version)` | 新しい | 下の手順で $v_{n+1}$ を作成する |

`valid_version` の 3 個の検査は、gui-operations.md「取り消せる変更の集合」の $\mathrm{ok}(v)$ である。

| 名前 | 式 | 使用する関数 |
|---|---|---|
| 段階の順 | $\lambda(f_{\pi(i)}) \le \lambda(f_{\pi(i+1)})$ | files の stage の列 |
| 長さ | $\lvert C_a \rvert \le L_{\max}$ | `text_of` に版の内容を追加した dict |
| ファイル | 全てのファイルがある | `validate` |

### 取消しの手順

`compose.revert(context_id, version)` は、次の順に処理する。$u$ は、引数 version の値である。

1. contexts の行を参照する。$\mathrm{status}(c) \ne \text{draft}$ なら、例外 `ComposeError` を発生させる。理由の文は、状態で決定される。
   - sent：「送信済みのコンテクストは取り消せない。エージェントは既に $C_a$ を受け取った。」
   - rejected：「組立てを拒否したコンテクストは取り消せない。」
2. $n = n(c)$ を、context_versions の最大の version にする。$0 \le u < n$ でなければ、例外 `ComposeError` を発生させる。
3. `valid_version(context, v_u)` の列が空でなければ、通らなかった検査の名前を理由にして、例外 `ComposeError` を発生させる。
4. 次の文の列を、`store.many` で 1 回の commit にする。
   - contexts の points、files、instruction を、$v_u$ の値にする
   - context_versions に、version が $n+1$、author が h、reverts が $u$ の行を追加する
   - events に `context_revert` を追加する。値は、$c$、$u$、$n+1$ である
5. $n+1$ を返す。

context_versions の INSERT のトリガーは、$\eta = (t, \text{ctx}, c, \text{版}\ n, \text{版}\ n+1, e, h)$ を記載する。手順 1〜3 の拒否は、`Handler.human_post` が 400 と理由にする。管理 GUI は、この理由をエラーメッセージとして表示する。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-28 | 最初の版 |
| 2026-11-29 | 段階 2 のコードに合わせ、`post_route` を society/routes.py の関数 `post_route(session, path, body)` にし、GET の表を引く `get_route` を記載した。400 と 404 の応答を返す関数を `Handler.human_post` にし、どちらの関数も None を返したときの 404 を追加した。「略語」の節を追加した |
