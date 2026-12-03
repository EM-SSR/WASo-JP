# 管理システムと管理 GUI の設計（フェーズ 4）

## 範囲

このファイルは、[bootstrap-docs-management-math-code.md](../waiso-auth/profiles/bootstrap-docs-management-math-code.md)（以下、code.md）のフェーズ 4 の設計の全体を規定する。フェーズ 4 は、管理システムと管理 GUI に、次の五つを追加する。

- 3 個の操作（WAISO-Auth の決定 61）
- サーバープッシュ（決定 62）
- アクセス制御（[guard.md](guard.md) の形 A と形 B）
- 管理 GUI の試験（決定 63）
- 完全情報の可視化

読み手は、コードを記載するメインエージェントと、設計を承認する人間である。フェーズ 4 のコードは、waiso-for-software の手順で作成する SW（ソフトウェア）のプロジェクトである。このファイルと次の表の 6 本のファイルは、そのプロジェクトの SDD（Software Design Document、ソフトウェア設計ドキュメント）である。1 ファイルに一つの主題を記載するため、設計を 7 本のファイルに分割した。

| ファイル | 主題 |
|---|---|
| このファイル | SW のプロジェクトの全体。モジュールの構成、SW の工程の表の成果物、重要度の分類の記録、承認する点 |
| [design-records.md](design-records.md) | 記録の表、遷移の記録、書き込みの回数、サーバープッシュ |
| [design-operations.md](design-operations.md) | 3 個の操作の関数と API |
| [design-guard.md](design-guard.md) | 形 A と形 B の関数と、呼び出す順序 |
| [design-gui.md](design-gui.md) | 管理 GUI のモジュール。管理システムから SSE で状態を受け取る処理、gui-visualization.md の 5 個の表示、3 個の操作のページ |
| [design-trial.md](design-trial.md) | 管理 GUI の試験の記録、API、試験のページ、人間の手順 |
| [design-tests.md](design-tests.md) | 合格基準の 6 個の条件ごとの試験 |

記号は、次のドキュメントによる。

- [state-machine.md](state-machine.md)
- guard.md
- WAISO-Auth の gui-operations.md、gui-usability.md、gui-visualization.md

ツールの動作について確認していない主張には、文の後に「（仮説）」を付ける。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [code.md](../waiso-auth/profiles/bootstrap-docs-management-math-code.md) | フェーズ 4 の作成するものと合格基準 |
| [state-machine.md](state-machine.md) | 状態と遷移、記録の表、API |
| [guard.md](guard.md) | 形 A と形 B、集合 $\Xi$ |
| [gui-operations.md](../waiso-auth/formalization/gui-operations.md) | 3 個の操作の事前条件と遷移 |
| [gui-usability.md](../waiso-auth/formalization/gui-usability.md) | 合格基準、試験の手順、サーバープッシュの手順 |
| [gui-visualization.md](../waiso-auth/formalization/gui-visualization.md) | $\mathrm{full}(G)$ と、追加する 5 個の表示 |
| [software/process.md](../waiso-auth/software/process.md)、[software/criticality-record.md](../waiso-auth/software/criticality-record.md) | SW の工程の表と、重要度の分類の記録の欄 |
| [docs/organize/rules.md](../organize/rules.md) | 規則 D-2 |
| [bootstrap-docs-management-math-design.md](../waiso-auth/profiles/bootstrap-docs-management-math-design.md) | フェーズ 3 の設計。SW の成果物の表の書き方 |

## 略語

| 略語 | 元の用語 |
|---|---|
| GUI | Graphical User Interface |
| HTTP | Hypertext Transfer Protocol |
| SW | ソフトウェア（Software）。WAISO-Auth のプロファイル waiso-for-software の分野の記号 |
| SDD | ソフトウェア設計ドキュメント（Software Design Document） |
| SSE | Server-Sent Events |
| API | Application Programming Interface |
| JSON | JavaScript Object Notation |
| MCP | Model Context Protocol |
| JUnit XML | 試験の結果を XML（Extensible Markup Language）で記載する形式 |
| SQL | Structured Query Language |
| LCOV | lcov の tracefile の形式。網羅率をテキストの記録で有する |

