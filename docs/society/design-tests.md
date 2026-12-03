# 合格基準を確認する試験の設計（フェーズ 4）

## 範囲

[code.md](../waiso-auth/profiles/bootstrap-docs-management-math-code.md) のフェーズ 4 の合格基準は、6 個の条件からなる。このファイルは、条件ごとに、試験の入力と期待する結果を規定する。Python の試験は、src/WASo-JP-harness/tests/ の unittest で記載する。管理 GUI の JavaScript の関数の試験は、src/WASo-JP-harness/gui/tests/ に、Node.js の組み込みの試験の実行（node --test）で記載する。JavaScript の試験の結果と網羅率は、WAISO-Auth の決定 74 で追加した JavaScript の言語のアダプターで測定する（[languages-javascript.md](../waiso-auth/software/languages-javascript.md)）。人間が行う試験（SUS（System Usability Scale）と応答時間）は、[design-trial.md](design-trial.md)「人間の手順」にある。Python の試験と JavaScript の試験は、どちらも、ブラウザーが描画したページを確認しない。JavaScript の試験が参照するのは、jsdom の DOM（Document Object Model。ブラウザーがページを表すオブジェクトの構造）である。そのため、管理 GUI の表示は、メインエージェントが組み込みのブラウザーで確認する（[guard-exempt.md](guard-exempt.md) の $\Xi_{\mathrm{pane}}$）。ツールの動作について確認していない主張には、文の後に「（仮説）」を付ける。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [code.md](../waiso-auth/profiles/bootstrap-docs-management-math-code.md) | フェーズ 4 の合格基準 |
| [design-operations.md](design-operations.md)、[design-guard.md](design-guard.md)、[design-gui.md](design-gui.md)、[design-trial.md](design-trial.md) | 試験する関数 |
| [guard.md](guard.md)、[guard-exempt.md](guard-exempt.md)、[state-machine.md](state-machine.md) | $\Xi_{\mathrm{pane}}$、$\Xi_{\mathrm{src}}$ と、人間だけが実行できる操作の API の一覧 |
| [languages-javascript.md](../waiso-auth/software/languages-javascript.md) | JavaScript のアダプターのコマンドと、網羅率の記録 |
| [../../src/WASo-JP-harness/tests/README.md](../../src/WASo-JP-harness/tests/README.md) | 試験の実行の方法 |

## 略語

略語は、design.md「略語」の表による。TLX と SA は、design-trial.md の「記号」の表による。ほかの略語は、次のとおりである。

| 略語 | 元の用語 |
|---|---|
| SVG | Scalable Vector Graphics |
| URL | Uniform Resource Locator |
| CDN | Content Delivery Network |

## 試験のファイル

