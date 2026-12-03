# 形 A で拒否しないツールの呼出しの定式化

## 範囲

このドキュメントは、[guard.md](guard.md) の形 A（PreToolUse によるツールの呼出しの拒否）で拒否しない呼出しの集合 $\Xi$ を、式で規定する。$\Xi$ は、次の 3 個の集合の和である。

- $\Xi_{\mathrm{ens}}$：ライターの停止中に、メインエージェント $o$ が管理システムのサーバーを起動するコマンド
- $\Xi_{\mathrm{pane}}$：$o$ が、組み込みのブラウザーで管理 GUI（Graphical User Interface）の動作を検証する呼出し
- $\Xi_{\mathrm{src}}$：$o$ が、src/WASo-JP-harness/ の下のファイルを記載する呼出し（WAISO-Auth の決定 72）

結論は、次のとおりである。

- $\Xi$ の呼出しは、人間だけが起こせるイベント $E_h$ を起こさない。
- $\Xi_{\mathrm{src}}$ で記載したスクリプトを、$\Lambda$ の文字列を含まないコマンドで実行する呼出しは、形 A を通る。この呼出しは、guard.md の $\mathrm{Miss}_{\mathrm{A}}$ に入る。

このドキュメントは、guard.md が F-1 の字数の最大値を超えたので、guard.md の節「形 A で拒否しないツールの呼出し」から分割した。記号は、guard.md「記号」による。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [guard.md](guard.md) | 形 A と形 B、$\Lambda$、$\mathrm{str}(u)$、$\mathrm{norm}$、認可の式、$\mathrm{Miss}_{\mathrm{A}}$ と $\mathrm{Miss}_{\mathrm{B}}$ |
| [design-guard.md](design-guard.md) | `guard.exempt` と、$c_{\mathrm{ens}}$ の文字列 |
| [gui-usability.md](../waiso-auth/formalization/gui-usability.md) | 管理 GUI の試験の「測定の手順」 |
| [WAISO-Auth の決定 72](../waiso-auth/decisions/bootstrap-docs-management-math.md) | $\Xi_{\mathrm{src}}$ を加える決定 |

## 形 A が拒否する o の呼出し

guard.md の $\mathrm{deny}_{h}^{\mathrm{A}}$ は、$o$ の次の 3 種類の呼出しも拒否する。

- （a）ライターの停止中に、$o$ が管理システムのサーバーを再起動する呼出し。コマンドに `import society` か `-m society` が入るので、$\Lambda_{\mathrm{run}}$ に該当する
- （b）$o$ が、組み込みのブラウザーで管理 GUI の動作を検証する呼出し。URL に `127.0.0.1:`$P$ が入るので、$\Lambda_{\mathrm{addr}}$ に該当する
- （c）$o$ が、ハーネスの society のモジュールと試験の .py のファイルを、Edit か Write で記載する呼出し。記載する内容に `from society` か `import society` が入るので、$\Lambda_{\mathrm{run}}$ に該当する

## 集合 Ξ

### Ξ_ens と Ξ_pane

$c_{\mathrm{ens}}$ は、society/launch.py の `ensure_server` を呼ぶコマンドの文字列で、society/ の定数に記載する。$\mathrm{role}(b)$ は、エージェント $b$ の役割である。$\mathcal{T}_{\mathrm{pane}}$ は、名前が `mcp__Claude_Browser__` を先頭に有するツールの集合である。$j_{\mathrm{pane}}$ は、その中のページで JavaScript を実行するツール `mcp__Claude_Browser__javascript_tool` である。

```math
\Xi = \Xi_{\mathrm{ens}} \cup \Xi_{\mathrm{pane}} \cup \Xi_{\mathrm{src}}, \qquad
\Xi_{\mathrm{pane}} = \{\, u :\ \mathrm{ag}(u) = o \ \land\ \mathrm{tool}(u) \in \mathcal{T}_{\mathrm{pane}} \setminus \{j_{\mathrm{pane}}\} \,\}
```

```math
\Xi_{\mathrm{ens}} = \{\, u :\ \mathrm{ag}(u) = o \ \land\ \mathrm{tool}(u) \in \{\text{Bash},\ \text{PowerShell}\} \ \land\ \mathrm{in}(u).\mathit{command} = c_{\mathrm{ens}} \ \land\ \exists b \in A_{\mathrm{sub}} :\ \mathrm{role}(b) = \text{ライター} \land \mathrm{state}(b) = \text{停止} \,\}
```

