# 管理 GUI の操作しやすさの定式化

## 範囲

このドキュメントは、管理 GUI の操作しやすさについて、次の二つを式で規定する。

- 合格基準 $\mathrm{pass}(G)$
- 状態を画面に表示するまでの遅延時間 $t_{\mathrm{disp}}$ の最大値

結論は、次のとおりである。

- 合格基準は、本人の SUS（System Usability Scale）が 80 以上で、NUREG-0700 の表 2.4 の全ての行の最大値を満たすことである。
- 方式は SSE（Server-Sent Events）にする。遅延時間を 2.0 秒以内にする条件は、$t_{\mathrm{draw}}^{\max} \le 0.78$ 秒である。
- 今の版 $G_0$ の遅延時間の最大値は、2.0 秒を超える。

前提は、ユーザーの決定 61〜63 である。管理 GUI に追加する 3 個の操作の名前と遷移は、[gui-operations.md](gui-operations.md) にある。完全情報の可視化の条件 $\mathrm{full}(G)$ は、[gui-visualization.md](gui-visualization.md) にある。状態機械の記号は、[../../society/formalization.md](../../society/formalization.md)「状態機械」による。調査と決定のどちらにもない主張には、文の後に「（仮説）」を付ける。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [../decisions/gui-usability.md](../decisions/gui-usability.md) | 決定 61〜63 |
| [../survey/operator-gui.md](../survey/operator-gui.md) | NUREG-0700 の要求と表 2.4、SUS の基準、今の管理 GUI との対応 |
| [../../society/survey/visualization.md](../../society/survey/visualization.md) | 「測定の方法」の節の SUS と TLX の式 |
| [../../society/formalization.md](../../society/formalization.md) | 状態機械の記号と「状態の図」 |
| [gui-operations.md](gui-operations.md) | 3 個の操作の遷移 |
| [gui.md](gui.md) | auth のビューと、件数の式 |
| [gui-visualization.md](gui-visualization.md) | 完全情報の可視化の条件 $\mathrm{full}(G)$ |
| [../../society/state-machine.md](../../society/state-machine.md) | 管理システムの API と、試験の記録の表 |
| [../../../src/WASo-JP-harness/gui/README.md](../../../src/WASo-JP-harness/gui/README.md) | 今の管理 GUI のファイルと、画面の決定の方法 |

## 記号と略語

| 記号と略語 | 意味 |
|---|---|
| $G_v$ | 版 $v$ の管理 GUI。$G_0$ は、決定 61、62 を追加する前の、2 秒ごとに状態をポーリングする版である |
| $\mathcal{T}_v$ | $G_v$ の試験で行う課題の集合。$\tau$ はその要素である |
| $x_k$ | SUS の項目 $k$ への回答。visualization.md の $s_k$ と同じ値で、課題の成否 $s_\tau$ と区別するために $x_k$ と記載する |
| $s_\tau$、$t_\tau$、$e_\tau$ | 課題 $\tau$ の成否（1 か 0）、所要時間、エラーの数 |
| $\mathcal{R}$、$\theta_r$ | NUREG-0700 表 2.4 の行の集合と、行 $r$ の応答時間の最大値 |
| $t_{\mathrm{disp}}$ | 表示の遅延時間。$\Sigma$ が変わってから、その変化が画面に表示されるまでの時間 |
| $t_c$、$t_{\mathrm{build}}$、$t_{\mathrm{net}}$、$t_{\mathrm{draw}}$ | 変化をまとめるための待ち時間、状態の JSON の生成時間、送信からブラウザーの受信までの時間、画面の描画時間 |
| $t_{\mathrm{poll}}$、$t_{\mathrm{resp}}$ | $G_0$ のポーリングの間隔（2 秒）と、/api/state の応答時間 |
| $\nu$ | $\Sigma$ への書き込みの回数。管理システムが計数する。引数を有しないので、[symbols.md](symbols.md) の $\nu(\delta, k)$ とは別の記号である |
| $\mathcal{H}$ | 遷移の記録の集合（gui-operations.md「共通の条件」） |
| SUS、TLX、SA | System Usability Scale、NASA Task Load Index、状況認識（Situation Awareness） |
| SAGAT | Situation Awareness Global Assessment Technique。作業を一時停止して状況を質問し、正答の割合で SA を測定する方法 |
| NUREG-0700 | 米国原子力規制委員会（NRC）が発行する指針で、人と設備をつなぐ画面の設計審査に使用する。NUREG は、NRC が刊行物の番号に付ける接頭辞である |
| SSE | Server-Sent Events。WHATWG（Web Hypertext Application Technology Working Group）の HTML Living Standard の 9.2 節が規定する、サーバーからブラウザーへ一方向にイベントを送信する方式 |

