# 管理 GUI の操作の状態遷移の定式化

## 範囲

このドキュメントは、決定 61 で管理 GUI に追加する 3 個の操作を、[../../society/formalization.md](../../society/formalization.md)「状態機械」の遷移として規定する。3 個の操作は、次のとおりである。

- エージェントの停止
- 根拠の説明の要求
- 変更の取消し（ロールバック）。撤回するのは、コンテクストに保存した変更である

3 個の操作に共通の権限と記録の形は、「共通の条件」の節に記載する。操作ごとの節には、次の三つの見出しを置き、その操作に固有の見出しを加える。

- 事前条件と遷移後の状態
- 検閲との関係
- 記録に残る値

合格基準と表示の遅延時間は、[gui-usability.md](gui-usability.md) にある。調査と決定のどちらにもない主張には、文の後に「（仮説）」を付ける。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [../decisions/gui-usability.md](../decisions/gui-usability.md) | 決定 61 |
| [../survey/operator-gui.md](../survey/operator-gui.md) | NUREG 9.3-1、9.3-6、ISO 9241-110 の 5.5.2 と 5.6.4 |
| [../../society/formalization.md](../../society/formalization.md) | 状態機械、検閲の回、フックと強制、記録 |
| [gui-visualization.md](gui-visualization.md) | 完全情報の可視化と、追加する表示 |
| [gui-usability.md](gui-usability.md) | 記号と略語、試験の課題 3〜5 |
| [../../society/state-machine.md](../../society/state-machine.md) | 遷移の記録 $\eta$、人間の 3 個の操作による遷移、管理システムの API |
| [../../society/guard.md](../../society/guard.md) | 停止したエージェントのツールの呼出しの拒否、$\Omega_r$ |

## 記号と略語

| 記号と略語 | 意味 |
|---|---|
| NUREG-0700 | 米国原子力規制委員会（NRC）が発行する指針で、人と設備をつなぐ画面の設計審査に使用する。NUREG 9.3-1 は、その指針の中の項目の番号である |
| MCP | Model Context Protocol。エージェントが管理システムのツールを呼ぶプロトコル |
| PROV-DM | PROV Data Model。W3C が規定した、来歴を記録する形である |
| $A$、$A_{\mathrm{sub}}$ | $\Sigma$ のエージェントの集合と、$A_{\mathrm{sub}} = A \setminus \{o\}$ |
| $D(a)$ | $a$ の子孫。起動の親子の推移閉包である |
| $\mathrm{live}(b)$ | $\mathrm{state}(b) \in \{\text{起動}, \text{作業中}, \text{検閲待ち}\}$ |
| $E_h$ | 人間の操作のイベント $\{\mathrm{stop}(a),\ \mathrm{ask}(a, x),\ \mathrm{revert}(c, u)\}$ |
| $\eta$ | 遷移の記録 1 件 |
| $V(c)$ | コンテクスト $c$ の版の列 $(v_0, \dots, v_{n(c)})$ |
| $\Omega_w$ | 停止したエージェントからの呼出しを拒否する MCP のツールの集合 |

## 共通の条件

### 権限

$E_h$ のイベントを起こすのは、管理 GUI の API（POST /api/...）だけである。エージェントが使用する MCP のツールは、$E_h$ のイベントを起こさない。

```math
e \in E_h \implies \mathrm{actor}(e) = h, \qquad \mathrm{Tools}_{\mathrm{MCP}} \cap E_h = \emptyset
```

### フック

フックの登録と hooks/hook.py は、今のまま使用する。管理システムは、既にあるフックのイベントに値を返す。3 個の操作のために、society/tools.py と society/hooks.py の関数が返す値を変える。PreToolUse のフックは、matcher が「*」で、全てのツールの前に hooks/hook.py を呼ぶ。そのため、society/hooks.py の判定で、全てのツールの呼出しを拒否できる。

### 遷移の記録

$\delta$ による全ての遷移は、記録 $\eta$ を 1 件ずつ $\mathcal{H}$ に追加する。$\eta$ の式と値は、[../../society/state-machine.md](../../society/state-machine.md)「遷移の記録」にある。このドキュメントの「記録に残る値」の節は、3 個の操作が $\mathcal{H}$ と events に追加する記録を記載する。

### 確認の手順

エージェントの停止は取り消せないので、管理 GUI は、変わる対象の一覧 $\mathrm{Eff}(\mathrm{stop}(a))$ を確認のダイアログに表示し、1 回の確定を求める。$\mathrm{Eff}$ を得るために、管理 GUI は、POST /api/agent/{id}/stop を `{"dry_run": true}` で呼ぶ。根拠の説明の要求と変更の取消しは、確認のダイアログを表示せずに行う。変更の取消しは、もう一度取り消せば元に戻る。

## エージェントの停止