### Ξ_src

$\Xi_{\mathrm{src}}$ は、WAISO-Auth の決定 72 で加えた集合である。式の記号は、次のとおりである。

| 記号 | 意味 |
|---|---|
| $\mathcal{T}_{\mathrm{file}}$ | ファイルを記載するツールの集合 {Edit、Write、NotebookEdit} |
| $\mathrm{path}(u)$ | 記載するファイルのパス。Edit と Write では $\mathrm{in}(u).\mathit{file\_path}$、NotebookEdit では $\mathrm{in}(u).\mathit{notebook\_path}$ である |
| $\mathrm{real}(p)$ | $p$ の絶対パス。相対パスはセッションの作業ディレクトリーから解決し、「.」と「..」を除き、シンボリックリンクをたどる（Python の `os.path.realpath`） |
| $R_{\mathrm{src}}$ | $\mathrm{norm}(\mathrm{real}(\mathit{HARNESS}))$ の後に / を付けた文字列。$\mathit{HARNESS}$ は society の定数で、src/WASo-JP-harness の絶対パスである |
| $D_\Sigma$ | $\Sigma$ のファイルを置くディレクトリーの集合。society の定数 $\mathit{STATE\_DIR}$ と、リポジトリーのルートの .work/ports の 2 個について、$\mathrm{norm}(\mathrm{real}(\cdot))$ の後に / を付けた文字列である |
| $x \preceq y$ | 文字列 $x$ が文字列 $y$ の接頭辞である |

```math
\Xi_{\mathrm{src}} = \{\, u :\ \mathrm{ag}(u) = o \ \land\ \mathrm{tool}(u) \in \mathcal{T}_{\mathrm{file}} \ \land\ R_{\mathrm{src}} \preceq \mathrm{norm}(\mathrm{real}(\mathrm{path}(u))) \ \land\ \forall d \in D_\Sigma :\ d \not\preceq \mathrm{norm}(\mathrm{real}(\mathrm{path}(u))) \,\}
```

$\mathrm{norm}$ は小文字にするので、$R_{\mathrm{src}}$ の末尾は `src/waso-jp-harness/` になる。例えば、`D:\work\WASo-JP\src\WASo-JP-harness\society\guard.py` と `d:/work/waso-jp/src/waso-jp-harness/society/guard.py` は、どちらも $R_{\mathrm{src}}$ の下を指す。`src/WASo-JP-harness/../../.work/society/state.db` は、$\mathrm{real}$ で「..」を除くと $R_{\mathrm{src}}$ の下を指さないので、$\Xi_{\mathrm{src}}$ に入らない。

$\mathit{STATE\_DIR}$ は、環境変数 `WASO_STATE_DIR` で、src/WASo-JP-harness の下のディレクトリーにもできる。$D_\Sigma$ の項は、この場合の $\Sigma$ のファイルを $\Xi_{\mathrm{src}}$ から除く。サブエージェントの呼出しは、$\mathrm{ag}(u) = o$ の項で $\Xi_{\mathrm{src}}$ から除かれる。

## Ξ を追加した後の判定

$j_{\mathrm{pane}}$ の呼出しは、呼んだエージェントによらず拒否する。

```math
\mathrm{deny}_{h}^{\mathrm{A}}(u) \iff u \notin \Xi \ \land\ \Bigl(\mathrm{tool}(u) \in \mathcal{T}_{\mathrm{ui}} \cup \{j_{\mathrm{pane}}\} \ \lor\ \exists \lambda \in \Lambda :\ \lambda \sqsubseteq \mathrm{norm}(\mathrm{str}(u))\Bigr)
```

## Ξ の呼出しと認可の式

$\Xi$ を追加しても、$\Xi$ の呼出しは $E_h$ を起こさない。つまり、guard.md の認可の式 $\forall u :\ \mathrm{ag}(u) \in A \implies \neg\,\mathrm{causes}(u,\ E_h)$ は、$u \in \Xi$ の呼出しについて成り立つ。$\Xi$ の呼出しが $E_h$ を起こさない理由は、次のとおりである。理由の中の経路 1〜3 は、guard.md「認可の式」で、$E_h$ が $\Sigma$ に入る経路の番号である。

