# 管理システムの起動ごとの状態とポートの定式化

## 範囲

このドキュメントは、管理システムの 1 個の起動（インスタンス）が使用する状態のディレクトリーとポートを、式で規定する。実装は src/WASo-JP-harness/society/instance.py と society/launch.py にある。

複数の WASo-JP のリポジトリーで管理システムを実行すると、全てのサーバーが既定のポート 8765 を使おうとする。このドキュメントの式で、後から起動したサーバーは空いたポートを選択し、クライアントは自分のリポジトリーのサーバーを識別する。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [formalization.md](formalization.md) | 管理システムの状態 $\Sigma$ |
| [state-machine.md](state-machine.md) | 管理システムの API |
| [guard.md](guard.md) | 管理システムのポート $P$ と、管理システムに達する経路の文字列 |

## 記号

| 記号 | 意味 |
|---|---|
| $e$ | 環境変数の写像。関数の引数で与える。省いたときは、プロセスの環境変数である |
| $\mathit{REPO}$ | リポジトリーの最上位のディレクトリー |
| $\mathrm{resolve}(d)$ | ディレクトリー $d$ の絶対パス |
| $\mathrm{free}(p)$ | 127.0.0.1 のポート $p$ への TCP（Transmission Control Protocol）の接続が失敗すること |

## 値の読み方

society/instance.py の関数は、呼ぶたびに $e$ とファイルから値を読み込む。モジュールを読み込むときには、値を決定しない。そのため、試験と hooks/hook.py は、プロセスの環境変数を書き換えずに、$e$ を引数で与えて、別の $\Sigma$ と別のポートを使用できる。

状態のディレクトリーは、次の式で決定される。$\Sigma$ のデータベースは、このディレクトリーの state.db である。

```math
\mathrm{state\_dir}(e) = \begin{cases} e(\texttt{WASO\_STATE\_DIR}) & \text{値があるとき} \\ \mathit{REPO}/\texttt{.work/society} & \text{それ以外} \end{cases}
```

クライアントが使用するポートは、次の式で決定される。

```math
\mathrm{port}(e) = \begin{cases} e(\texttt{WASO\_PORT}) & \text{値があるとき} \\ \text{ファイル } \mathrm{state\_dir}(e)/\texttt{port} \text{ の整数} & \text{ファイルの内容が数字のとき} \\ 8765 & \text{それ以外} \end{cases}
```

