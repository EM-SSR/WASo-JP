# 管理 GUI の設計（フェーズ 4）

## 範囲

このファイルは、フェーズ 4 で変える管理 GUI のファイルと、新しいファイルを規定する。対象は、次の四つである。

- SSE（Server-Sent Events）の受信と、ペアリング
- [gui-visualization.md](../waiso-auth/formalization/gui-visualization.md)「追加する表示」の 5 個の表示
- 3 個の操作の画面
- 403 と接続の表示

試験の画面は、[design-trial.md](design-trial.md) にある。サーバーの側は、[design-records.md](design-records.md)、[design-operations.md](design-operations.md)、[design-guard.md](design-guard.md) にある。ツールの動作について確認していない主張には、文の後に「（仮説）」を付ける。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [gui-visualization.md](../waiso-auth/formalization/gui-visualization.md) | $\mathrm{full}(G)$、今のビューとの対応、5 個の表示と一致の式 |
| [gui-usability.md](../waiso-auth/formalization/gui-usability.md) | サーバープッシュの手順、表示の遅延時間 |
| [gui-operations.md](../waiso-auth/formalization/gui-operations.md) | 確認の手順、$\mathrm{ans}(m_q)$ |
| [state-machine.md](state-machine.md) | 状態機械ごとの状態と遷移 |
| [../../src/WASo-JP-harness/gui/README.md](../../src/WASo-JP-harness/gui/README.md) | 今の管理 GUI のファイルと、画面の決定の方法 |

## ファイルの構成

| ファイル | 区分 | 変更か、内容 |
|---|---|---|
| app.js | 変える | ポーリングを SSE の受信に替える。ペアリング。ビューの表に、状態機械、遷移の履歴、試験を追加する |
| index.html | 変える | 3 個のビューの section と、確認のダイアログ、質問のダイアログを追加する |
| style.css | 変える | 停止、cancelled、起動中のノード、定義の外の状態の見た目を追加する |
| README.md | 変える | ファイルの表を、この構成にする |
| modules/api.js | 変える | stop、ask、revert、versions、history、pair、試験の API。403 の応答に印を付ける |
| modules/model.js | 変える | 状態と行為の名前、`normalizeState` の項目、関数 `answerState` |
| modules/graph.js | 変える | $h$ のノードと、起動の途中のノード |
| modules/flow.js | 変える | `update` が、描画の完了の Promise を返す。launches を `buildView` の引数に追加する |
| modules/agents.js | 変える | 停止と質問のボタン、質問の一覧、起動前のコンテクストの一覧 |
| modules/context.js | 変える | 関数 `loadDraft` を追加する。版の一覧を置く |
| modules/messages.js | 変える | 行為 ask と stop の表示と、質問と回答の組 |
| modules/reviews.js | 変える | 全てのレビューの一覧と、詳細のボタン |
| modules/summary.js | 変える | 接続の切断、403 の理由、起動の回数 |
| modules/machines.js | 新しい | 状態機械の状態と、定義した遷移（純粋な関数と定数） |
| modules/statemachine.js | 新しい | 状態機械のビュー |
| modules/history.js | 新しい | 遷移の履歴のビュー |
| modules/versions.js | 新しい | コンテクストの版の一覧と、変更の取消し |
| modules/operations.js | 新しい | 停止と質問のダイアログ |
| modules/reviewdetail.js | 新しい | レビューの詳細 |
| modules/README.md | 変える | ファイルの表 |
| trial/ | 新しい | 試験の画面と測定（design-trial.md） |

gui/modules の直下の要素は、18 個から 24 個になる。規則 D-2（[docs/organize/rules.md](../organize/rules.md)）の 32 個以下である。

## 状態の受信

### SSE

app.js の `poll` を、次の `connect` に替える。

1. `new EventSource('/api/events')` を作成する。
2. state のイベントの JSON を、`accept` に追加する。
3. open で、上の帯の接続の表示を「更新」にする。error で、「接続が切断された。ブラウザーが再接続する。」と表示する。

`accept(raw)` は、`normalizeState` の値 $s$ を、次の条件のときに捨てる。$\ell$ は、最後に受けた状態である。

```math
\mathrm{boot}(s) = \mathrm{boot}(\ell) \ \land\ \mathrm{write\_count}(s) \le \mathrm{write\_count}(\ell)
```

捨てない状態は、`latest` に置く。描画中でなければ、`latest` が空になるまで、次の 3 個の手順を繰り返す。

1. `latest` を取り出し、空にする。
2. 全てのビューの `update` を呼び、返った Promise を全て待つ。
3. `timing.displayed(state)` を呼ぶ（design-trial.md「区間の測定」）。

描画中に受けた状態は、`latest` を上書きする。そのため、描画の後に描くのは、最新の 1 個の状態である。

今の `refresh` を変え、/api/state を 1 回読んで `accept` を呼ぶ関数にする。ビューは、POST の後に今のとおり `ctx.refresh()` を呼べる。URL に `?mode=poll` があるときは、`connect` の代わりに、今の `POLL_MS` の間隔で `refresh` を呼ぶ。この方式は、$G_0$ の試験に使用する（design-trial.md「G0 の試験」）。

