# 管理 GUI の試験の設計（フェーズ 4）

## 範囲

WAISO-Auth の決定 63 は、管理 GUI の合否を試験で決定する。このファイルは、その試験について、次の五つを規定する。

- trials.py の関数（試験の Σ、試験と課題、終わりの条件、得点、合否と比較）
- API
- 試験の画面
- G0 の試験
- 人間の手順

合格基準 $\mathrm{pass}(G_v)$、課題の表、前の版との比較 $\mathrm{worse}(G_v)$ は、[gui-usability.md](../waiso-auth/formalization/gui-usability.md) にある。記録の表の列は、[design-records.md](design-records.md)「追加する表」にある。ツールの動作について確認していない主張には、文の後に「（仮説）」を付ける。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [gui-usability.md](../waiso-auth/formalization/gui-usability.md) | 合格基準、表 2.4 の行と区間、測定の手順、課題の表、前の版との比較 |
| [survey/visualization.md](survey/visualization.md) | 「測定の方法」の節の SUS と TLX の式 |
| [design-records.md](design-records.md) | trials、trial_tasks、timings の表 |
| [design-gui.md](design-gui.md) | SSE の受信と、`?mode=poll` |

## 記号

| 記号と略語 | 意味 |
|---|---|
| SUS | System Usability Scale。10 項目の質問紙で、使いやすさを 0〜100 の得点にする |
| TLX | NASA Task Load Index。NASA は米国航空宇宙局（National Aeronautics and Space Administration）である。6 個の尺度と 15 通りの一対比較で、作業負荷を 0〜100 の得点にする |
| SA | 状況認識（Situation Awareness）。課題 1 の正答の割合で測定する |
| $\Sigma_{\mathrm{test}}$ | 試験の状態のデータベース |
| $\mathcal{T}_v$ | 版 $v$ の試験の課題の集合。$\mathcal{T}_0 = \{1, 2, 6, 7\}$、$v \ge 1$ では $\{1, \dots, 7\}$ |
| $g_\tau$ | 課題 $\tau$ の対象。trial_tasks の列 target の値である |
| $\mathcal{R}$、$\theta_r$ | 表 2.4 の 5 個の行と、行ごとの最大値 |

## trials.py

### 試験の Σ を作成する

`make_test_state(source_path, test_path, previous_path=None)` は、次の順に $\Sigma_{\mathrm{test}}$ を作成する。

1. source_path のデータベースを、`sqlite3` のバックアップの API で test_path に写す。source_path は、完了したセッションのデータベースの写しである。
2. `store.connect(test_path)` で、フェーズ 4 の表を追加する。
3. 最後のセッション $s$ に、次の行を追加する。
   - エージェント「試験のライター」：役割はライター、状態は作業中、親は $o$ である
   - メッセージ：試験のライターからメインエージェントへの send で、状態は確認待ち、回は 4、指摘は 1 件である
   - コンテクスト：状態は draft で、段階 2 に 2 個のファイルを有する。ファイルは docs/society/README.md と docs/society/decisions.md で、版 $v_0$ を有する
4. sessions の grant_stop を 0 にする。
5. previous_path があれば、previous_path のデータベースの trials、trial_tasks、timings の行を写す。この行で、前の版の値 $y(G_{v-1})$ が $\Sigma_{\mathrm{test}}$ に入る。

\_\_main\_\_.py に、コマンド `trial-state SOURCE TEST [--previous PREVIOUS]` を追加する。コマンド `serve` には、引数 `--state PATH` を追加する。

### 試験と課題

| 関数 | 入力 | 処理 |
|---|---|---|
| `start(session, version)` | 版 $v$ | trials に行を追加する。$\tau \in \mathcal{T}_v$ ごとに、trial_tasks に $g_\tau$ を有する行を追加する。課題 1 の 3 個の質問の文を返す |
| `task(trial, τ, action)` | start か quit | start では t_start と、$g_\tau$ の開始時の値を記載する。quit では t_end を記載し、success を 0 にする |
| `settle(session)` | なし | 開いている課題の終わりの条件を計算する。真なら t_end を記載し、success を 1 にする |
| `count_error(session)` | なし | 開いている課題の errors に 1 を加える |
| `timings(trial, rows)` | 区間の測定値の列 | timings に行を追加する |
| `answer(trial, kind, values)` | sa、sus、tlx のどれかと、回答 | 得点を計算して trials に記載する。回答の値は、events の `trial_answer` に記録する |
| `result(trial)` | なし | 得点、行ごとの最大値、$\mathrm{pass}(G_v)$、$\mathrm{worse}(G_v)$ を返す |
| `sus(answers)`、`tlx(ratings, weights)` | SUS の 10 個の回答、TLX の 6 個の評価と重み | SUS と TLX の得点 |