## モジュールの構成

### 方針

- 新しい主題は、新しいモジュールにする。既にあるモジュールには、そのモジュールの主題の関数を追加する。
- 既にある関数は再作成しない。変える関数には、変える点だけを記載する。
- 同じ判定を 2 か所に記載しない。例えば、遷移の記録は store.py の 1 か所で記載する。
- 使用する箇所のない引数と抽象化は作成しない。

### guard.md との違い

フェーズ 4 の設計は、WAISO-Auth の決定 73 で改訂する前の guard.md「変える関数」の表と、次の 2 点で違った。決定 73 で、guard.md の表を、この設計に合わせて改訂した。

- `guard_pre`、`route_hit`、`stopped_reason` を、hooks.py から新しいモジュール guard.py に移す。`human_ok` と `pair` を、server.py から新しいモジュール human_api.py に移す。
- cancelled の対象への提出の扱いを、tools.py の `t_verdict` と `t_judgment` から、状態を確認する censor.py の `submit_verdict` と `submit_judgment` に移す。

1 点目の理由は、主題の違いである。hooks.py の主題はフックのイベントの処理で、server.py の主題は HTTP サーバーである。アクセス制御は、この二つと別の主題である。2 点目の理由は、job と反論の状態を確認する関数が censor.py にあることである。

### society/ のモジュール

| モジュール | 区分 | 主題 | 新しい関数 | 変える関数 |
|---|---|---|---|---|
| store.py | 変える | Σ の SQLite、遷移の記録、書き込みの回数 $\nu$ | `cause`、`writes`、`wait_write`、`many` | `connect`、`run`、`script` |
| schema.py | 新しい | Σ の表、遷移の記録のトリガー、統計のビューの SQL の定義 | `transition_triggers` | 定数 `SCHEMA` を store.py から移す。新しい定数は `STATS`、`STATS_VIEWS`、`JSON_COLUMNS`、`ADDED_COLUMNS`、`TRACKED`、`NOW`、`RECORD`、`VERSION_ZERO` |
| history.py | 新しい | $\mathcal{H}$ と events の読み出し | `query`、`counts` | なし |
| push.py | 新しい | GET /api/events の SSE | `stream`、`frame` | なし |
| operations.py | 新しい | エージェントの停止と、根拠の説明の要求 | `targets`、`effects`、`stop`、`ask` | なし |
| compose.py | 変える | コンテクストの版と、変更の取消し | `versions`、`revert`、`valid_version` | `create`、`edit` |
| guard.py | 新しい | 形 A | `guard_pre`、`route_hit`、`input_text`、`exempt`、`stopped_reason` | なし |
| human_api.py | 新しい | 形 B | `start`、`needs_human`、`human_ok`、`pair` | なし |
| trials.py | 新しい | 管理 GUI の試験 | `make_test_state`、`start`、`task`、`timings`、`answer`、`settle`、`count_error`、`result`、`sus`、`tlx` | なし |
| hooks.py | 変える | フックのイベント | `dispatch`、`society_checks`、`main_checks` | `handle` |
| tools.py | 変える | MCP のツール | なし | `call`、`deliver` |
| censor.py | 変える | 検閲とレビュー | なし | `submit_verdict`、`submit_judgment` |
| server.py | 変える | HTTP サーバー | `Handler.post`、`Handler.human_post`、`Handler.pair`、`Handler.refuse` | `state`、`Handler.send`、`Handler.get`、`Handler.do_POST`、`serve` |
| routes.py | 新しい | 管理 GUI の API の振り分け | `route`、`post_route`、`get_route` | 新しい定数は、POST の表 `POST`（15 行）と GET の表 `GET`（8 行）である |
| \_\_main\_\_.py | 変える | コマンド | なし | `main` |
| flow.py | 変える | テキストの状態 | なし | 定数 `CLASS` に「停止」を追加する |