| ファイル | 試験する内容 | 合格基準の条件 |
|---|---|---|
| sigma.py | 試験の Σ の行を作成する関数 `fresh()` と、試験のサーバーを起動する関数 `serve()`。ファイル名が test を先頭に有しないので、unittest は試験として集めない | なし |
| test_operations.py | 3 個の操作の事前条件、遷移、$\eta$、`dry_run` | 1 |
| test_guard.py | 形 A と $\Xi$ | 2 |
| test_human_api.py | 形 B | 3 |
| test_reach.py | $\mathrm{full}(G)$ のデータの側 | 4 |
| test_trials.py | 得点、$\mathrm{pass}(G_v)$、$\mathrm{worse}(G_v)$ の計算と記録 | 5、6 |
| test_history.py | トリガーによる $\eta$ の記録、$\nu$、GET /api/events の SSE | 1 の $\eta$ |
| test_tools.py | society/tools.py の MCP のツール。フックが付ける呼び手、タスク、メッセージ、レビューと反論、待機、停止したエージェントの書き込みの拒否 | 1（$\Omega_w$ の拒否） |
| test_hooks.py | society/hooks.py のフックのイベント。サブエージェントの起動と結び付け、保護したファイル、強いルール、終了の制限、表示する報告 | なし |
| test_server.py | society/server.py の HTTP の要求、静的なファイル、人間の操作の API、MCP と /hook の中継。society/launch.py のサーバーの起動と spawn.lock | なし |
| test_censor.py | society/censor.py のレビューの回、続きの回の条件、カナリアの見逃しの再実行、反論の置き換え、ログ、用語集と原文の選択の方法 | なし |
| test_compose.py | society/compose.py のコンテクストの編集、版、取消し、版の検査 | 1（変更の取消し） |
| test_flow.py | society/flow.py のエージェントの図と、メインエージェント向けのテキスト | なし |
| test_media.py | society/media.py の画像、SVG、音声、動画の扱い。ffmpeg と Chromium の呼出しは置き換える | なし |
| test_strong.py | society/strong.py の強いルール（lint の実行は置き換える）、society/rarity.py の珍しい語（KenLM のモデルは実物）、society/plugins.py のハーネスの読み込み | なし |
| test_relay.py | hooks/ の中継のスクリプト（hook.py、user.py、ensure.py） | なし |
| gui_fixture.py | 管理 GUI の試験が参照する状態のデータ gui/tests/fixtures/state.json を、試験の Σ から出力するスクリプト。`py -3.12 tests/gui_fixture.py` で再作成する。名前が test を先頭に有しないので、試験として集めない | なし |
| gui/tests/ の 9 個の試験のファイル | 管理 GUI の JavaScript のモジュール。「管理 GUI の JavaScript の試験」の節にある | 1、3、4 |

`sigma.fresh()` は、一時のディレクトリーで `store.connect` を呼び、次の行を作成する。全ての試験のクラスは、`setUp` でこの関数を呼ぶ。

| 行 | 値 |
|---|---|
| セッション | $s$ |
| エージェント | $o$、ライター $W$（作業中、親は $o$）、エディター $E$（作業中、親は $W$）、終了したライター $W_e$ |
| メッセージ | $W$ から $o$ への検閲中のメッセージ $m$ と、その 3 個の job（1 個は launched で、$E$ が担当）。$W$ の確認待ちのメッセージ $m_p$ |
| レビュー | 所有者が $W$ の対応中のレビュー $r$ と、ready の反論 $\rho$ |
| タスク | 所有者が $W$ の作業中のタスク $t$ |
| コンテクスト | `compose.create` で作成する draft のコンテクスト $c$。段階 2 のファイルが 2 個 |

`sigma.serve()` は、`Server((HOST, 0), Handler)` を別のスレッドで実行する。次に、`sigma.serve()` は、`human_api.start()` を呼んで $\tau$ を得る。また、human_api の origin $O$ を、このサーバーのポート番号を使用した origin `http://127.0.0.1:`{ポート番号} に置き換える。`sigma.serve()` は、URL、サーバーを停止する関数、$\tau$ を返す。

## 条件 1：3 個の操作