## 合格基準

決定 63 により、合格基準は SUS と表 2.4 の最大値の二つである。管理 GUI を使用する人はユーザー本人なので、参加者の数は $n = 1$ である。そのため、平均 $\overline{\mathrm{SUS}}$ は本人の得点 $\mathrm{SUS}_h$ に等しい。

```math
\mathrm{pass}(G_v) \iff \mathrm{SUS}_h(G_v) \ge 80 \ \land\ \forall r \in \mathcal{R} :\ \max_{j} t_{r,j}(G_v) \le \theta_r
```

$t_{r,j}$ は、試験の間に行 $r$ の区間を測定した $j$ 番目の値である。

### SUS の得点

項目は Brooke（1996）の 10 項目の英語の原文をそのまま使用する。80 を A- とする基準は、Lewis と Sauro（2018）が、原文の得点の分布から作成した。Bangor ら（2009）の平均と形容詞の評定も、原文の得点による。原文を使用すれば、本人の得点をこの基準で評価できる（仮説）。回答は 5 段階で、1 が「強く同意しない」、5 が「強く同意する」である。奇数の項目は肯定の文、偶数の項目は否定の文である。得点は visualization.md「測定の方法」の式で計算する。

```math
\mathrm{SUS} = 2.5\Big(\sum_{k \in \{1,3,5,7,9\}} (x_k - 1) + \sum_{k \in \{2,4,6,8,10\}} (5 - x_k)\Big) \in \{0, 2.5, \dots, 100\}
```

答えられない項目は、中央の $x_k = 3$ にする。この場合、その項目は得点に 2 × 2.5 = 5 点を加える。

### 表 2.4 の行と、測定する区間

各行の区間は、管理 GUI が `performance.now()` で測定し、管理システムに記録する。

| 行 $r$ | 管理 GUI での区間 | $\theta_r$（秒） |
|---|---|---:|
| 操作器の作動 | クリックかキー入力から、ボタンを押した表示かフォーカスの移動が画面に出るまで | 0.10 |
| 簡単な状態の問合せ | $t_{\mathrm{disp}}$。$\Sigma$ の書き込みから、変化した状態を示すビューの再描画の完了まで | 2.0 |
| 次のページの要求 | タブの選択から、そのビューの描画の完了まで | 0.5 |
| エラーの通知 | 操作の確定から、管理システムが要求を拒否した理由が画面に表示されるまで | 2.0 |
| 自動の処理への人の介入 | 次のどれかの操作を確定してから、その結果の状態が画面に表示されるまで。<br>・エージェントの停止<br>・根拠の説明の要求<br>・変更の取消し<br>・承認<br>・差戻し<br>・終了の許可 | 4.0 |

表 2.4 は「次のページの要求」の最大値を 0.5〜1.0 秒と記載するので、範囲の下端の 0.5 秒を使用する。下端を満たせば、範囲のどの値も満たす。値は NUREG-0700 Rev. 3 の表である。Rev. 4 で表が変わったかは、nrc.gov の PDF が HTTP 403 を返したので、まだ確認していない（operator-gui「これから確認する点」）。

### 測定の手順

1. 版 $G_v$ ができたら、ユーザー本人 $h$ は、試験用の状態 $\Sigma_{\mathrm{test}}$ で試験を 1 回行う。$\Sigma_{\mathrm{test}}$ は、完了したセッションのデータベースの写しに、次の行を追加したファイルである。
   - 状態が「作業中」のエージェント
   - 状態が「確認待ち」のメッセージ
   - 状態が「起動前」のコンテクスト

   管理システムは、このファイルを開いて起動する（`store.connect(path)`）。