- $c_{\mathrm{ens}}$ は、サーバーを起動する。$c_{\mathrm{ens}}$ は、$\mathcal{A}_h$、/hook、/mcp に要求を送らない
- 組み込みのブラウザーは、$\kappa_h$ のクッキーを有しない。$\tau$ を開くのは人間の既定のブラウザーで、$\tau$ は 1 回で使用済みになる。そのため、$\Xi_{\mathrm{pane}}$ の呼出しが送信する $\mathcal{A}_h$ への要求は、形 B が 403 で拒否する
- /hook と /mcp は、POST の要求を処理する。$\Xi_{\mathrm{pane}}$ は $j_{\mathrm{pane}}$ を含まないので、ページに任意の POST を送らせる呼出しはない
- $\Xi_{\mathrm{src}}$ のツールは、ファイルを記載する。ファイルを記載するツールは、HTTP（Hypertext Transfer Protocol）の要求を送らないので、$\mathcal{A}_h$、/hook、/mcp に要求を送らない。これで、経路 1 と 2 は起きない
- $\Xi_{\mathrm{src}}$ の呼出しが記載するファイルは、$\mathrm{real}$ で解決したパスが $D_\Sigma$ の外にある。そのため、$\Xi_{\mathrm{src}}$ の呼出しは $\Sigma$ のファイルに記載しない。これで、経路 3 は起きない
- $\Xi_{\mathrm{src}}$ の呼出しは、記載した内容を実行しない。記載したスクリプトを実行するには、別のツールの呼出し $u'$（Bash など）が必要である。$u'$ が $\Xi$ に入るのは、$u'$ のコマンドが $c_{\mathrm{ens}}$ と同じときである。ほかの $u'$ は、$\mathrm{deny}_{h}^{\mathrm{A}}$ の判定を受ける。$u'$ のコマンドに `-m society`、`import society`、`hooks/hook.py` が入るときは、$\Lambda_{\mathrm{run}}$ で拒否する

## 記載したスクリプトを実行する呼出し

$u'$ が、記載したスクリプトをパスで実行するコマンドのときは、$u'$ は形 A を通る。例えば、`py src/WASo-JP-harness/x.py` と、試験のコマンド `py -3.12 -m unittest discover tests -v` は、$\Lambda$ の文字列を含まない。$o$ が $\Xi_{\mathrm{src}}$ で、$\lambda$ をそのまま記載したスクリプトを置き、このようなコマンドで実行すると、形 A はその $u'$ を拒否できない。この $u'$ は、guard.md の $\mathrm{Miss}_{\mathrm{A}}$ の 4 種類目の呼出しである。

このスクリプトが送信する $\mathcal{A}_h$ への要求は、$\kappa_h$ を有しないので、形 B が拒否する。このスクリプトが /hook か /mcp を呼ぶか、$\Sigma$ のファイルに記載するときは、$u' \in \mathrm{Miss}_{\mathrm{A}} \cap \mathrm{Miss}_{\mathrm{B}}$ である。

$\Xi_{\mathrm{src}}$ を追加する前も、$o$ は、経路の文字列を実行のときに構築するスクリプトを記載して動かせた。そのため、$\Xi_{\mathrm{src}}$ は、$\mathrm{Miss}_{\mathrm{A}} \cap \mathrm{Miss}_{\mathrm{B}}$ で起こせる結果の種類を増やさない。$\Xi_{\mathrm{src}}$ で変わるのは、スクリプトの中で経路の文字列を構築する必要がなくなる点である。

## 組み込みのブラウザーで検証できるもの

（b）で検証できるのは、次の三つである。

- 表示
- 表示の遅延時間
- 拒否のエラーの通知

人間の操作の結果は、管理 GUI の試験の課題 2〜7 で人間が確認する（[gui-usability.md](../waiso-auth/formalization/gui-usability.md)「測定の手順」）。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-29 | 最初の版。guard.md の節「形 A で拒否しないツールの呼出し」の $\Xi_{\mathrm{ens}}$、$\Xi_{\mathrm{pane}}$、判定の式、理由を移した。WAISO-Auth の決定 72 の $\Xi_{\mathrm{src}}$ を追加した。レビューの指摘に従い、理由の節の経路の番号の説明と、$u'$ が $\Xi$ に入る条件の文を修正した |