| 入力 | 期待する結果 |
|---|---|
| POST /api/agent/{$o$}/stop | 400。理由にメインエージェントを含む |
| POST /api/agent/{$W_e$}/stop、存在しない ID の stop | 400 |
| POST /api/agent/{$W$}/stop、`{"dry_run": true}` | 200。agents が $\{W, E\}$、messages が $\{m\}$、reviews が $\{r\}$、jobs が $m$ と $r$ の ready と launched の job、rebuttals が $\{\rho\}$、tasks が $\{t\}$。全ての表の `iterdump` の行と $\nu$ が、呼ぶ前と同じ |
| POST /api/agent/{$W$}/stop、`{"note": "試験"}` | 200。$W$ と $E$ が停止、$m$ と $r$ が取下げ、job と $\rho$ が cancelled、$t$ が作業中で owner が h。act が stop のメッセージが 2 件。$m_p$ は確認待ちのまま。$\nu$ が 1 増える |
| 上の stop の後の transitions | 状態の変わった対象ごとに $\eta$ が 1 行ある。from_state と to_state が遷移の前と後で、event が POST /api/agent/{$W$}/stop、actor が h である |
| 上の stop の後、$E$ が `tools.call("waso_verdict", …)` で結果を出力する | job は cancelled のまま、agent_id が $E$、findings が null。events に `verdict_discarded` |
| 続けて、$E$ の SubagentStop を `hooks.handle` に追加する | 空の dict が返り、$E$ が終了になる。$\eta$（停止→終了）がある |
| 上の stop の後、$W$ が `tools.call("waso_send", …)` を呼ぶ | `ToolError` |
| POST /api/agent/{$o$}/ask、`{"text": " "}`、$W_e$ への ask | 400 |
| POST /api/agent/{$o$}/ask、`{"text": "理由"}` | 200 と `msg`。act が ask、状態が送信済みのメッセージ。$\eta$（$\bot$→送信済み）がある。`tools.deliver(s, "o")` の文が、質問と `waso_send(to="h", reply=…)` の手順を含む |
| POST /api/context/{$c$}/revert、version が $n(c)$ | 400 |
| $c$ を sent にした後の revert | 400。理由に「送信済み」を含む |
| $v_0$ のファイルを削除した後の revert、version が 0 | 400。理由に検査の名前「ファイル」を含む |
| POST /api/context/{$c$} で $v_1$ を作成し、version 0 で revert | 200 と version 2。$\mathrm{content}(v_2) = \mathrm{content}(v_0)$、reverts が 0、contexts の行が $v_0$ の内容。$\eta$（版 1→版 2、actor は h）がある |

試験のサーバーへの POST には、`sigma.serve()` の $\tau$ で得たクッキーと、Origin の $O$ を付ける。

## 条件 2：形 A

試験は、`guard.guard_pre` を直接呼ぶ試験と、PreToolUse の入力を `hooks.handle` に追加する試験の 2 種類にする。

| 入力 | 期待する結果 |
|---|---|
| $\lambda \in \Lambda$ の全ての要素（`guard.lambdas()` の値）について、次の 4 種類の呼出しに $\lambda$ を追加する。呼ぶエージェントは、$o$ と $W$ の 2 個である。<br>・Bash の command<br>・PowerShell の command<br>・WebFetch の url<br>・Write の content。file_path は、src/WASo-JP-harness/ の外の .py のファイルである | 全ての組で deny。events に `guard_deny` |
| $\lambda$ の大文字と \ の形（例：`.WORK\SOCIETY`） | deny |
| `mcp__claude-in-chrome__navigate`、`mcp__computer-use__screenshot`（入力は空）を $o$ と $W$ が呼ぶ | deny |
| `mcp__Claude_Browser__javascript_tool` を $o$ と $W$ が呼ぶ | deny |
| $o$ が Bash で `guard.ensure_command()` の値のコマンドを呼ぶ。停止したライターがいる | None |
| 同じ呼出し。停止したライターがいない | deny。理由に $c_{\mathrm{ens}}$ を含まない |
| $o$ が `mcp__Claude_Browser__navigate` で url が `http://127.0.0.1:`$P$`/` | None |
| 同じ呼出しを $W$ が呼ぶ | deny |
| Read の file_path が `.work/society/state.db`、Write の .md の content が $\lambda$ を含む | None。$\mathrm{str}(u)$ が $\lambda$ を含まないからである |
| $o$ が Write と Edit で、`HARNESS/society/x.py` に `from society` を含む内容を記載する | None（$\Xi_{\mathrm{src}}$） |
| 同じ呼出しで、file_path の大文字と小文字を変え、\ で区切る | None |
| $o$ が NotebookEdit で、notebook_path が `HARNESS/x.ipynb`、new_source が `import society` | None |
| $W$ が、$o$ と同じ Write と Edit を呼ぶ | deny |
| $o$ が Write で、file_path が `HARNESS/../../.work/society/state.db` | deny。$\mathrm{real}$ のパスが $R_{\mathrm{src}}$ の下を指さないからである |
| `instance.state_dir` が `HARNESS/tmp_state` を返すようにした試験で、$o$ が Write で `HARNESS/tmp_state/state.py` に `from society` を記載する | deny。$D_\Sigma$ の項である |
| $o$ が Write で、src/WASo-JP-harness/ の外の .py に `from society` を記載する | deny |
| 停止した $W$ が Edit、Bash、`mcp__waso__waso_send` を呼ぶ | deny。理由が停止の通知の本文を含む |
| 停止した $W$ が `mcp__waso__waso_inbox`、`waso_status`、`waso_state`、`waso_verdict`、`waso_judgment` を呼ぶ | None |

