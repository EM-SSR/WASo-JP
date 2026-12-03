# Docs、MG、Math の計画：ハーネスのコードと、管理システムと管理 GUI のフェーズ

## 範囲

このファイルは、[bootstrap-docs-management-math.md](bootstrap-docs-management-math.md) の計画のうち、メインエージェントがコードを記載する 2 個のフェーズを規定する。

- フェーズ 3：ハーネスのコード
- フェーズ 4：管理システムと管理 GUI

フェーズの順序と、ほかのフェーズは、bootstrap-docs-management-math.md にある。計画の値は、[bootstrap-docs-management-math-schedule.md](bootstrap-docs-management-math-schedule.md) にある。

決定 64 で、和訳の作業 t7 の最頻の値は 30 時間から 4 時間になった。そのため、このファイルの作業 t8、t9、t10、t11 は、クリティカルパスに入る（schedule.md「CPM の結果」）。t8 から t11 の総余裕は 0 なので、この 4 個の作業の遅延は、そのまま終了の時刻の遅延になる。

このファイルで使用する略語は、次のとおりである。ほかの略語は、[generalization-docs-management-math.md](generalization-docs-management-math.md) の略語の表にある。

| 略語 | 元の用語 |
|---|---|
| TPL | タスクの計画（management/formalization.md の成果物の記号）。管理システムが出力する JSON のファイル |
| SSE | Server-Sent Events |
| SUS | System Usability Scale。10 項目の質問紙で、ユーザビリティーを 0〜100 の得点にする |
| API | Application Programming Interface |
| D-2 | docs/organize/rules.md の規則の番号。ディレクトリーの直下に置く要素の数を規定する規則 |
| D-5 | docs/organize/rules.md の規則の番号。ファイルとディレクトリーの名前を、内容を表す語を先頭に置くことを規定する規則 |
| ECSS | European Cooperation for Space Standardization。欧州の宇宙分野の規格を規定する団体 |

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [../formalization/tree.md](../formalization/tree.md) | 読み込みの順序、型の条件、ほかのファイルへの変更 |
| [../management/formalization.md](../management/formalization.md)、[../management/checks.md](../management/checks.md) | タスクの 4 個の記録、TPL、$\mathrm{accept}(\mathcal{P})$ |
| [../../society/state-machine.md](../../society/state-machine.md) | 状態と遷移、記録の表、API |
| [../../society/guard.md](../../society/guard.md) | 形 A と形 B のアクセス制御 |
| [../formalization/gui-operations.md](../formalization/gui-operations.md) | 3 個の操作の事前条件と遷移 |
| [../formalization/gui-usability.md](../formalization/gui-usability.md)、[../formalization/gui-visualization.md](../formalization/gui-visualization.md) | 合格基準と試験、SSE、完全情報の可視化 |
| [docs/organize/rules.md](../../organize/rules.md) | D-2、D-5 |
| [bootstrap-docs-management-math.md](bootstrap-docs-management-math.md) | フェーズの順序、部分と書き手、リスク |
| [bootstrap-docs-management-math-schedule.md](bootstrap-docs-management-math-schedule.md) | 作業 t8〜t11 の所要時間、日程、資源と予算 |
| [generalization-docs-management-math.md](generalization-docs-management-math.md) | 略語の表 |
| [../formalization/review.md](../formalization/review.md) | しきい値と記録による判定の 4 値 |
| [docs/waiso/translation.md](../../waiso/translation.md) | terms-{規格}.json のパスの記述 |
| [../survey/operator-gui.md](../survey/operator-gui.md) | NUREG-0700 の要求と表 2.4、SUS の基準 |
| ISO/IEC/IEEE 15289（[docs/sources/standards/process/](../../sources/standards/process/README.md)） | 成果物の型 |
| ECSS-E-ST-40C Rev.1（[docs/sources/standards/process/](../../sources/standards/process/README.md)） | テーラリングの手続（4.4 と附属書 S.1） |

## ハーネスのコード（フェーズ 3）