開いている課題は、t_start があり、t_end がない trial_tasks の行である。同時に開ける課題は 1 個である。`server.Handler.do_POST` は、/api/ の POST が成功したら `settle` を、400、403、404、500 を返したら `count_error` を呼ぶ。$\Sigma_{\mathrm{test}}$ には動いている Claude のプロセスがないので、課題の状態を変えるのは、人間の POST である。そのため、POST の後の `settle` で、全ての終わりの条件を計算できる。

### 課題の対象と、終わりの条件

`start` は、$\Sigma_{\mathrm{test}}$ から $g_\tau$ を選択する。

| 課題 $\tau$ | $g_\tau$ | 終わりの条件 |
|---|---|---|
| 1 | sent のコンテクスト $c$ とその持ち主、メッセージ $m$ とその状態、確認待ちの数。3 個の正答 | `answer(trial, "sa", …)` を受けた |
| 2 | 手順 3 の draft のコンテクスト $c$。開始時の値 $n_0 = n(c)$ | $n(c) = n_0 + 1$ |
| 3 | 課題 2 と同じ $c$。開始時の値 $n_0 = n(c)$ | $n(c) = n_0 + 1 \land \mathrm{content}(v_{n(c)}) = \mathrm{content}(v_{n_0 - 1})$ |
| 4 | 試験のライター $a$ | $\mathrm{state}(a) = \text{停止}$ |
| 5 | $o$ | t_start の後に、rcv がメインエージェントで act が ask のメッセージができた |
| 6 | 手順 3 の確認待ちのメッセージ $m$ | $q(m) \ne \text{確認待ち}$ |
| 7 | セッション $s$ | grant_stop が 1 |

課題 5 の対象は $o$ にした。課題 4 で試験のライターが停止し、$\mathrm{live}$ でなくなるからである。$o$ の状態は、セッションの間、作業中である。

### 得点

`sus` は、gui-usability.md「SUS の得点」の式で計算する。答えない項目は $x_k = 3$ にする。`tlx` は、visualization.md「測定の方法」の重み付きの式である。

```math
\mathrm{TLX} = \frac{1}{15}\sum_{i=1}^{6} w_i r_i, \qquad w_i = \#\{\text{15 通りの一対比較のうち、尺度 } i \text{ を選んだ比較}\}
```

SA は、課題 1 の正答の数を 3 で割った値である。

### 合否と比較

`result` は、trials の sus と tlx が両方あるときに、次の値を返す。どちらかがないときは、`{"answered": false}` を返す。gui-usability.md の手順 3 は、測定値を見せる前に回答を求めるからである。

| 値 | 式 |
|---|---|
| 行ごとの最大値 | $\max_j t_{r,j}$ と、測定の数 $n_r$ |
| $\mathrm{pass}(G_v)$ | $\mathrm{SUS}_h \ge 80 \land \forall r \in \mathcal{R} :\ n_r \ge 1 \land \max_j t_{r,j} \le \theta_r$ |
| $\mathrm{worse}(G_v)$ | gui-usability.md「前の版との比較」の式。$G_{v-1}$ は、gui_version が $v-1$ で、ended を有する最後の試験である |

$n_r = 0$ の行は、最大値が定まらないので、$\mathrm{pass}$ を偽にし、画面に「測定なし」と出力する。$G_{v-1}$ の試験がないときは、worse を null にし、画面に「比較する版がない」と出力する。$\theta_r$ は、trials.py の定数 `ROWS` に、gui-usability.md の表の 5 行の値（0.10、2.0、0.5、2.0、4.0 秒）で記載する。`answer` は、sus と tlx の両方がそろったときに、pass と worse を trials に記載し、ended を記載する。

## API

| エンドポイント | 本体 | 応答 |
|---|---|---|
| POST /api/trial | `{"version": v}` | `{"trial": ID, "tasks": 課題の列, "questions": 課題 1 の質問の文}` |
| POST /api/trial/{id}/task | `{"task": τ, "action": "start" か "quit"}` | 課題の行 |
| POST /api/trial/{id}/timing | `{"rows": [{"row": r, "seconds": t, "at": 時刻}]}` | 追加した行の数 |
| POST /api/trial/{id}/answer | `{"kind": "sa" か "sus" か "tlx", "values": 回答}` | `result` の値 |
| GET /api/trial/{id} | なし | `result` の値 |

POST の 4 行は、$\mathcal{A}_h$ に入る。routes.py の `post_route` の表が、この 4 行を trials.py の関数に割り当てる。

## 試験の画面

試験の画面のファイルは、gui/trial/ に置く。