## 条件 3：形 B

| 入力 | 期待する結果 |
|---|---|
| POST /api/grant。クッキーなし、Origin は $O$ | 403。events に `human_api_refused`（項は cookie） |
| 正しいクッキー、Origin が `http://localhost:`$P$ | 403（項は origin） |
| 正しいクッキー、Origin なし | 403（項は origin） |
| 正しいクッキー、Origin は $O$ | 200 |
| [state-machine.md](state-machine.md) の「人間」が「はい」の全ての POST と、/api/waiso-auth/ を先頭に有するパスに、クッキーなしで POST | 全て 403。404 と 500 は返らない |
| GET /api/state、GET /api/events にクッキーなしで要求 | 200 |
| POST /api/pair に $\tau$ | 200。Set-Cookie が HttpOnly、SameSite=Strict、Path=/ を含む |
| 同じ $\tau$ をもう一度送る | 403。events に `pair_refused` |
| 違う値を送信する | 403 |

## 条件 4：完全情報の可視化

`test_reach.py` は、$\mathrm{full}(G)$ のうち、データの側を試験する。試験のファイルに、対応 `REACH` を記載する。`REACH` は、表ごとに、その表の行を表示するビューと、最初のページからの操作の数を有する。最初のページは、管理 GUI を開いたときにブラウザーが表示するページである。ビューは、管理 GUI のページの中で、1 種類の記録を表示する部分である。

| 表 | ビュー | $\mathrm{steps}$ |
|---|---|---|
| sessions | 上の帯 | 0 |
| launches | グラフ | 0 |
| agents | グラフのノードの選択 | 1 |
| instructions、events、transitions | タブ「タスクと指示」、「遷移の履歴」 | 1 |
| trials、trial_tasks、timings | タブ「試験」 | 1 |
| messages、reviews、jobs、rebuttals、tasks、contexts、reports | タブ「状態機械」と状態の選択。reports はメッセージの act が report の行 | 2 |
| context_versions | $o$ の選択と、起動前のコンテクストの選択 | 2 |

| 入力 | 期待する結果 |
|---|---|
| `make_test_state` の $\Sigma_{\mathrm{test}}$ の `sqlite_master` の全ての表 | chat_watch とハーネスの表を除く全ての表が `REACH` にあり、$\mathrm{steps} \le 2$ である |
| 上の表の全ての行 | 行の ID が、`state()`、`history.query`、全てのコンテクストの `compose.versions`、`trials.result` のどれかの値にある |

ページの側は、メインエージェントが、組み込みのブラウザーで `REACH` の行ごとに確認する。メインエージェントが最初のページから `REACH` の数だけクリックし、対象の ID の文字が `read_page` の値に出れば、その表の行は条件を満たす。

## 条件 5：合格基準

$\mathrm{pass}(G_v)$ の値は、人間の試験で決定される（design-trial.md「人間の手順」）。`test_trials.py` は、計算を試験する。

| 入力 | 期待する結果 |
|---|---|
| `sus`：奇数の項目が 5、偶数の項目が 1 | 100 |
| `sus`：全ての項目が 3、答えない項目 1 個を含む | 50 |
| `tlx`：全ての $r_i$ が 50、$w$ が (5, 4, 3, 2, 1, 0) | 50 |
| SUS が 80、5 行の最大値が全て $\theta_r$ | pass が真 |
| SUS が 77.5 | pass が偽 |
| 1 行の測定がない | pass が偽、その行に「測定なし」 |
| 1 行の最大値が $\theta_r + 0.01$ | pass が偽 |
| sus がない試験の GET /api/trial/{id} | `{"answered": false}` |
| `?mode=poll` で起動した表示の遅延時間 | メインエージェントが、組み込みのブラウザーで、表示の遅延時間とエラーの通知の区間が timings に記録されることを確認する |