関数の数は、新しい関数が 45 個、変える関数が 16 個である。hooks.py の新しい 3 個の関数は、`handle` を分割したものである。`dispatch` は、イベントを、登録したセッションの判定と、ほかの判定の順に割り当てる。`society_checks` は、形 A、改訂の校閲、チャットの監視を、ほかの判定より先に行う。`main_checks` は、メインエージェントの改訂を校閲し、チャットを監視する。定数の変更は、`SCHEMA` の移動と `CLASS` の 2 個である。hooks/ に、新しいスクリプト hooks/ensure.py を置く（design-guard.md「集合 Ξ」）。このスクリプトは、関数 `main` を 1 個持つ。

routes.py の表の 1 行は、パスの正規表現と、（セッション、正規表現の一致、本体か問合せの文字列）を受け取る関数の組である。`route(table, session, path, data)` は、パスに `re.fullmatch` で一致する最初の行の関数の値を返し、どの行にも一致しなければ None を返す。`post_route(session, path, body)` は POST の表を、`get_route(session, path, query)` は GET の表を引く。routes.py は、表の行の関数として、`context_of`、`decide`、`close_review`、`add_task`、`set_task`、`instruct`、`grant`、`edit_context` も有する。例えば、`decide` は、POST /api/decide で、確認待ちのメッセージを承認するか差し戻す。POST の表の全ての行のパスは /api/ で始まり、/api/pair と違うので、`human_api.needs_human` が真になる。そのため、POST の表の全ての行は、形 B の対象である。

society/ の直下の要素は、2026-11-29 の時点で、README.md と \_\_pycache\_\_ を含めて 28 個である。規則 D-2（[docs/organize/rules.md](../organize/rules.md)）の 32 個以下である。

### 管理 GUI のモジュール

管理 GUI のファイルの構成は、design-gui.md「ファイルの構成」にある。試験のページのファイルは、新しいディレクトリー gui/trial/ に置く。

## SW の工程の表の成果物

organize のプロジェクトは、フェーズ 3 のプロジェクト（ルートはリポジトリーのルート、モデルは waiso-software）と別にする（WAISO-Auth の決定 73）。同じルートに同じモデルのプロジェクトを 2 個置けるかは、organize の実装で確認する（仮説）。パスは、リポジトリーのルートからの相対パスである。記号と成果物の名前は、[software/process.md](../waiso-auth/software/process.md)「成果物の表」による。