NUREG 9.3-1 は、自動化を停止し、人が制御を引き継げることを求める。ISO 9241-110 の 5.5.2 は、ユーザーによる中断を挙げる。

### 事前条件と遷移後の状態

事前条件は $a \in A_{\mathrm{sub}} \land \mathrm{live}(a)$ である。停止の対象は、$a$ と、動いている子孫である。

```math
B = \{a\} \cup \{\, b \in D(a) : \mathrm{live}(b) \,\}
```

| 対象 | 遷移前の状態 | 遷移後の状態 |
|---|---|---|
| エージェント $b \in B$ | 起動、作業中、検閲待ち | 停止 |
| $\mathit{snd}(m) \in B$ のメッセージ $m$ | 下書き、強いルールで差戻し、検閲中、差戻し | 取下げ |
| 所有者が $B$ のレビュー | 検閲中、対応中、強いルールで差戻し | 取下げ |
| 取り下げたメッセージの job と、取り下げたレビューの job | ready、launched | cancelled |
| 取り下げたレビューの反論 | ready、launched | cancelled |
| 所有者が $B$ のタスク | 作業中 | 作業中のまま。所有者を $h$ にする |

$B$ のエージェントが出力した確認待ちのメッセージは、確認待ちのまま残る。決定するのは、今のとおり $h$ か $o$ である。管理システムは、$b \in B$ ごとに、エージェントの停止の通知 $n_b = (\mathit{snd} = h,\ \mathit{rcv} = b,\ \mathit{act} = \text{stop},\ q = \text{送信済み})$ を追加する。

### 停止の後の動作

- $b$ が次にツールを呼ぶと、通知 $n_b$ は、その PostToolUse の `additionalContext` で $b$ に提示される。`tools.deliver` が、行為の種類 stop と ask も配達するようにする。
- 停止の状態のエージェントが $\Omega_w$ のツールを呼ぶと、`tools.call` は呼出しを拒否する。読み取り専用のツール（`waso_inbox`、`waso_status`、`waso_state`）は使用できる。

```math
\Omega_w = \{\texttt{send}, \texttt{post}, \texttt{report}, \texttt{compose}, \texttt{review}, \texttt{rebut}, \texttt{task}, \texttt{done}, \texttt{decide}\}, \qquad
\mathrm{state}(b) = \text{停止} \land \mathit{tool} \in \Omega_w \implies \mathrm{refuse}
```

- cancelled の job への `waso_verdict` と、cancelled の反論への `waso_judgment` は、呼んだエージェントの ID を記録し、指摘と判定を捨てる。状態は cancelled のまま残る。SubagentStop の今の処理は、エディターとジャッジを終了させる。条件は、そのエージェントの ID を記録した job か反論があることである。この記録により、cancelled の対象を有するエディターとジャッジも終われる。
- ライターの SubagentStop の今の条件は、ライターが出力した次の二つが、どちらも残っていないことである。
  - 状態が検閲中のメッセージ
  - 状態が検閲中、対応中、強いルールで差戻しのレビュー

  エージェントの停止が二つを取り下げるので、条件は真になる。確認待ちのレビューは、この条件の対象に入らない。
- SubagentStop の今の処理が、状態を停止から終了に移す。

```math
\delta(\text{停止}, \mathrm{SubagentStop}) = \text{終了}
```

停止したエージェントが呼ぶツールは、Edit、Write、Bash を含めて、PreToolUse の判定で拒否する。許可するのは、読み取り専用のツールと、cancelled の対象への `waso_verdict` と `waso_judgment` である。式は、[../../society/guard.md](../../society/guard.md)「停止したエージェントのツールの呼出しの拒否」にある。$\Omega_r$ は、guard.md の、停止したエージェントが呼べるツールの集合である。この拒否により、停止の後に $b$ が実行するツールの呼出しは、$\Omega_r$ のツールの呼出しと、停止の時点で既に開始されていた呼出しだけになる。この拒否は、$b$ が通知に従うかによらずに効く。$o$ を停止するときは、$h$ がチャットでセッションを中断する。そのため、この操作の対象を $A_{\mathrm{sub}}$ にした。

### 人が作業を引き継ぐ

所有者が $h$ に移ったタスクは、タスクのビューの先頭に出る。$h$ は、そのタスクを $o$ への指示で再び依頼するか、自分で閉じる。$o$ の Stop の条件（formalization.md「フックと強制」）は、全てのタスクが完了か取下げであることを含む。そのため、所有者が $h$ に移ったタスクが作業中のままのとき、$o$ が終われるのは、$\mathrm{grant}(h)$ が真のときだけである。停止したエージェントのコンテクスト $C_a$ は、エージェントの詳細に残る。$o$ は、同じファイルで `waso_compose` を呼んで、新しいライターを起動できる。

### 検閲との関係