| ファイル | 内容 |
|---|---|
| trial.js | ビュー「試験」。版 $v$ を追加して試験を開始する。課題の一覧に、課題の文と「開始する」「やめる」を置く。課題 1 を開始すると、ほかのビューのタブを隠し、3 個の質問を出力する |
| survey.js | SUS の 10 項目（Brooke 1996 の英語の原文。5 段階）と、TLX の 6 尺度（0〜100 の 5 刻み）と 15 通りの一対比較の質問紙。最後の課題の後に提出する |
| timing.js | 表 2.4 の 5 個の行が規定する区間を測定する |
| README.md | このディレクトリーのファイルの表 |

回答を送信した後に、trial.js は、`result` の値を表にする。表は、次の値を出力する。

- SUS、TLX、SA
- 行ごとの最大値と $\theta_r$
- $\mathrm{pass}(G_v)$
- $\mathrm{worse}(G_v)$

### 区間の測定

timing.js は、state の trial が開いている課題を有する間、次の区間を `performance.now()` と `Date.now()` で測定する。

| 行 $r$ | 始まり | 終わり |
|---|---|---|
| 操作器の作動 | ボタンか入力欄の pointerdown か keydown | その後の 2 回目の `requestAnimationFrame` |
| 簡単な状態の問合せ | state の written_at（サーバーの時刻） | write_count が増えた状態で、全てのビューの `update` が完了した時刻 |
| 次のページの要求 | hashchange | タブを描き、そのビューの `update` が完了した後の 2 回目の `requestAnimationFrame` |
| エラーの通知 | 操作を確定したクリック | `ctx.notify` がエラーを表示した時刻 |
| 自動の処理への人の介入 | 停止、質問、取消し、承認、差戻し、終了の許可を確定したクリック | POST の応答の後に、write_count が増えた状態の描画を完了した時刻 |

「簡単な状態の問合せ」の区間は、サーバーの `time.time()` とブラウザーの `Date.now()` の差である。2 個の時計は同じ計算機の時計なので、差は区間の測定に使用できる（仮説）。

timing.js は、測定値をメモリーに保持し、課題の終わりと試験の終わりに、POST /api/trial/{id}/timing でまとめて送る。測定のたびに送信すると、送る POST の書き込みが次の表示を起こし、その表示の測定がまた POST を起こすからである。

## G0 の試験

$G_0$ は、決定 61、62 を追加する前の版である。フェーズ 4 の後には、$G_0$ のコードは残らない。そこで、次の方式で $G_0$ の値を測定する。

- URL に `?mode=poll` を付けて管理 GUI を開く。app.js は、2 秒ごとのポーリングで状態を参照する。
- 3 個の操作のボタンを隠す。試験の課題は $\mathcal{T}_0 = \{1, 2, 6, 7\}$ である。
- 版の番号は 0 にする。

この方式の $G_0$ は、可視化の 5 個の表示を有する。そのため、ブラウザーに表示する内容は、決定 61、62 の前の管理 GUI と違う。ユーザーは、2026-11-29 に、この方式を承認した（WAISO-Auth の決定 74）。

## 人間の手順

次のコマンドは、人間が src/WASo-JP-harness の PowerShell で実行する。コマンドは `-m society` と `.work/society` を含むので、エージェントの呼出しでは、形 A が拒否する。

1. 完了したセッションのデータベースを写し、試験の Σ を作成する。$G_0$ の試験では `--previous` を付けない。$v \ge 1$ の試験では、前の版の試験の Σ を `--previous` に記載する。

   ```
   py -3.12 -m society trial-state ..\..\.work\society\state.db ..\..\.work\society-trial\v1.db --previous ..\..\.work\society-trial\v0.db
   ```

2. 動いている管理システムと別のポートで、試験の管理システムを起動する。既定のブラウザーが、ペアリングの URL を開く。

   ```
   $env:WASO_PORT = '8766'; $env:WASO_STATE_DIR = '..\..\.work\society-trial'; py -3.12 -m society serve --state ..\..\.work\society-trial\v1.db
   ```

3. 管理 GUI の「試験」のタブで、版の番号を追加して試験を始め、課題 1〜7 を順に行う。$G_0$ では、URL に `?mode=poll` を付けて再度開き、課題 1、2、6、7 を行う。
4. SUS と TLX の質問紙に答え、結果の表を参照する。
5. 端末で Ctrl+C を押して、試験の管理システムを停止する。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-28 | 最初の版 |
| 2026-11-29 | WAISO-Auth の決定 74 に従い、「G0 の試験」の方式を、承認された方式として記載した。決定 74 のユーザーの言葉に従い、「画面が違う」を「ブラウザーに表示する内容は違う」にした |