2. $h$ は、管理 GUI の試験の画面で、次の表の課題を順に行う。課題の始まりは $h$ が「開始する」を押した時刻、終わりは表の終わりの条件が $\Sigma$ で真になった時刻である。$h$ が「やめる」を押したら $s_\tau = 0$ にする。
3. 最後の課題が完了したら、測定値を表示する前に、$h$ は SUS の 10 項目に答え、次に TLX の 6 尺度と 15 通りの一対比較に答える。
4. 管理システムは、次の値を計算して記録する。
   - SUS と TLX の得点、SA
   - 行ごとに、区間の値の最大値
   - $\mathrm{pass}(G_v)$
   - 前の版との比較 $\mathrm{worse}(G_v)$

$\Sigma_{\mathrm{test}}$ のエージェントには、動いている Claude のプロセスがない。そのため、根拠の説明の回答は返らない。課題 5 は質問のメッセージができた時点で完了する。

| 課題 $\tau$ | 内容 | 終わりの条件 | $G_0$ |
|---|---|---|---|
| 1 | 管理 GUI がビューを隠し、$\Sigma_{\mathrm{test}}$ から作成した 3 個の質問を表示する。質問は次の 3 個である。<br>・コンテクスト $c$ を有するエージェントの名前<br>・メッセージ $m$ の状態<br>・確認待ちのメッセージの数 | 3 個に答えた | 行う |
| 2 | 起動前のコンテクストで、同じ段階にあるファイルを並べ替え、保存する | 版の数 $n(c)$ が 1 増えた | 行う |
| 3 | 課題 2 の変更を撤回する | $\mathrm{content}(v_{n+1}) = \mathrm{content}(v_{n-1})$ | 行わない |
| 4 | 指定したライターを停止する | $\mathrm{state}(a) = \text{停止}$ | 行わない |
| 5 | 指定したエージェントに、指定した判断の根拠の説明を要求する | 質問のメッセージ $m_q$ ができた | 行わない |
| 6 | 確認待ちのメッセージを 1 件、承認か差戻しに決定する | そのメッセージの状態が変わった | 行う |
| 7 | メインエージェントの終了を許可する | $\mathrm{grant}(h)$ が真になった | 行う |

課題 1 の質問は、担当と進み具合から作成する。NUREG 9.1-7 と 9.1-8 は、この二つを画面に示すことを求める（operator-gui「これから確認する点」）。SA は正答の割合 $\mathrm{SA} = (\text{正答の数}) / 3$ である。$e_\tau$ は、課題 $\tau$ の間に管理システムがエラーを返した操作の数である。

### 前の版との比較

課題の成績、TLX、SA のしきい値は、前の版の値にする（決定 63）。比べる課題は、両方の版で行える課題 $\mathcal{T}' = \mathcal{T}_v \cap \mathcal{T}_{v-1}$ に限る。

```math
p_s = \frac{1}{\lvert\mathcal{T}'\rvert}\sum_{\tau \in \mathcal{T}'} s_\tau,\qquad
\bar{t} = \frac{1}{\lvert\mathcal{T}'\rvert}\sum_{\tau \in \mathcal{T}'} t_\tau,\qquad
\bar{e} = \frac{1}{\lvert\mathcal{T}'\rvert}\sum_{\tau \in \mathcal{T}'} e_\tau
```

```math
\theta_y(G_v) = y(G_{v-1}), \qquad
\mathrm{worse}(G_v) = \{\, y \in \{p_s, \mathrm{SA}\} : y(G_v) < \theta_y \,\} \cup \{\, y \in \{\bar{t}, \bar{e}, \mathrm{TLX}\} : y(G_v) > \theta_y \,\}
```