クライアントは、$\mathrm{base}(e) = \texttt{http://127.0.0.1:}\mathrm{port}(e)$ に要求を送信する。

## サーバーのポートの選択の方法

サーバーは、起動するときに、次の式のポートで待ち受ける（`instance.choose_port`）。

```math
\mathrm{choose\_port}(e) = \begin{cases} e(\texttt{WASO\_PORT}) & \text{値があるとき} \\ \min\{\, p \in [8765, 8865) :\ \mathrm{free}(p) \,\} & \text{それ以外} \end{cases}
```

2 行目の値は、ファイル $\mathrm{state\_dir}(e)/\texttt{port}$ に記載する。範囲に空きがなければ、サーバーは起動しない。ほかのリポジトリーのサーバーが 8765 を使用していると、新しいサーバーは次の空いたポートを選択し、自分の状態のディレクトリーの port に記載する。

## 自分のサーバーの判定

サーバーは、GET /api/identity に、次の値を JSON（JavaScript Object Notation）で返す。

```math
\mathrm{identity}(e) = \bigl(\mathrm{resolve}(\mathit{REPO}),\ \mathrm{resolve}(\mathrm{state\_dir}(e))\bigr)
```

クライアントは、次の式で、同じリポジトリーと同じ $\Sigma$ のサーバーが動いているかを判定する（`launch.alive`）。$\mathrm{resp}$ は、$\mathrm{base}(e)$ への GET /api/identity の応答である。

```math
\mathrm{alive}(e) \iff \mathrm{status}(\mathrm{resp}) = 200 \land \mathrm{body}(\mathrm{resp}) = \mathrm{identity}(e)
```

接続の失敗とエラーの応答では、$\mathrm{alive}(e)$ は偽である。前の版のサーバーは、/api/identity を有しないので、404 を返す。そのため、クライアントは、前の版のサーバーを、ほかのリポジトリーのサーバーと同じく、動いていないと判定する。

## サーバーの起動

`launch.ensure_server(w, e)` は、次の順に処理する。$w$ は待つ秒数で、既定の値は 30 である。$L$ は、ファイル $\mathrm{state\_dir}(e)/\texttt{spawn.lock}$ である。

1. $\mathrm{alive}(e)$ が真なら、真を返す。
2. $L$ があり、$t - \mathrm{mtime}(L) > w$ なら、$L$ を削除する。$t$ は今の時刻である。
3. $L$ を排他的に作成する（`os.O_CREAT | os.O_EXCL`）。作成できたことを $\mathrm{owner}$ とする。
4. $\mathrm{owner} \land \lnot\mathrm{alive}(e)$ なら、`launch.spawn` でサーバーを起動する。起動したプロセスには、$e$ の写しを環境変数として与える。
5. 0.5 秒ごとに $\mathrm{alive}(e)$ を計算する。真になったときの値は真、$w$ 秒の間に真にならなかったときの値は偽である。
6. $\mathrm{owner}$ なら、$L$ を削除する。手順 5 の値を返す。

同時に動く複数のフックのうち、$L$ を作成できた 1 個だけがサーバーを起動する。ほかのフックは、手順 5 で待つ。手順 2 は、起動の途中で落ちたプロセスが作成した $L$ を削除する。

`server.serve` は、引数 state_path がないとき、$\mathrm{alive}(e)$ が真なら、サーバーを起動せずに終了する。$e$ は、サーバーのプロセスの環境変数である。

## サーバーの再起動

管理システムのプロセスは、コード（src/WASo-JP-harness と、管理システムが読み込むプラグイン）とデータの表（src/WASo-JP-harness/data/prohibited.tsv など）を、起動のときに読み込む。変更を反映するには、プロセスを終了し、新しいプロセスを起動する。$o$ は、ツール `waso_restart(reason)` で終了を要求する（society/tools.py の `t_restart`）。

1. 呼出しの主体が $o$ でなければ、ツールの誤りを返す。reason が空でも、ツールの誤りを返す。起動したエディターの job（状態が launched）があるときも、ツールの誤りを返す。終了すると、エディターの判定の送信が打ち切られ、job が launched のまま残るためである。2026-11-30 に、この打ち切りでレビュー 361 の回が停止した。
2. 遷移の記録に、事象 `server_restart` と reason を記載する。
3. 応答を返し、$d = 1$ 秒の後に、Σ の接続を閉じてプロセスを終了する。$d$ は、応答の送信を終了で打ち切らないための時間である。
4. 次のフックか MCP のツールの呼出しで、`ensure_server` が新しいプロセスを起動する（節「サーバーの起動」）。

ユーザーは、2026-11-30 に、人間がプロセスを停止する手順の代わりに、$o$ が終了できるツールを作成することを提案した。

## 表示するセッション

管理 GUI は、ページの URL の `?session=` の値を、全ての要求に添える（gui/modules/api.js の `withSession`）。サーバーは、その値のセッションを表示と人間の操作に使用する（server.py の `chosen_session`）。値がないか、Σ にないセッションのときは、開始が最も新しいセッションを使用する。

```math
\mathrm{shown}(q) = \begin{cases} q(\texttt{session}) & q(\texttt{session}) \in \mathrm{sessions} \\ \arg\max_{s \in \mathrm{sessions}} \mathrm{started}(s) & \text{それ以外} \end{cases}
```

2026-12-02 に、ほかのリポジトリーのエージェントが同じ Σ にセッションを作成し、管理 GUI の表示がそのセッションに入れ替わった。この式で、人間は表示するセッションを固定できる。

## 残る点

- 自分のサーバーが GET /api/identity にエラーを返すと、$\mathrm{alive}(e)$ は偽になる。このとき、`ensure_server` は 2 個目のサーバーを起動する。$e(\texttt{WASO\_PORT})$ に値がなければ、2 個目は、1 個目が使用するポートを避けて別のポートを選択し、ファイル port を書き換える。2 個のサーバーは、同じ $\Sigma$ のデータベースを開く。$e(\texttt{WASO\_PORT})$ に値があれば、2 個目は同じポートでソケットを開けず、起動しない（`server.Server` の `allow_reuse_address` は偽である）。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-29 | 最初の版。状態のディレクトリー、ポートの読み方と選択の方法、自分のサーバーの判定を規定した |
| 2026-11-29 | 段階 2 のコード（society/launch.py の `alive` と `ensure_server`、server.py の `serve`）に合わせ、$\mathrm{alive}(e)$ の式からエラーの応答の項を除いた。「サーバーの起動」の節を追加し、spawn.lock と、`serve` が、同じ $\Sigma$ のサーバーが動いていれば起動しないことを記載した。残る点を、新しい式に合わせて改訂した |
| 2026-11-30 | 節「サーバーの再起動」を追加した（`waso_restart`） |
| 2026-11-30 | 起動したエディターの job があるときに、`waso_restart` が再起動を拒否する条件を追加した |