### ペアリング

app.js は、読み込みのときに、次を行う。

1. `location.hash` が `#pair=` を先頭に有するなら、残りの文字列を $\tau$ にする。
2. `history.replaceState` で、フラグメントを `#agents` に替える。タブの選択も `location.hash` を使用するので、$\tau$ を削除した後にタブを描く。
3. `api.pair(τ)` を呼ぶ。403 なら、上の帯に「ほかのクライアントが、先にセッショントークンを受け取った。管理システムを再起動する。」と表示する。

api.js の `request` は、403 の応答で、`forbidden` の印を有する例外 Error を発生させる。`ctx.notify` は、この Error の理由を、上の帯に表示し続ける。次に POST が成功したら、表示を消去する。

## 状態と行為の名前

model.js を次のように変える。

| 定数か関数 | 変更 |
|---|---|
| `MESSAGE_STATES` | 取下げ、改訂済みを追加する |
| `TONES` | 停止を warn に、cancelled を muted にする |
| `ACT_LABELS` | ask を「根拠の説明の要求」に、stop を「停止の通知」にする |
| `normalizeState` | launches、rebuttals、context_versions、transition_counts、write_count、written_at、boot、server_starts、trial を参照する |
| `answerState(mq, messages, agents)`（新しい） | gui-operations.md の $\mathrm{ans}(m_q)$。回答済み、未回答、回答待ちのどれかを返す |

## 完全情報の可視化

### 状態機械のビュー

machines.js は、状態機械 $M_x$ ごとに、状態の列と、定義した遷移の辺を有する。辺は、state-machine.md の遷移の表と、今のコードの遷移から作成した。$\bot$ は、行を追加したときの遷移の元である。

| $x$ | 定義した遷移 |
|---|---|
| agent | $\bot$→作業中、作業中→終了、起動・作業中・検閲待ち→停止、停止→終了 |
| msg | $\bot$→検閲中、$\bot$→送信済み、検閲中→送信済み・差戻し・確認待ち、差戻し→改訂済み、確認待ち→送信済み・差戻し、下書き・強いルールで差戻し・検閲中・差戻し→取下げ |
| task | $\bot$→未着手、未着手→作業中・完了・取下げ、作業中→完了・取下げ |
| review | $\bot$→強いルール、強いルール→強いルールで差戻し・検閲中、強いルールで差戻し→検閲中、検閲中→完了・対応中・確認待ち、対応中→検閲中・完了・確認待ち・強いルールで差戻し、確認待ち→完了・取下げ、強いルール・検閲中・対応中・強いルールで差戻し→取下げ |
| job | $\bot$→ready、ready→launched、launched→done・missed、ready・launched→cancelled |
| rebut | $\bot$→ready、ready→launched、ready・launched→done、ready・launched→cancelled |
| ctx | $\bot$→draft、draft→sent・rejected、版 $n$→版 $n+1$ |

statemachine.js は、$M_x$ ごとに mermaid の stateDiagram-v2 を描く。

