# 完全情報を可視化する管理 GUI の定式化

## 範囲

このドキュメントは、管理 GUI が管理システムの記録 $\Sigma$ の全ての状態を見せる条件 $\mathrm{full}(G)$ を式で規定する。依頼の言葉は「状態機械としての状態について完全情報な可視化」である。

結論は、次のとおりである。

- $\mathrm{full}(G)$ は、$\Sigma$ の全ての対象が、表示の遅延時間の後に、最初の画面から 2 回以下の操作で見えることである。
- 今のビューは、次の四つを表示しない。欠ける表示の全体は「今のビューとの対応」の表にある。
  - 起動の途中のエージェント
  - 反論
  - 遷移の履歴
  - 状態機械の図
- 追加する表示は 5 個である。表示ごとの一致の式は「追加する表示」の表にある。

前提は、ユーザーの決定 61 と 62 である。表示の遅延時間 $t_{\mathrm{disp}}$ と合格基準は、[gui-usability.md](gui-usability.md) にある。管理 GUI に追加する 3 個の操作の遷移は、[gui-operations.md](gui-operations.md) にある。状態機械の記号は、[../../society/formalization.md](../../society/formalization.md)「状態機械」と [../../society/state-machine.md](../../society/state-machine.md) による。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [../decisions/gui-usability.md](../decisions/gui-usability.md) | 決定 61〜63 |
| [gui-usability.md](gui-usability.md) | 合格基準と、表示の遅延時間 $t_{\mathrm{disp}}$ の最大値 |
| [gui-operations.md](gui-operations.md) | 3 個の操作の遷移と、遷移の記録 $\eta$ の型 |
| [../../society/formalization.md](../../society/formalization.md) | 状態機械の記号と「状態の図」 |
| [../../society/state-machine.md](../../society/state-machine.md) | 状態機械ごとの状態と遷移、記録の表 |
| [../../../src/WASo-JP-harness/gui/README.md](../../../src/WASo-JP-harness/gui/README.md) | 今の管理 GUI のファイルと、画面の決定の方法 |

## 記号と略語