| 記号 | 成果物 | 扱い | パスか、除外の理由 |
|---|---|---|---|
| SYRS | 要求仕様 | 既にある | docs/waiso-auth/requirements.md |
| SDP | 開発の計画 | 既にある | docs/waiso-auth/profiles/bootstrap-docs-management-math.md。traces は schedule.md |
| REVP | レビューの計画 | 除外 | レビューの手順と回は、SW の工程の表（software/process.md）と waso_review の手順で決定される |
| VERP | 検証の計画 | 除外 | 検証の方法は、code.md の合格基準と design-tests.md に記載した |
| ARCH | システムの構造と参照指定の表 | 既にある | docs/society/formalization.md |
| IRD | インターフェース要求ドキュメント | 除外 | 外部とのインターフェースの要求は、guard.md と state-machine.md「管理システムの API」に記載した |
| SRS | ソフトウェア要求仕様 | 既にある | code.md の「管理システムと管理 GUI（フェーズ 4）」の節。traces は state-machine.md、guard.md、gui-operations.md、gui-usability.md、gui-visualization.md |
| ICD | ソフトウェアのインターフェース管理ドキュメント | 既にある | docs/society/state-machine.md の「管理システムの API」の節 |
| SDD | ソフトウェア設計ドキュメント | 作成する | このファイル。traces は design-records.md、design-operations.md、design-guard.md、design-gui.md、design-trial.md、design-tests.md |
| SRC | ソースコード | 作成する | src/WASo-JP-harness/society。traces は hooks/ と gui/ |
| SVALP | 妥当性確認の計画 | 既にある | gui-usability.md「測定の手順」 |
| SVS | 妥当性確認の仕様 | 既にある | gui-usability.md「合格基準」と、課題の表 |
| TSTP | 単体と結合の試験計画 | 除外 | 単体と結合の試験の計画は、design-tests.md に記載した |
| TSTR | 試験の報告 | 作成する | src/WASo-JP-harness/build/sw/test.xml と、試験の報告の qmd。traces は build/sw/gui/test.xml |
| COV | 網羅率の検証の報告 | 作成する | src/WASo-JP-harness/build/sw/coverage.info と、網羅率の報告の qmd。traces は build/sw/gui/coverage.info |
| TRC | トレース行列 | 作成する | docs/society/design-trace.qmd |
| SAN | 静的解析、型の検査、複雑度、証明の結果 | 作成する | src/WASo-JP-harness/build/sw/ の lint.sarif。traces は type.sarif と complexity.sarif |
| CRIT | 重要度の分類の記録 | 作成する | src/WASo-JP-harness/criticality.qmd |
| OPS | 運用の支援の計画と、運用の試験の結果 | 作成する | 管理 GUI の試験の記録（試験の Σ の trials、trial_tasks、timings）と、試験の報告 docs/society/gui-trial.qmd |
| VERR | 検証の報告 | 作成する | docs/society/design-verification.qmd |
| ACCP | 受入れの計画 | 除外 | 受入れは、ユーザーが code.md の合格基準で行う |
| USRD | 取扱説明書 | 作成する | src/WASo-JP-harness/README.md と gui/README.md の改訂 |
| MNTP | 保守の計画 | 除外 | 保守は、organize の P-4 で要更新になった成果物を修正する手順で行う |
| DOCL | ドキュメントの一覧 | 既にある | docs/society/README.md |
| HDR | 各ドキュメントのヘッダー | 除外 | docs/society の md のファイルでは、識別番号、題名、改訂を DOCL の表に記載する |

## 重要度の分類の記録

記録の案は、.work/waiso-auth/code-design/criticality-society.qmd にある。ユーザーは、2026-11-29 に、記録の案を承認した（WAISO-Auth の決定 71）。メインエージェントが、記録を src/WASo-JP-harness/criticality.qmd に置く。

言語のアダプターは、ソースの試験と網羅率を測定するツールを実行する（[languages.md](../waiso-auth/software/languages.md)）。アダプターは、試験の結果を JUnit XML の形式に変換して記載する。網羅率は、LCOV の形式に変換して記載する。アダプターが記載するファイルを置くディレクトリーを、出力のディレクトリーと呼ぶ。出力のディレクトリーは、Python のアダプターでは src/WASo-JP-harness/build/sw/ に、JavaScript のアダプターでは src/WASo-JP-harness/build/sw/gui/ にする。アダプターの関数 `produce` は、1 個の言語の出力を 1 個のディレクトリーに記載するので、言語ごとに別のディレクトリーを使用する。components.find は、出力のディレクトリーから親へたどり、src/WASo-JP-harness で記録を検出する。

| コンポーネント | units | $c_0$ | $c$ |
|---|---|---|---|
| state | society/store.py、history.py | C | C |
| server | society/server.py、push.py、plugins.py、launch.py、\_\_init\_\_.py、\_\_main\_\_.py | C | C |
| guard | society/guard.py、human_api.py | C | C |
| society | society/ のほかの 11 個のモジュール | C | C |
| trials | society/trials.py | D | C |
| relay | hooks/ | C | C |
| gui | gui/ | C | C |

分類の理由、干渉の組、しきい値は、記録の案にある。

## 承認する点

ユーザーは、2026-11-29 に、9 点を決定した。決定の番号は、WAISO-Auth の決定の番号である。決定の文は、[../waiso-auth/decisions/bootstrap-docs-management-math.md](../waiso-auth/decisions/bootstrap-docs-management-math.md) にある。