| フェーズ | 作成するもの | 置くディレクトリー | 合格基準 |
|---|---|---|---|
| 3 | 書き手：メインエージェント。<br>次の五つを作成する。<br>・パッケージ waiso_for_docs、waiso_for_management、waiso_for_math：$\Pi_d$ と、Docs の 10 個、MG の 13 個、Math の 8 個の検査。init で register を呼ぶ<br>・society/plugins.py の HARNESSES：tree.md「読み込みの順序」の 11 個の列<br>・型の条件：$d_{\mathrm{type}}(\delta)$、$\mathrm{ok}(d, \delta)$。pcb、cad、design、software の親を auth から docs に変える（決定 53）。Math の親は software である（決定 54）<br>・タスクの 4 個の記録（決定 56）：task_edges、task_estimates、task_resources、task_budgets。TPL の出力と、未着手から作業中に移る条件<br>・WAISO-harness の gui/ の画面：$\mathrm{stmt}^{*}$ の承認（決定 59）、テーラリングの表の値 $x(\delta, k)$ の変更（決定 55）、TPL の所見<br>テーラリングは、規格の要求ごとに、プロジェクトで適用するかどうかを表に記載する ECSS の手続である。定義は、[management/formalization.md](../management/formalization.md)「テーラリング」にある<br>次の「ログの出力先」も、このフェーズで変える | src/WAISO-harness/、src/WASo-JP-harness/society/、src/WAISO-harness/tests | 次の九つが全て成り立つ。<br>・31 個の検査のそれぞれで、違反を追加した例で $z$ が違反になり、違反のない例で $z$ が合格になる<br>・$\Theta^{\varnothing}_d$ の規則で、$z_q$ が review.md「しきい値と記録による判定」の 4 値を、それぞれの条件の例で返す<br>・HARNESSES の列が、tree.md「読み込みの順序」の、11 個の部分を列挙した 1 本の列に一致する。部分の間で $\mathrm{TOOLS}$ が互いに素である<br>・Math の Lean のソースを審査すると、$Q(\delta)$ が SW と Docs の規則を含む<br>・MG の qmd を審査すると、$\mathrm{type}(\delta)$ が 15289 の型を含む<br>・TPL は、$E_{\mathcal{P}}$ が非巡回のときだけ、読み込むと記録に入る。$\lnot\mathrm{accept}(\mathcal{P}_{\mathrm{micro}})$ か、先行のタスクが完了でないとき、作業中への遷移が拒否される<br>・$\mathrm{stmt}(t)$ が変わると、$H(\mathrm{stmt}(t)) \ne h^{*}(t)$ になり、$\mathrm{accept}(t)$ が偽になる<br>・ログの出力先の合格基準が成り立つ<br>・既にある試験（test_review.py、test_software.py、test_design.py と、neuralware の試験）が、同じ結果を返す |

### ログの出力先

D-2 は、1 個のディレクトリーの直下の要素を 32 個までにする。2026-11-28 に計数した直下の要素の数は、次のとおりである。

| ディレクトリー | 要素の数 | 記載するもの |
|---|---:|---|
| docs/waiso/log/reviews | 167 | review-{ID}.json（society/censor.py の出力） |
| docs/waiso/log/terms | 78 | terms-{規格}.json（translation.md の例外） |
| docs/waiso-auth/log/reviews | 71 | review-{ID}.json |

レビューの記録は、ID の範囲のディレクトリーに追加する。用語の記録は、規格の群のディレクトリーに追加する。$g(s)$ は、規格 $s$ の standards.tsv の group の値である。

```math
\mathrm{path}_{\mathrm{rev}}(i) = \mathit{log}\,/\,\mathrm{range}(i)\,/\,\texttt{review-}i\texttt{.json}, \qquad
\mathrm{range}(i) = \texttt{reviews-}\Bigl(32\Bigl\lfloor \frac{i - 1}{32} \Bigr\rfloor + 1\Bigr) \texttt{-} \Bigl(32\Bigl\lfloor \frac{i - 1}{32} \Bigr\rfloor + 32\Bigr)
```

```math
\mathrm{path}_{\mathrm{term}}(s) = \texttt{docs/waiso/log/terms/}\,g(s)\,/\,\texttt{terms-}s\texttt{.json}
```

範囲のディレクトリーの名前は、規則 D-5 に合わせて、内容を表す語 reviews を先頭に置く。例えば、$\mathrm{range}(1)$ は reviews-1-32 で、$\mathrm{range}(33)$ は reviews-33-64 である。名前は、society/censor.py の関数 log_range(i) が作成する。

ID の最大値を $I$ とすると、親のディレクトリーの直下の要素は、範囲のディレクトリーの $\lceil I / 32 \rceil$ 個と、README.md の 1 個である。そのため、$\lceil I / 32 \rceil + 1 \le 32 \iff I \le 992$ の間、親のディレクトリーの要素の数は 32 以下である。既にある記録は、メインエージェントが新しいパスに移す。パスの記述は、次の 3 本のファイルにある。

- docs/waiso/translation.md：terms-{規格}.json のパス
- docs/waiso/log/README.md：reviews/ の記録のパス
- docs/waiso-auth/log/reviews/README.md：記録のパス

メインエージェントが t8 でパスを変えた後に、フェーズ 1 の作業 t3 のライターが、この記述を修正する。この順序は、schedule.md の辺 $(t_8, t_3)$ である。

合格基準は、次の三つである。

- docs/ の下の全ての log/ のディレクトリーで、直下の要素の数が 32 以下である
- 移す前と後で、review-{ID}.json と terms-{規格}.json の SHA-256 の多重集合が一致する
- 新しいレビューの記録が $\mathrm{path}_{\mathrm{rev}}(i)$ に書かれる