$p_s$ は $\mathcal{T}'$ のうち成功した課題の割合である。$\bar{t}$ と $\bar{e}$ は、失敗した課題も含めた平均である。「やめる」を押した課題の $t_\tau$ は、押した時刻までの時間である。TLX は visualization.md「測定の方法」の重み付きの式で計算する。$\mathrm{worse}(G_v)$ は、$\mathrm{pass}(G_v)$ と組にして記録し、管理 GUI の試験の画面に表示する。合否は $\mathrm{pass}(G_v)$ の二つの項で決定される。$v = 1$ の比較の相手は $G_0$ で、$\mathcal{T}' = \{1, 2, 6, 7\}$ になる。

## 状態の表示の遅延時間

### サーバープッシュの方式の選定

決定 62 により、管理システムが状態の変化を画面にサーバープッシュする。方式は SSE にする。比べた候補は、標準のブラウザーが有する 3 個の方式である。SSE は、次の三つの条件を全て満たす。

- （a）方向：通信の方向は、管理システムから画面への一方向で十分である。人の操作は、今の POST /api/... で送信する。
- （b）依存：society/server.py は Python の標準ライブラリーの `ThreadingHTTPServer` で動く。方式を追加しても、標準ライブラリーの外の依存を増やさない。
- （c）再接続：接続が切断されたら、ブラウザーが自動で再接続し、最後に受信したイベントの ID を送信する。

| 方式 $\pi$ | （a） | （b） | （c） |
|---|---|---|---|
| SSE（HTML 9.2） | 一方向 | 応答の型を `text/event-stream` にして応答の本体を書き続ける。この処理は、標準ライブラリーで記載できる | `EventSource` が再接続し、`Last-Event-ID` を送信する |
| WebSocket（RFC 6455） | 双方向 | オープニングハンドシェイク（`Sec-WebSocket-Accept`）とフレームの形式を、標準ライブラリーが有しない | ページのコードで記載する |
| ロングポーリング | 一方向 | 標準ライブラリーで記載できる | ページのコードで記載する。変化ごとに、次の要求の往復が必要である |

```math
\pi^{*} = \text{SSE} \iff \text{（a）} \land \text{（b）} \land \text{（c）}
```

WebSocket は（b）と（c）を、ロングポーリングは（c）を満たさない。

### サーバープッシュの手順

- 管理システムは、全ての書き込みを society/store.py の `run` で行い、1 個のロックの中で commit する。`run` は、commit のたびに $\nu$ を 1 増やし、待機しているスレッドに通知する。
- GET /api/events の接続ごとに、サーバーのスレッドが 1 本動く。接続した直後に、今の状態を 1 回送信する。その後は、$\nu$ が送信済みの値より大きくなるのを待つ。大きくなったら、$t_c = 0.1$ 秒待ってから、`state()` の JSON を 1 個のイベントで送信する。
- イベントは `id: ν`、`event: state`、`data: {JSON}` の 3 行である。接続の最初に `retry: 1000` を送信する。変化がない間は、15 秒ごとにコメントの行を送信し、切断された接続を検出する。
- 画面は `EventSource('/api/events')` で受信し、今の `refresh` と同じ手順で全てのビューを更新する。描画中に受信した状態は、最新の 1 個だけを保持し、描画の完了後に描画する。
- 接続が切断されたら、ヘッダーに「接続が切断された」と表示する。

$t_c$ は、1 回の検閲で 3 体のエディターがほぼ同時に書き込むときに、再描画を 1 回にまとめるための待ち時間である（仮説）。

### 最大値

書き込みが、前のイベントの JSON の生成を開始した直後に起きると、待ち時間が最も長くなる。そのとき、サーバーは生成中の JSON を送信を完了してから、$t_c$ 待って次の JSON を生成する。画面も、前の状態の描画を完了してから次を描画する。

```math
t_{\mathrm{disp}} \le t_c + 2\,t_{\mathrm{build}}^{\max} + t_{\mathrm{net}} + 2\,t_{\mathrm{draw}}^{\max}
```