| 点 | 案 | 決定 |
|---|---|---|
| 1. 重要度の分類 | 7 個のコンポーネントの $c_0$ と $c$、しきい値は、記録の案のとおりにする。guard を B にする案では、同じプロセスの全てのコンポーネントが $I^{*}$ で B になる | 決定 71。案のとおり。7 個の $c$ は全て C で、しきい値はフェーズ 3 と同じである |
| 2. guard.md との違い | 形 A と形 B の関数を、新しいモジュール guard.py と human_api.py に置く。cancelled の扱いを censor.py に置く。guard.md の「変える関数」の表を、この設計に合わせて改訂する | 決定 73。案のとおり。guard.md の表を改訂した |
| 3. 形 A とメインエージェントの書き込み | 形 A は、メインエージェントが `from society` を含む society の .py のファイルを Edit と Write で記載する呼出しを拒否する。フェーズ 4 の後の society のコードの変更は、ソサエティーに登録しないセッションで行う | 決定 72。形 A に例外 $\Xi_{\mathrm{src}}$ を設ける。メインエージェントが src/WASo-JP-harness/ の下のファイルを記載する呼出しは拒否しない（[guard-exempt.md](guard-exempt.md)、design-guard.md「形 A の結果」） |
| 4. state-machine.md にない状態の値 | 改訂済み、強いルール、rejected を、state-machine.md の状態の表に追加する（design-records.md「遷移の記録を書く 1 か所」） | 決定 73。案のとおり。state-machine.md に追加した |
| 5. trial_tasks の列 target | state-machine.md の表に追加する | 決定 73。案のとおり。state-machine.md に追加した |
| 6. $G_0$ の試験 | 新しい管理 GUI を、ポーリングの方式で、3 個の操作を隠して実行し、$G_0$ の値にする（design-trial.md「G0 の試験」） | 決定 74。案のとおり |
| 7. $\Omega(\Sigma)$ に追加する表 | chat_watch は、校閲の位置の記録なので、$\Omega(\Sigma)$ から外す。ハーネスの表は、ハーネスのビューが表示する | 決定 73。案のとおり |
| 8. JavaScript のアダプター | languages.md には、JavaScript のアダプターがない。アダプターを追加するまで、コンポーネント gui では、試験と網羅率の規則の判定の値が情報不足になる。gui は、管理 GUI の JavaScript のファイルである | 決定 74。JavaScript のアダプターを追加する（[languages-javascript.md](../waiso-auth/software/languages-javascript.md)）。gui の試験の結果と網羅率は、このアダプターで測定する（design-tests.md「管理 GUI の JavaScript の試験」） |
| 9. organize のプロジェクト | フェーズ 3 のプロジェクトと別のプロジェクトにする | 決定 73。案のとおり |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-28 | 最初の版 |
| 2026-11-29 | レビューの指摘に従い、記録の表、遷移の記録、書き込みの回数、サーバープッシュの節を design-records.md に移した |
| 2026-11-29 | WAISO-Auth の決定 71〜74 を、承認する点の表の列「決定」に記載した。organize のプロジェクトと重要度の分類の記録の文を、決定に合わせた。決定 74 に従い、JavaScript のアダプターの出力のディレクトリー build/sw/gui/ を、TSTR、COV の行と重要度の分類の記録の節に追加した。レビューの指摘に従い、言語のアダプターと出力のディレクトリーの説明を追加し、guard.md との違いの文を、決定 73 の改訂の後の事実に合わせた。「画面」を「ページ」にした |
| 2026-11-29 | 段階 2 のコードに合わせ、モジュールの表に schema.py（store.py から分割した表の定義）と routes.py（POST と GET の振り分けの表）の行を追加した。`post_route` を server.py から routes.py に移し、引数を（セッション、パス、本体）にした。server.py の行に、`Handler.do_POST` から分割した 4 個の新しい関数を追加した。routes.py の表の行の関数を記載した。関数の数と、society/ の直下の要素の数を修正した。節「方針と、guard.md との違い」を、節「方針」と節「guard.md との違い」に分割した。略語の表に SQL の行を追加し、JUnit XML の行に XML の元の用語を記載した |