停止の通知 $n_b$ は $h$ が送信するので、検閲を通らない。取り下げたメッセージの状態は「取下げ」で止まり、宛先へは配達されない。そのため、エージェントの文で宛先に配達されるのは、今までどおり、検閲を通って送信済みになった文だけである。

### 記録に残る値

events に `human_stop` を 1 件追加する。値は次のとおりである。

- $a$ と $B$
- 取り下げたメッセージとレビュー
- cancelled にした job と反論
- 所有者を移したタスク
- $h$ のメモ

PROV-DM では、停止は $h$ の activity である。activity は、ある期間に起き、実体（entity）に作用する出来事である。停止と、取り下げたメッセージとの関係は、invalidation（wasInvalidatedBy）である。invalidation は、activity が実体を無効にしたことを示す関係である。

## 根拠の説明の要求

NUREG 9.3-6 は、行動と推奨の根拠を自動化に問い合わせられることを求める。

### 事前条件と遷移後の状態

事前条件は $a \in A \land \mathrm{live}(a) \land x \neq \varepsilon$ である。$x$ は $h$ が記載した質問の文である。管理システムは、質問のメッセージ $m_q$ を追加する。

```math
m_q = (\mathit{id},\ \mathit{conv} = \text{新規},\ \mathit{reply} = \bot,\ \mathit{snd} = h,\ \mathit{rcv} = a,\ \mathit{act} = \text{ask},\ c = x,\ q = \text{送信済み},\ \hat V = \emptyset)
```

$h$ は相互監視の外にいるので、$m_q$ は検閲を通らず、最初から送信済みである。管理 GUI からの指示と同じ扱いである。$a$ が次にツールを呼ぶと、$m_q$ は、その PostToolUse の `additionalContext` で $a$ に提示される。通知の文には、「根拠（読んだファイル、適用したルール、従った指示）を書き、`waso_send(to="h", reply=ID)` で返す」という手順を添える。

### 検閲との関係

$a$ の回答 $m_r$ は、$\mathit{rcv} = h$、$\mathit{act} = \text{send}$、$\mathit{reply} = \mathit{id}(m_q)$ のメッセージである。$m_r$ は、formalization.md「検閲の回」の $k = 1, \dots, 4$ の検閲を通る。$\mathrm{send}(m_r)$ の条件が真になると、$m_r$ は送信済みになる（決定 61）。4 回目でも指摘が残ったら、$m_r$ は確認待ちになる。確認待ちの $m_r$ を決定する者は、formalization.md のとおりである。$a = o$ なら $h$ が、ほかの場合は $o$ が決定する。`waso_send` は、宛先 `h` を受け付けるようにする。

質問の状態は、記録から次のように決定される。

```math
\mathrm{ans}(m_q) =
\begin{cases}
\text{回答済み} & \exists\, m_r : \mathit{reply}(m_r) = \mathit{id}(m_q) \land q(m_r) = \text{送信済み} \\
\text{未回答} & \text{上の } m_r \text{ がなく、} \mathrm{state}(a) \in \{\text{停止}, \text{終了}\} \\
\text{回答待ち} & \text{ほかの場合}
\end{cases}
```

管理 GUI は、$m_q$ と $m_r$ を組にして、メッセージのビューとエージェントの詳細に表示する。グラフには、$h$ から $a$ への点線と、$a$ から $h$ への点線を描く（[gui-visualization.md](gui-visualization.md)「追加する表示」）。

### 記録に残る値

$m_q$ の遷移 $\bot \to \text{送信済み}$ と、$m_r$ の検閲の遷移を、$\mathcal{H}$ に追加する。PROV-DM では、$m_r$ と $m_q$ の関係は derivation である。derivation は、ある実体が別の実体から作成されたことを示す関係である。

## 変更の取消し（ロールバック）

ISO 9241-110 の 5.6.4 は、使用エラーからの回復を求める。今の管理 GUI は、保存の前の変更を破棄できる。この節では、コンテクストに一度保存した変更の取消しを、版の記録で規定する。

### 版の記録

コンテクスト $c$ は、版の列 $V(c)$ を有する。

```math
V(c) = (v_0, v_1, \dots, v_{n(c)}), \qquad
v_i = (z_a,\ \mathcal{F}_a,\ \pi_a,\ t_a,\ \mathrm{author},\ \mathrm{reverts},\ t)
```

$v_0$ は、$o$ が `waso_compose` で作成した版である。$h$ が POST /api/context/{id} で保存するごとに、管理システムは版を 1 個追加する。$\mathrm{reverts}$ は、版を作成した操作が変更の取消しのとき、内容を写した元の版の番号である。ほかの版では、$\mathrm{reverts}$ は $\bot$ である。今の内容は、最後の版 $v_{n(c)}$ である。

### 取り消せる変更の集合