/api/state の応答時間は $t_{\mathrm{build}} + t_{\mathrm{net}}$ に該当する。10 回の応答時間の最大値は、0.170 秒であった（operator-gui「今の管理 GUI と規格の要求」）。$t_{\mathrm{build}} + t_{\mathrm{net}} \le 0.170$ なので、$2\,t_{\mathrm{build}} + t_{\mathrm{net}} \le 2(0.170)$ である。これを表 2.4 の最大値に適用すると、画面の描画時間に次の条件が出る。

```math
t_{\mathrm{disp}} \le 0.1 + 2(0.170) + 2\,t_{\mathrm{draw}}^{\max} \le \theta_{\text{問合せ}} = 2.0
\iff t_{\mathrm{draw}}^{\max} \le 0.78\ \text{秒}
```

再接続の間に起きた変化は、`retry` の 1 秒の後に送信する。このときの最大値は $1.0 + 0.170 + t_{\mathrm{draw}}^{\max}$ で、$t_{\mathrm{draw}}^{\max} \le 0.78$ なら 2.0 秒に収まる。operator-gui が測定したのは /api/state の応答時間だけで、画面の描画時間 $t_{\mathrm{draw}}$ はまだ測定していない。$t_{\mathrm{draw}}$ は mermaid の図の描画を含み、図のノードと辺の数で変わる（仮説）。管理 GUI は、試験の間に $t_{\mathrm{draw}}$ を含む $t_{\mathrm{disp}}$ を、行「簡単な状態の問合せ」の値として測定する。

$G_0$ の最大値は $t_{\mathrm{poll}} + t_{\mathrm{resp}} + t_{\mathrm{draw}} = 2.17 + t_{\mathrm{draw}}$ 秒である。この最大値は、$t_{\mathrm{draw}}$ によらず 2.0 秒を超える。

SSE の接続は、タブごとに 1 本を使用する。HTML 9.2 は、次の場合の問題に注意を促している。サーバーごとの接続の数に制限のあるブラウザーで、複数のページで SSE の接続を開く場合である。ブラウザーが HTTP/1.1 でサーバーごとに開ける接続の数の最大値が 6 本のときは、POST に 1 本を確保するために、管理 GUI のタブを 5 個までにする（仮説）。

## ほかのファイルへの変更

3 個の操作による変更は、gui-operations.md「ほかのファイルへの変更」にある。完全情報の可視化による変更は、gui-visualization.md「ほかのファイルへの変更」にある。このドキュメントによる変更は、次のとおりである。

### docs/society/formalization.md

「状態の図」の「状態が変わるごとに再描画する」に、サーバープッシュの方式を SSE とすることと、上の $t_{\mathrm{disp}}$ の式を追加する。

### 管理システムの API と記録

GET /api/events、GET /api/state の `write_count`、POST /api/trial などの試験の API と、試験の記録の表 trials、trial_tasks、timings は、[state-machine.md](../../society/state-machine.md) の「管理システムの API」と「追加する表」に追加した。

### 管理 GUI

- app.js の 2 秒ごとのポーリングを、`EventSource` の受信に替える。model.js の `POLL_MS` は使わなくなる。
- 試験の画面を、modules/ にビューとして追加する。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-28 | 最初の版 |
| 2026-11-28 | 決定 61〜63 に合わせて修正した。次の五つを記載した。<br>・合格基準<br>・SUS の得点と測定の手順<br>・前の版との比較<br>・SSE による表示の遅延時間の最大値<br>・完全情報の可視化<br>3 個の操作の遷移を、gui-operations.md に分割した |
| 2026-11-28 | ユーザーの指摘による用語の修正。合格基準、表示の遅延時間などの標準の用語にした。範囲の節に結論を記載した。`write_count` の記号 $\nu$ の改行を修正した。式と数は変えていない |
| 2026-11-28 | 1 ファイルに一つの主題を記載するため、完全情報の可視化の節と、その節による変更を gui-visualization.md に移した。範囲の節を、操作しやすさの二つの式に修正した。timings の列 t を seconds にした。式と数は変えていない |
| 2026-11-28 | 課題の成功の割合の記号を、コンテクストの $c$ と区別して $p_s$ にした。API と記録の表は state-machine.md に追加したので、表を参照にした。式と数は変えていない |