## 条件 6：前の版との比較

| 入力 | 期待する結果 |
|---|---|
| 版 0 の試験（課題 1、2、6、7）と、版 1 の試験。版 1 の平均の所要時間が長く、SA が低く、エラーの数が同じ | worse が $\{\bar t, \mathrm{SA}\}$。trials の worse の列に同じ値 |
| 版 0 の試験がない版 1 の試験 | worse が null |
| 課題 3、4、5 の値 | worse の計算に入らない（$\mathcal{T}' = \{1, 2, 6, 7\}$） |

メインエージェントは、組み込みのブラウザーで「試験」のタブの結果の表を参照し、$\mathrm{worse}(G_v)$ がページに表示されることを確認する。

## 条件 1 の η と、サーバープッシュの試験

この節の試験は、条件 1 の $\eta$ の記録と、[design-records.md](design-records.md) の SSE を確認する。

| 入力 | 期待する結果 |
|---|---|
| `store.insert` を 1 回、`store.many` で 3 個の文を 1 回 | $\nu$ がそれぞれ 1 増える。`store.rows` では増えない |
| agents の行の追加と、同じ値への state の UPDATE | $\eta$ は 1 行（$\bot$→作業中） |
| `store.run` の生の UPDATE で state を変える | $\eta$ が 1 行増える |
| `store.cause("e1", "a1")` の中の UPDATE と、外の UPDATE | 中の UPDATE の event は e1、actor は a1 である。外の UPDATE の event は system、actor は管理システムである |
| GET /api/events を開き、最初の 4 行を参照する | `retry: 1000`、`id: ν`、`event: state`、JSON として参照できる `data:` の行 |
| 接続の後に `store.insert` を 1 回 | 1 秒以内に、id が大きい次のイベントを受信する |

## 管理 GUI の JavaScript の試験

この節の内容は、[design-tests-javascript.md](design-tests-javascript.md) にある。

## 既にある試験

既にある試験が同じ結果を返すことは、フェーズ 3 と同じ手順で確認する。

1. 変更の前に、src/WASo-JP-harness と src/WAISO-harness で `py -3.12 -m unittest discover tests -v` を実行し、試験ごとの結果を .work/waiso-auth/code-design/society-tests-before.txt に記載する。
2. 変更の後に、同じコマンドの結果を society-tests-after.txt に記載する。
3. 既にある試験の行を比べる。全ての行が同じなら、合格基準を満たす。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-28 | 最初の版 |
| 2026-11-29 | WAISO-Auth の決定 74 に従い、「管理 GUI の JavaScript の試験」の節を追加し、範囲の節と試験のファイルの表を修正した。決定 72 に従い、条件 2 に $\Xi_{\mathrm{src}}$ の試験の行を追加した。レビューの指摘に従い、DOM と LCOV と LH の説明を追加し、api.test.js の期待する結果と、条件 2 の最初の行の file_path と、試験のサーバーの origin の文を修正した |
| 2026-11-29 | 段階 2 のコードに合わせ、Python の試験のファイルの表に、tests/README.md の test_tools.py から gui_fixture.py までの行を追加し、ない試験 test_push.py の行を除いた。「管理 GUI の JavaScript の試験」の節で、アダプターのプロジェクトのルートを gui に、試験のファイルを *.test.mjs にし、jsdom 29.1.1 で document を使用するモジュールを試験することと、fixtures/state.json の作成の方法を記載した。gui/tests/README.md の全ての試験のファイルの行を追加した。条件 2 の `ensure_command()` と `instance.state_dir` の行を修正した。略語の説明を「略語」の節に移した |
| 2026-11-30 | 構造の規則 F-1 の字数の最大値を超えたので、節「管理 GUI の JavaScript の試験」を [design-tests-javascript.md](design-tests-javascript.md) に分割した。語彙を分野の標準の用語に修正した |