```math
\mathcal{U}(\Sigma) = \{\, (c, u) : \mathrm{status}(c) = \text{draft},\ 0 \le u < n(c),\ \mathrm{ok}(v_u) \,\}
```

$\mathrm{ok}(v)$ は、撤回する時点で、$v$ が `compose` の次の三つの検査を通ることである。

- 段階の順：$\lambda(f_{\pi(i)}) \le \lambda(f_{\pi(i+1)})$
- 長さ：$\lvert C_a \rvert \le L_{\max}$
- 全てのファイルがある

### 事前条件と遷移後の状態

事前条件は $(c, u) \in \mathcal{U}(\Sigma)$ である。管理システムは版を 1 個追加し、前の版は変えない。

```math
V'(c) = V(c) \cdot v_{n+1}, \qquad
\mathrm{content}(v_{n+1}) = \mathrm{content}(v_u), \qquad
\mathrm{author}(v_{n+1}) = h, \qquad \mathrm{reverts}(v_{n+1}) = u
```

管理 GUI では、$h$ が版の一覧から $v_u$ を選択すると、管理 GUI は $v_u$ を編集中の内容に読み込む。コンテクストの図は、今は保存済みの順序と編集中の順序を比べる。変更の取消しでは、保存済みの側に $v_n$、編集中の側に $v_u$ を置き、入れ替わった対の数と Kendall の τ を示す。$h$ が「撤回する」を押すと、上の遷移が起きる。

$\mathrm{status}(c) = \text{sent}$ のコンテクストは、エージェントが既に $C_a$ を受けているので、取り消せない。管理システムは要求を拒否し、管理 GUI はその理由をエラーメッセージとして表示する。$\mathrm{ok}(v_u)$ が偽のときも、管理システムは要求を拒否し、管理 GUI は通らなかった検査の名前を表示する。

### 検閲との関係

変更の取消しは、新しい文を作成しない。取消しで作成した版の内容は、過去の版のどれかに等しい。

```math
\mathrm{content}(v_{n+1}) \in \{\, \mathrm{content}(v_i) : 0 \le i \le n \,\}
```

$v_0$ の $z_a$ と $t_a$ は、formalization.md「コンテクストの組立て」のとおり、管理システムへの記載として検閲を通った。$v_1$ 以降は、$h$ が保存した版である。$h$ は相互監視の外にいるので、これらの版は検閲を通らない。そのため、どの版の内容を写しても、エージェントが記載した文は検閲を通った文だけである。

### 記録に残る値

コンテクスト $c$ の遷移（版 $n \to n+1$）を $\mathcal{H}$ に追加する。PROV-DM では、$v_{n+1}$ と $v_u$ の関係は revision である。revision は derivation の一種で、作成された実体が元の実体の改訂版であることを示す。$v_{n+1}$ は、$v_n$ の次の版である。

## ほかのファイルへの変更

3 個の操作が追加する遷移の一覧は、[../../society/state-machine.md](../../society/state-machine.md)「人間の 3 個の操作による遷移」にある。遷移を起こす API は、同じファイルの「管理システムの API」にある。この節の変更は、次のファイルに追加した。

| ファイル | 入れた変更 |
|---|---|
| [../../society/formalization.md](../../society/formalization.md) | メッセージの行為の ask と stop、状態機械の状態、「フックと強制」の表の行 |
| [../../society/state-machine.md](../../society/state-machine.md) | 遷移、PROV-DM の invalidation と revision、記録の型、管理システムの API、MCP のツール |
| [../../society/guard.md](../../society/guard.md) | 停止したエージェントの呼出しを拒否する判定と、変える関数 |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-28 | 最初の版 |
| 2026-11-28 | 停止したエージェントの Edit と Write を断れないとした文を修正した。PreToolUse の判定で、参照するだけのツールなどを除く全てのツールの呼出しを断る（../../society/guard.md）。「ほかのファイルへの変更」の変更を society/ の 3 個のファイルに追加し、この節を、追加した先の表に替えた |
| 2026-11-28 | 用語の規則に合わせて、3 個の操作の名前を、次のとおりにした。<br>・エージェントの停止<br>・根拠の説明の要求<br>・変更の取消し（ロールバック）<br>ほかの語も修正した |
| 2026-11-28 | ユーザーの指摘による用語の修正。次の用語を使用した。<br>・合格基準<br>・事前条件<br>・遷移前と遷移後の状態<br>・制御の引継ぎ<br>・ツールの呼出しの拒否<br>・読み取り専用のツール<br>・確認のダイアログ<br>・エラーメッセージ<br>・使用エラー<br>遷移と式は変えていない |
| 2026-11-28 | gui-usability.md を主題ごとに 2 本に分割したので、グラフの点線の参照先を gui-visualization.md「追加する表示」にした |