- ノードは状態 $s$ で、ラベルに $N_x(s)$ を記載する。$N_x(s)$ は、/api/state の行から集計する。
- 辺は、定義した遷移の全てで、ラベルに `transition_counts` の $N_x(s \to s')$ を記載する。数が 0 の辺は灰色で描く。
- 記録にあって、定義にない状態と辺は、「定義の外」として破線で描く。そのため、次の式が、定義の外の状態を含めて成り立つ。

```math
\sum_s N_x(s) = \lvert O_x \rvert
```

- 版 $n$→版 $n+1$ の辺は、draft から draft への 1 本の辺にまとめる。ラベルは、版の遷移の数の和である。

stateDiagram-v2 で辺ごとに色を変えられないときは、flowchart の `linkStyle` で描く（仮説）。ノードを選択すると、ビューの下に、その状態の対象の表を表示する。表の列は、次のとおりである。

- ID
- 名前か題名
- 状態
- 作成した時刻
- 遷移の履歴を開くボタン

この表で、7 個の状態機械が有する全ての対象が、タブの選択とノードの選択の 2 回の操作で見える。

### 遷移の履歴のビュー

history.js は、GET /api/history の値を表にする。

| 要素 | 内容 |
|---|---|
| 絞り込み | 対象の種類 obj、対象の ID、行った者 actor、時刻 since |
| 遷移の表 | $\mathcal{H}$ の行を新しい順に列挙する。列は、時刻、obj、ID、遷移の前、遷移の後、$e$、actor である |
| イベントの表 | events の行。列は、時刻、kind、値である。kind で絞り込む |
| 件数 | 応答の total。$\#\{\eta \in \mathcal{H} : \phi(\eta)\}$ である |

エージェント、メッセージ、タスク、レビューの詳細に、「履歴」のボタンを置く。このボタンは、`ctx.showHistory(obj, id)` で、絞り込みを設定して遷移の履歴のビューを開く。新しい状態を受けて write_count が増えたら、同じ絞り込みで再読み込みする。

GET /api/history の応答は、`{"transitions": 行の列, "events": 行の列, "total": 数}` である。`history.query` は、新しい順に limit 行（既定の値は 500）を返し、total に limit を外した数を記載する。

### グラフの h のノードと、起動の途中のノード

graph.js の `buildView` の引数に launches を追加する。

| 表示 | 描き方 | 一致の式 |
|---|---|---|
| $h$ のノード | ノード `h`（ラベル「人間」）を、根の前に置く。act が ask か stop のメッセージを $h$ からの点線で、rcv が h で act が send のメッセージを $h$ への点線で描く。新しい 60 本までを描く | 辺の数 $= \#\{m : h \in \{\mathit{snd}(m), \mathit{rcv}(m)\}\}$（60 本まで） |
| 起動の途中のノード | agent_id が空の起動ごとに、ノード（ラベル「起動中」と名前）を破線で描く。呼んだエージェントのノードから破線の辺を引く。caller がメインエージェントなら、$o$ のノードから引く | ノードの数 $= \#\{l \in \text{launches} : \mathit{agent\_id}(l) = \bot\}$ |

$h$ のノードは、表示するノードの数の既定の値 20 に含めない。$h$ は、常に描く 1 個のノードだからである。起動の途中のノードは、表示するノードの数に含める。減らす順では、作業中のノードと同じに扱う。mermaid の flowchart は、2 個のノードを同じ段に配置する指定を有しない（仮説）。そのため、定義の中で $h$ を根の前に記載しても、$h$ を描く位置は mermaid の配置で決定される。

### レビューの詳細

reviews.js の一覧を、完了していないレビューから、全てのレビューにする。一覧の上に、「完了していない」と「全て」を切り替える選択を置く。各行に「詳細」のボタンを置き、reviewdetail.js のダイアログを開く。ダイアログは、次の 2 個の表を出力する。

| 表 | 行 | 一致の式 |
|---|---|---|
| job | censor_jobs のうち target が review で target_id が $r$ の行。列は、回、エディターの種類、状態、valid | $\#\text{job} = \#\{j : \mathit{target}(j) = \text{review},\ \mathit{target\_id}(j) = r\}$ |
| 反論と判定 | rebuttals のうち review_id が $r$ の行。列は、回、fid、反論の理由、状態、判定、判定の理由 | なし |

### 起動前のコンテクストの一覧

$o$ を選択したときに、agents.js は、起動前のコンテクストと rejected のコンテクストの一覧を出力する。行を選択すると、context.js が、そのコンテクストを編集の画面に表示する。

この一覧を追加する理由は、次のとおりである。今の agents.js は、選択したエージェントの context_id のコンテクストを表示する。そのため、起動の前のコンテクスト（status が draft で、どのエージェントの context_id でもないもの）は、今の管理 GUI に出ない。gui-visualization.md の表は、contexts を「満たす」としたが、この点が欠けていた。

## 3 個の操作の画面

| 操作 | ファイル | 画面の流れ |
|---|---|---|
| エージェントの停止 | operations.js、agents.js | エージェントの詳細の「停止」を押す。`api.stop(id, {dry_run: true})` の $\mathrm{Eff}$ を、確認のダイアログに種類ごとの件数と ID で出力する。メモを記載して「停止する」を押すと、`api.stop(id, {note})` を呼ぶ。ボタンは、$o$ 以外の、$\mathrm{live}$ のエージェントに送信する |
| 根拠の説明の要求 | operations.js、agents.js | 「根拠を聞く」を押し、質問のダイアログに $x$ を記載して送る。確認のダイアログは出さない。ボタンは、$\mathrm{live}$ の全てのエージェントに送信する |
| 変更の取消し | versions.js、context.js | コンテクストの版の一覧（版の番号、作成した者、reverts、時刻）から $v_u$ を選択する。GET /api/context/{id}/versions の $v_u$ の内容を、`context.loadDraft` で編集中の内容にする。今のコンテクストの図が、保存済みの $v_n$ と編集中の $v_u$ を並べ、入れ替わった対の数と、Kendall の順位相関係数を出力する。「撤回する」を押すと、`api.revert(id, u)` を呼ぶ |

400 の応答の理由は、`ctx.notify` がエラーメッセージとして出す。

質問と回答は、次の 2 か所に表示する。

- messages.js：act が ask のメッセージの詳細に、$\mathrm{ans}(m_q)$ と、reply が $\mathit{id}(m_q)$ の回答 $m_r$ を出力する。
- agents.js：エージェントの詳細に、そのエージェントへの質問の一覧と $\mathrm{ans}(m_q)$ を出力する。

## 403 と接続の表示

summary.js を次のように変える。

| 表示 | 内容 |
|---|---|
| 接続 | 切断のとき「接続が切断された。ブラウザーが再接続する。」 |
| 403 の理由 | api.js の `forbidden` の Error の理由。次の POST の成功まで保持する |
| 起動の回数 | state の server_starts。項目「サーバーの起動」 |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-28 | 最初の版 |