## 管理システムと管理 GUI（フェーズ 4）

| フェーズ | 作成するもの | 置くディレクトリー | 合格基準 |
|---|---|---|---|
| 4 | 書き手：メインエージェント。<br>次の五つを作成する。<br>・3 個の操作（決定 61）：エージェントの停止、根拠の説明の要求、変更の取消し（ロールバック）。根拠の説明の回答は検閲を通る<br>・サーバープッシュ（決定 62）：GET /api/events の SSE と、`EventSource` の受信<br>・アクセス制御：guard.md の形 A と形 B。形 A には、guard.md「形 A で拒否しないツールの呼出し」の集合 $\Xi$ を追加する。$\Xi$ は、次の 2 種類の呼出しを含む。<br>　・ライターの停止中に、メインエージェントが管理システムのサーバーを再起動する呼出し<br>　・メインエージェントが、組み込みのブラウザーで管理 GUI の動作を検証する呼出し<br>・試験（決定 63）：試験の画面と、trials、trial_tasks、timings の記録<br>・完全情報の可視化：gui-visualization.md「追加する表示」の 5 個の表示 | src/WASo-JP-harness/society/、src/WASo-JP-harness/gui/、src/WASo-JP-harness/tests | 次の六つが全て成り立つ。<br>・3 個の操作のそれぞれで、事前条件が偽なら 400 と理由が返る。真なら state-machine.md の遷移が起き、遷移ごとに $\eta$ が $\mathcal{H}$ に入る。`dry_run` では $\Sigma$ が変わらない<br>・形 A：$\Lambda$ の全ての要素と $\mathcal{T}_{\mathrm{ui}}$ の全てのツールについて、それを含むツールの呼出しが、呼んだエージェントによらず拒否される。$\Xi$ の呼出しは拒否されない<br>・形 B：$\mathcal{A}_h$ への要求が、$\kappa_h$ のクッキーを有しないか、Origin が $O$ と違うとき、403 が返り、`human_api_refused` が記録される。使用済みのワンタイムトークン $\tau$ を POST /api/pair で送信すると、403 が返り、events に `pair_refused` が記録される<br>・$\Sigma_{\mathrm{test}}$ の全ての対象 $\omega$ で、$\mathrm{steps}(\omega) \le 2$ である（$\mathrm{full}(G)$）<br>・$\mathrm{pass}(G_v)$ が真である。$\mathrm{SUS}_h(G_v) \ge 80$ で、NUREG-0700 の表 2.4 の全ての行で $\max_j t_{r,j} \le \theta_r$ である（決定 63）<br>・$\mathrm{worse}(G_v)$ が記録され、試験の画面に出る |

## 日程

フェーズ 3 と 4 の作業は、[bootstrap-docs-management-math-schedule.md](bootstrap-docs-management-math-schedule.md) の作業 t8〜t11 である。所要時間と日程は、同じファイルの「所要時間の三点見積り」と「CPM の結果」にある。

## 資源

作業 t8〜t11 の資源の量と予算は、[bootstrap-docs-management-math-schedule.md](bootstrap-docs-management-math-schedule.md)「資源の量と予算」にある。

## 責任

フェーズ 3 と 4 のコードは、メインエージェントが記載する。管理 GUI の試験（作業 t11）は、人間が行う。書き手の分担の方法は、[bootstrap-docs-management-math.md](bootstrap-docs-management-math.md)「部分と書き手」にある。

## リスク

計画のリスクは、[bootstrap-docs-management-math.md](bootstrap-docs-management-math.md)「リスク」にある。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-28 | 最初の版 |
| 2026-11-28 | 決定 64〜66 による改訂。範囲の節に、作業 t8〜t11 がクリティカルパスに入ったことを記載した。フェーズ 3、4 の成果物と合格基準は変えていない。レビューの指摘に従い、ログの出力先の節で、3 本のファイルの一覧を、一覧を指す文の直後に移した。範囲の節と略語の表の文を修正した |
| 2026-11-28 | 決定 69 に従い、フェーズ 3 の管理 GUI の画面で、$x(\delta, k)$ の呼び名を ECSS の用語テーラリング（tailoring）を使用した「テーラリングの表の値」にした。レビューの指摘に従い、テーラリングの定義をフェーズ 3 の作成するものの列の後の文に分割した。日程、資源、責任、リスクの節を追加した |
| 2026-11-29 | 規則 D-5 に合わせて、ログの出力先の式 $\mathrm{range}(i)$ の値を reviews-1-32 の形にし、例を追加した。レビューの指摘に従い、TPL の合格基準の文の主語を修正し、略語の表に ECSS を追加した。参照するドキュメントの表に、本文が引く 5 本のドキュメントと、NUREG-0700、ECSS、ISO/IEC/IEEE 15289 の資料を追加した。略語の表と参照の表に D-5 を追加した |