| 記号と略語 | 意味 |
|---|---|
| SSE | Server-Sent Events。サーバーからブラウザーへ一方向にイベントを送る方式（gui-usability.md） |
| $\Omega(\Sigma)$ | $\Sigma$ の全ての対象（行）の集合 |
| $\mathrm{shown}_u(\Sigma)$ | ビュー $u$ が $\Sigma$ から表示する対象の集合 |
| $\mathrm{steps}(\omega)$ | 最初の画面から対象 $\omega$ が見えるまでの操作の数。計数する操作は、タブの選択と、ノードか行の選択である |
| $\mathcal{H}$、$\eta$ | 遷移の記録の集合と、その要素（gui-operations.md「共通の条件」） |
| $M_x$、$O_x$ | 状態機械 $x$ と、その対象の集合 |
| $N_x(s)$、$N_x(s \to s')$ | 状態 $s$ にある対象の数と、$s$ から $s'$ への遷移の記録の数 |
| $\phi$ | 遷移の履歴のビューで、人間が選択した絞り込みの条件 |

## 条件

$\Omega(\Sigma)$ は、対象ごとに、今の状態と遷移の記録（$\mathcal{H}$ の要素）を含む。

```math
\mathrm{full}(G) \iff \forall \omega \in \Omega(\Sigma)\ \exists \text{ビュー } u :\ \omega \in \mathrm{shown}_u\bigl(\Sigma(t - t_{\mathrm{disp}})\bigr) \ \land\ \mathrm{steps}(\omega) \le 2
```

## 今のビューとの対応

次の四つを読んで、表にした。

- [gui/README.md](../../../src/WASo-JP-harness/gui/README.md)
- [gui/modules/README.md](../../../src/WASo-JP-harness/gui/modules/README.md)
- [society/server.py](../../../src/WASo-JP-harness/society/server.py) の `state()`
- [society/flow.py](../../../src/WASo-JP-harness/society/flow.py)

| $\Sigma$ の部分 | 内容 | 今のビュー | 判定 |
|---|---|---|---|
| sessions | 目標、終了の許可 | ヘッダー | 満たす |
| agents | 役割、状態、親、コンテクストの ID | グラフ、エージェントの詳細 | 満たす |
| launches | 起動を許可した後、エージェントの ID がまだ付いていない起動 | /api/state に含まれていない | 欠ける |
| contexts | ファイル、順序、要点、指示、状態 | コンテクストの表示と図 | 満たす。版の記録はない |
| messages | 全ての行為の種類のメッセージと指摘 | メッセージのビュー | 満たす |
| jobs | エディターの回、状態、見逃し | メッセージの詳細。レビューの job は出ない | 一部 |
| rebuttals | 反論とジャッジの判定 | /api/state に含まれていない | 欠ける |
| tasks、instructions | タスク、人間の指示 | タスクと指示のビュー | 満たす |
| events | 遷移の履歴 | /api/state に含まれていない | 欠ける |
| 状態機械 $M$ | 状態と遷移、状態ごとの数 | 図がない | 欠ける |

次の表は、依頼が求める図の要求ごとに、今の図が満たすかを示す。今の図は、サブエージェントを呼ぶ様子を描く mermaid の図 $g_h(M)$（formalization.md「状態の図」）である。

| 図の要求 | 今の図（flow.py、graph.js） | 判定 |
|---|---|---|
| 起動を実線、メッセージを点線、エージェントごとの subgraph | flow.py が作る | 満たす |
| 状態が変わるごとに再描画する | 2 秒ごとにポーリングする | 満たさない。決定 62 の SSE を入れた後に満たす |
| 20 ノードを超える木 | graph.js が枝を折り畳み、ノードの操作で展開する | 満たす |
| メッセージの辺 | 行為が `send` の新しい 60 本 | 満たす。古い辺はメッセージのビューにある |
| 人間 $h$ との通信 | $h$ のノードがない | 欠ける |
| 起動の途中のエージェント | ノードがない | 欠ける |

## 追加する表示

| 表示 | 内容 | 一致の式 |
|---|---|---|
| 状態機械のビュー | 状態機械 $M_x$ ごとに mermaid の stateDiagram-v2 を描く。ノードは状態 $s$ で、ラベルに数 $N_x(s)$ を書く。辺は定義した全ての遷移で、ラベルに記録の数 $N_x(s \to s')$ を書く。数が 0 の辺は灰色で描く | $\sum_s N_x(s) = \lvert O_x \rvert$ |
| 遷移の履歴のビュー | $\mathcal{H}$ を新しい順に並べ、対象の種類、対象、行った者、時刻で絞り込む。ほかのビューで対象を選択すると、その対象の記録を表示する | 件数 $= \#\{\eta \in \mathcal{H} : \phi(\eta)\}$ |
| グラフの $h$ のノード | $h$ を根の横に置き、質問と停止の通知を $h$ からの点線、回答を $h$ への点線で描く | 辺の数 $= \#\{m : h \in \{\mathit{snd}(m), \mathit{rcv}(m)\}\}$（新しい 60 本まで） |
| 起動の途中のノード | エージェントの ID が空の起動を、呼んだエージェントの子に「起動中」のノードとして破線で描く | ノードの数 $= \#\{l \in \text{launches} : \mathit{agent\_id}(l) = \bot\}$ |
| レビューの詳細 | レビューごとに、job と反論と判定を列挙する | $\#\text{job} = \#\{j : \mathit{target}(j) = \text{review}\}$ |

$N_x(s)$ と $N_x(s \to s')$ は、次の式で計数する。

```math
N_x(s) = \#\{\, o \in O_x : \mathrm{state}(o) = s \,\}, \qquad
N_x(s \to s') = \#\{\, \eta \in \mathcal{H} : \mathrm{obj}(\eta) \in O_x,\ \mathrm{from}(\eta) = s,\ \mathrm{to}(\eta) = s' \,\}
```

## ほかのファイルへの変更

このドキュメントによる変更は、次のとおりである。表示の遅延時間と試験による変更は、gui-usability.md「ほかのファイルへの変更」にある。

### docs/society/formalization.md

「状態機械」の $M$ を、$\Sigma$ の全ての状態を持つ積にする。

```math
M = M_{\mathrm{agent}} \times M_{\mathrm{msg}} \times M_{\mathrm{task}} \times M_{\mathrm{review}} \times M_{\mathrm{job}} \times M_{\mathrm{rebut}} \times M_{\mathrm{ctx}}
```

| 追加する状態機械 | 状態 |
|---|---|
| レビュー | 検閲中、強いルールで差戻し、対応中、確認待ち、完了、取下げ |
| job | ready、launched、done、missed、cancelled |
| 反論 | ready、launched、done、cancelled |
| コンテクスト | draft、sent。版の番号 $n(c)$ を持つ |

「記録」に、遷移の記録の型 $\eta$（gui-operations.md「共通の条件」）を追加する。

### 管理システムの API

| エンドポイント | 内容 |
|---|---|
| GET /api/history?obj=&id=&actor=&since= | $\mathcal{H}$ を条件で絞り込んで返す |
| GET /api/state に追加する項目 | `launches`（エージェントの ID が空の起動）、`rebuttals`。`censor_jobs` にレビューの job を含める |

### 管理 GUI

状態機械のビューと、遷移の履歴のビューを、modules/ にビューとして追加する。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-28 | 最初の版。gui-usability.md の「完全情報の可視化」の節と、その節による変更を、このファイルに移した。式と表の内容は変えていない |
