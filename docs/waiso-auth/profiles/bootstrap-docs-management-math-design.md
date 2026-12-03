# Docs、MG、Math の計画：フェーズ 3 の共通の部分の設計

## 範囲

このファイルは、[bootstrap-docs-management-math-code.md](bootstrap-docs-management-math-code.md)（以下、code.md）のフェーズ 3 のうち、3 個のパッケージの外の部分の設計を規定する。読み手は、コードを記載するメインエージェントと、設計を承認する人間である。3 個のパッケージの設計は、次の 3 本のファイルにある。

- [documentation/design.md](../documentation/design.md)：waiso_for_docs
- [management/design.md](../management/design.md)：waiso_for_management
- [math/design.md](../math/design.md)：waiso_for_math

フェーズ 3 のコードは、waiso-for-software の手順で作成する SW のプロジェクトである。このファイルと、上の 3 本のファイルは、そのプロジェクトの SDD である。変更の履歴の前の 3 個の節には、次の事項を記載する。

- SW の工程の表の成果物
- 重要度の分類の記録を置くディレクトリー
- 決定した点

ツールの動作について確認していない主張には、文の後に「（仮説）」を付ける。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [code.md](bootstrap-docs-management-math-code.md) | フェーズ 3 の作成するもの、合格基準、ログの出力先の式 |
| [formalization/tree.md](../formalization/tree.md) | 依存の木、$d_{\mathrm{type}}(\delta)$、$\mathrm{ok}(d, \delta)$、読み込みの順序 |
| [management/formalization.md](../management/formalization.md)、[docs/society/state-machine.md](../../society/state-machine.md) | タスクの 4 個の記録と、作業中に移る条件 |
| [software/process.md](../software/process.md)、[software/criticality-record.md](../software/criticality-record.md) | SW の工程の表と、重要度の分類の記録の欄 |
| [docs/organize/rules.md](../../organize/rules.md) | D-2 |
| [decisions/bootstrap-docs-management-math.md](../decisions/bootstrap-docs-management-math.md) | 決定 67〜70。フェーズ 3 の設計の質問への決定 |
| [management/formalization.md](../management/formalization.md)「テーラリング」 | テーラリングの定義と、テーラリングの表の値 $x(\delta, k)$ |

## 略語

略語の元の用語は、code.md の略語の表と [software/process.md](../software/process.md)「略語」にある。このファイルで追加する略語は、次のとおりである。

| 略語 | 元の用語 |
|---|---|
| SDD | ソフトウェア設計ドキュメント（Software Design Document） |
| JSON | JavaScript Object Notation |
| ECSS | 欧州宇宙標準化協力機構（European Cooperation for Space Standardization） |

## 読み込みの順序と型の条件

### HARNESSES の列

src/WASo-JP-harness/society/plugins.py の HARNESSES を、tree.md「読み込みの順序」の 11 個の順にする。

| 位置 | ディレクトリー | パッケージ |
|---|---|---|
| 1〜3 | WASo-organize-harness、WAISO-harness | organize、waiso、waiso_auth |
| 4 | WAISO-harness | waiso_for_docs |
| 5〜8 | WAISO-harness | waiso_for_pcb、waiso_for_cad、waiso_for_design、waiso_for_software |
| 9〜11 | WAISO-harness | waiso_for_neuralware、waiso_for_management、waiso_for_math |

親を Docs にするパッケージは、waiso_for_pcb、waiso_for_cad、waiso_for_design、waiso_for_software の 4 個である。4 個のパッケージを、次のように変える。

- \_\_init\_\_.py に PARENT = "Docs" を追加する
- plugin.py の init で `artifact.depends(DOMAIN, PARENT)` を呼ぶ
- plugin.py の DEPENDS を ("waiso-for-docs",) にする

依存の辺を登録する形は、waiso_for_neuralware の plugin.py の形と同じである。

### 型の条件

waiso_auth/artifact.py の domain の最後の段（型の分野）を、tree.md の $d_{\mathrm{type}}(\delta)$ にする。今の関数は、型の集合を順にたどり、最初に検出した分野を返す。新しい関数は、型の分野の集合 $D_\delta$ のうち、ほかの全ての分野を祖先に有する分野を返す。

```math
D_\delta = \{\, d(t) : t \in \mathrm{type}(\delta),\ t \notin Y_0 \,\}, \qquad
d_{\mathrm{type}}(\delta) = \text{次を満たす } d \in D_\delta :\ D_\delta \setminus \{d\} \subseteq \mathrm{anc}(d)
```

$D_\delta = \emptyset$ のとき、関数は 0 を返す。条件を満たす $d$ がないとき、型が 2 本の枝にまたがるので、関数は 0 を返す。$\mathrm{ok}(d, \delta)$ は、今の関数 fits のままである。artifact.register_types を、次のように変える。引数の型の名前を、ほかの分野に既に登録していたとき、関数は ValueError を送信する。$Y_d$ が互いに素である条件を、登録の時に確認するためである。

## 既にあるパッケージへの変更

| ファイル | 変更 | 使用する検査 |
|---|---|---|
| waiso_auth/process.py | パスから成果物の表の行を探す関数 row(store, path) を、target_maturity から分割する。init(store) を追加する。waiso_auth/plugin.py の init が、この init(store) を呼ぶ。register に引数 reviews（既定は今の REVIEWS）と adjust を追加し、表の見出しをレビューの列から作成する | docs-status、MG の工程の列 |
| waiso_auth/thresholds.py | header(file) が、拡張子 .json のファイルでは JSON の最上位の値を返す | TPL の $Q^{\varnothing}$ の規則 |
| waiso_auth/jobs.py | 関数 npm_package_directory(spec) を追加する。この関数は、npm のパッケージを追加した node_modules のディレクトリーを返す。waiso_for_design/runner.py の axe_path は、この関数を使用する形に変える | docs-sentence（kuromoji） |
| waiso_auth/rules.py | censor_text は、判定者が L で、検査の列に検査の名前を記載した規則を探す。censor_text は、その規則の節に、検査の行を候補として加える | docs-language（WI-36） |
| waiso/terms.py（新しい） | 用語集の表の、英語と訳語の対の列を返す関数 entries()。用語の表のファイルは society.censor.glossary_tables で探す | docs-terms |
| WASo-organize-harness/organize/plan.py | register(name, loader, adjust=None) にする。snapshot と gates は、adjust があれば、成熟度の表を adjust(root, table) で変えてから使用する | MG のテーラリングの表 |

テーラリング（tailoring）は、規格の要求を見直し、要求ごとにプロジェクトで適用するかどうかを表に記載する手続である（ECSS-E-ST-40C Rev.1 の附属書 S.1。[management/formalization.md](../management/formalization.md)「テーラリング」）。MG の成果物の表では、成果物 $\delta$ をレビュー $k$ に提出する要求をテーラリングで外したとき、テーラリングの表の値 $x(\delta, k)$ を 1 にする。organize/plan.py は、code.md がフェーズ 3 で挙げたディレクトリーの外にある。ユーザーは、決定 69 でこの変更を承認した。変更がないと、organize の工程のビューと $\mathrm{pass}_{\text{MG}}(k)$ が、$x(\delta, k) = 1$ の列を除かない成熟度の表で通過を判定する。

## タスクの記録と作業中への遷移

### 記録の表

タスクの 4 個の記録は、Σ の SQLite の表である。waiso_for_management/tasks.py の SCHEMA は、表を作成する SQL である。tasks.init(store) が、この SQL で表を作成する。Σ の表をプラグインが作成する形は、waiso_auth/verify.py の waiso_findings と同じである。

| 表 | 列 |
|---|---|
| task_edges | pred INTEGER、succ INTEGER、kind TEXT、lag REAL |
| task_estimates | task INTEGER PRIMARY KEY、d_lo REAL、d_ml REAL、d_hi REAL、written TEXT |
| task_resources | task INTEGER、resource TEXT、lo REAL、ml REAL、hi REAL |
| task_budgets | task INTEGER PRIMARY KEY、amount REAL、account TEXT |

### TPL の読み込みと出力

waiso_for_management の plugin.py は、ツール waiso_plan(path) を有する。ツールは、次の順に処理する。

1. tasks.load(path) が、TPL の JSON を plan.load で参照する。tasks の task が Σ の tasks の表にないとき、tasks.load は読み込みを拒否する。
2. cpm.order が閉路を返すとき、拒否して閉路の作業を返す。記録は変えない。
3. 非巡回のとき、TPL に記載したタスクについて、4 個の記録の既にある行を削除する。次に、TPL の値を追加する。
4. events の表に、種類 tpl_loaded の行を、TPL のパスと共に記録する。

tasks.export(session) は、記録から TPL を作成し、.work/waiso-auth/tasks/{session}.plan.json に記載する。parameters と thresholds は、最後の tpl_loaded の TPL の値を写す。実績の所要時間は、agents の表の started と ended から取る（仮説）。使用する行は、名前がタスクの所有者に一致するエージェントの行である。トークンの実績を取得する方法は、まだ決定されていない。そこで、actual.cost は null にする。

### 作業中に移る条件

タスクを作業中にする箇所は、society の 3 個である。

- tools.py の t_done（state が作業中のとき）
- tools.py の t_compose（task を引数に有するとき）
- server.py の POST /api/task/{id}

society/plugins.py に、関数 check_start(session, task) を追加する。3 個の箇所は、状態を変える前にこの関数を呼ぶ。check_start は、start_refusals(session, task) を有する全てのプラグインの理由を集め、理由があれば ValueError を送信する。waiso_for_management の start_refusals は、次の二つの理由を返す。

- 先行のタスク $t'$（$(t', t) \in E_{\mathcal{P}}$）のうち、状態が完了でないもの
- $\lnot\mathrm{accept}(\mathcal{P}_{\mathrm{micro}})$ のときの、差戻しの所見。tasks.export の TPL を `waiso_auth.verify.run(path, domain="MG")` で審査し、`review.submit` が偽のとき、差戻しの所見を理由にする

## 管理 GUI の 3 個の画面

画面のファイルは、src/WAISO-harness/gui/ の下の新しいディレクトリー math/ と management/ に置く。この 2 個のディレクトリーは、画面のファイルのほかに、views.js と README.md を有する。形は、既にある gui/design/ の形と同じである。

| ビュー | 題名 | ファイル | API |
|---|---|---|---|
| math-statements | 定理の文 | gui/math/statements.js | GET /api/waiso-for-math/statements?record=、POST /api/waiso-for-math/statements/approve（record、label） |
| mg-tailoring | テーラリングの表 | gui/management/tailoring.js | GET /api/waiso-for-management/tailoring?root=、POST /api/waiso-for-management/tailoring（root、code、review、tailored_out、reason） |
| mg-plan | タスクの計画 | gui/management/plan.js | GET /api/waiso-for-management/plan?session=：TPL のパス、所見、作業ごとの最も早い開始時刻（ES、Early Start）、最も早い終了時刻（EF、Early Finish）、総余裕（TF、Total Float）、$\mathrm{replan}(\tau)$ の値 |

「定理の文」は、自然言語の定理の文と $\mathrm{stmt}(t)$ を並べ、行ごとに承認のボタンを置く。「テーラリングの表」は、成果物の行と 13 個のレビューの列の表である。人間は、この表で各セルの $x$ を変える。$x$ を 1 にして要求をテーラリングで外すときは、理由を必須にする。「タスクの計画」は、タスクの表と、検査の所見の表を出力する。

## ログの出力先

### レビューの記録

society/censor.py の dump_review の出力先を、code.md の $\mathrm{path}_{\mathrm{rev}}(i)$ にする。範囲のディレクトリーの名前は、censor.py の関数 log_range(i) が作成する。既にある記録は、次の手順で移す。

1. 移す前に、review-{ID}.json と terms-{規格}.json の SHA-256 を、docs/ の下の全てのファイルで計算する。値の多重集合を、.work/waiso-auth/code-design/log-before.json に記載する。
2. docs/waiso/log/reviews と docs/waiso-auth/log/reviews の review-{ID}.json を、$\mathrm{path}_{\mathrm{rev}}(i)$ に移す。README.md は、親のディレクトリーに置く。
3. docs/waiso/log/terms の terms-{規格}.json を、$\mathrm{path}_{\mathrm{term}}(s)$ に移す。ファイル名の $s$ は、規格の ID を英小文字とハイフンにした名前である。$g(s)$ は、ID からこの名前を作成すると $s$ になる行の、standards.tsv の group の値である。2026-11-28 に計数すると、78 本の全てに行があり、群は 14 個である。
4. 移した後の多重集合を計算し、手順 1 の値と比べる。
5. docs/ の下の全ての log/ のディレクトリーとその子孫で、直下の要素の数を計数する。

docs/translation/log/W3C-COGA-JP の下の 6 個のバッチのディレクトリーにも、review-{ID}.json が 1 本ずつある。新しい dump_review は、この形のディレクトリーにも範囲のディレクトリーを作成する。既にある 6 本も、各バッチのディレクトリーの下の範囲のディレクトリーに移す。手順 1 と 4 の多重集合は、この 6 本も計数する。

### 用語の記録の群の数

standards.tsv の group は、2026-11-28 に 44 個ある。全ての群が用語の記録を有すると、docs/waiso/log/terms の直下の要素は 44 個になり、D-2 の 32 を超える。今の群の数は 14 個で、32 個以下なので D-2 を満たす。群の分類の方法は、群の数が 32 個を超える前に決定する。

## 試験の設計

フェーズ 3 の試験は、src/WAISO-harness/tests に記載する。3 個のパッケージの検査の試験は、各パッケージの設計の「試験の設計」にある。共通の部分の試験は、次の 3 本である。

| ファイル | 試験 |
|---|---|
| test_tree.py | HARNESSES の列が tree.md の 11 個の順に一致する。部分の TOOLS が互いに素である。$d_{\mathrm{type}}$ が tree.md の 3 個の例を返す。Math で Lean のソースを審査すると、applicable が SW と Docs の規則を含む。type が「SEMP、計画」の qmd の型が、15289 の型の計画を含む |
| test_tasks.py | 閉路を有する TPL を waiso_plan で参照すると、拒否されて記録が変わらない。非巡回の TPL は記録に入る。先行のタスクが完了でないとき、check_start が拒否する。差戻しの所見を有する計画で、check_start が拒否する |
| test_logs.py | log_range(32) が reviews-1-32、log_range(33) が reviews-33-64 である。dump_review が $\mathrm{path}_{\mathrm{rev}}(i)$ に記載する。docs/ の下の log/ の全てのディレクトリーで、直下の要素の数が 32 以下である |

既にある試験が同じ結果を返すことは、次の手順で確認する。

1. 変更の前に、src/WAISO-harness で `python -m unittest discover tests -v` を実行する。試験ごとの結果（ok、FAIL、ERROR、skipped）を、.work/waiso-auth/code-design/tests-before.txt に記載する。
2. 変更の後に、同じ端末で同じコマンドを実行し、tests-after.txt に記載する。
3. 既にある試験の行を比べる。全ての行が同じなら、合格基準を満たす。

test_rules_tables.py の test_every_profile_check_has_rule の分野の列に、Docs、MG、Math を追加する。この追加は、フェーズ 5 で規則の表ができた後に行う。

## SW の工程の表の成果物

organize のプロジェクトのルートは、リポジトリーのルートにし、モデルは waiso-software にする（案）。パスは、リポジトリーのルートからの相対パスである。除外の行では、除外する理由を、規則 P-2 が求める理由の欄に記載する。決定 70 により、メインエージェントが理由を記載して除外の 11 行を登録する。ユーザーは、管理 GUI の「工程」で、各行の状態を除外にする。

| 記号 | 扱い | パスか、除外の理由 |
|---|---|---|
| SYRS | 既にある | docs/waiso-auth/requirements.md |
| SDP | 既にある | docs/waiso-auth/profiles/bootstrap-docs-management-math.md。traces は schedule.md |
| REVP | 除外 | レビューの手順と回は、Software の工程の表と waso_review の手順で決定される |
| VERP | 除外 | 検証の方法は、SRS の合格基準と、SDD の試験の設計の節に記載した |
| ARCH | 既にある | docs/waiso-auth/formalization/tree.md |
| IRD | 除外 | 外部とのインターフェースの要求は、ARCH の型の式に記載した |
| SRS | 既にある | docs/waiso-auth/profiles/bootstrap-docs-management-math-code.md |
| ICD | 除外 | インターフェースは、SDD の「既にあるパッケージへの変更」の節に記載した |
| SDD | 作成する | このファイル。traces は 3 本の design.md |
| SRC | 作成する | src/WAISO-harness/waiso_for_docs。traces は waiso_for_management、waiso_for_math と、変更したファイル |
| SVALP | 除外 | 妥当性確認の計画は、SDP のフェーズ 7 の行にある |
| SVS | 除外 | 妥当性確認の仕様は、SDP のフェーズ 7 の合格基準にある |
| TSTP | 除外 | 単体と結合の試験の計画は、SDD の各ファイルの「試験の設計」の節に記載した |
| TSTR | 作成する | src/WAISO-harness/build/sw/test.xml と、試験の報告の qmd |
| COV | 作成する | src/WAISO-harness/build/sw/coverage.info と、網羅率の報告の qmd |
| TRC | 作成する | docs/waiso-auth/profiles/bootstrap-docs-management-math-trace.qmd |
| SAN | 作成する | src/WAISO-harness/build/sw/ の lint.sarif。traces は type.sarif と complexity.sarif |
| CRIT | 作成する | src/WAISO-harness/criticality.qmd |
| OPS | 除外 | 運用の試験は、フェーズ 4 の管理 GUI の試験（決定 63）で行う |
| VERR | 作成する | docs/waiso-auth/profiles/bootstrap-docs-management-math-verification.qmd |
| ACCP | 除外 | 受入れは、ユーザーがフェーズ 7 の合格基準で行う |
| USRD | 作成する | 3 個のパッケージの README.md |
| MNTP | 除外 | 保守は、organize の P-4 で要更新になった成果物を修正する手順で行う |
| DOCL | 既にある | profiles/README.md と、3 個のディレクトリーの README.md |
| HDR | 除外 | docs/waiso-auth の md のファイルでは、識別番号、題名、改訂を DOCL の表に記載する |

## 重要度の分類の記録を置くディレクトリー

記録の案は、.work/waiso-auth/code-design/criticality.qmd にある。ユーザーは、決定 67 でこの案を承認した。メインエージェントが、記録を src/WAISO-harness/criticality.qmd に置き、次の三つを記載する。

- 承認の状態
- 承認者
- 日付

アダプターの出力のディレクトリーは、src/WAISO-harness/build/sw/ にする。components.find は、出力のディレクトリーから親へたどり、src/WAISO-harness で記録を検出する。components.find は、tests/fixtures/software/python/components.qmd を参照しない。このファイルのディレクトリーは、出力のディレクトリーの先祖にないからである。

## 決定した点

次の表は、設計の点を、決定した内容と、決定した者と共に列挙する。ユーザーの決定 67〜70 は、[decisions/bootstrap-docs-management-math.md](../decisions/bootstrap-docs-management-math.md) にある。ほかの点は、メインエージェントが決定した。

| 点 | 決定した内容 | 決定した者 |
|---|---|---|
| 1. Docs と MG の検査の名前 | 接頭辞 docs- と mg- を付ける。documentation/checks.md、rule-candidates.md と、management/checks.md、rules.md の名前を修正した | メインエージェント |
| 2. organize/plan.py の引数 adjust | register に追加する | ユーザー（決定 69） |
| 3. management/process.md と math/process.md | process.md の表の形で、別のライター（タスク 194）が記載する | メインエージェント |
| 4. 重要度の分類 | docs、management、math の 3 個のコンポーネントの分類は C である。しきい値は、次の値である。<br>・命令の網羅率：0.90<br>・判定の網羅率：0.80<br>・静的解析（lint）と型の検査（type）の指摘の数：0<br>・ISO/IEC 5055 の 4 個の特性の弱点の数：0<br>記録は src/WAISO-harness/criticality.qmd に置く | ユーザー（決定 67） |
| 5. SW の工程の表の除外の 11 行 | メインエージェントが理由を記載して登録する。ユーザーが、管理 GUI の「工程」で、各行の状態を除外にする | ユーザー（決定 70） |
| 6. docs/translation/log の 6 本のレビューの記録 | 新しい出力先の式で決定されるディレクトリーに移す | メインエージェント |
| 7. 用語の記録の群の分類の方法 | 今の群の数は 14 個で、D-2 を満たす。分割の方法は、群の数が 32 個を超える前に決定する | メインエージェント |
| 8. 外部のツールとファイルの取得 | 次の全部を取得する。<br>・lid.176<br>・MathML 3 の RelaxNG のスキーマ<br>・Strawberry Perl と LaTeXML<br>・Z の型検査器 fuzz<br>保存先は D:/Programs の下で、Perl のディレクトリーは PATH に追加する。取得は、メインエージェントが行う。Java（Amazon Corretto 25）は、この端末にある | ユーザー（決定 68） |
| 9. 各型の YAML の欄の名前 | management/design.md と math/design.md の表のとおりにする | メインエージェント |
| 10. トークンの実績の取得の方法 | 決定されるまで、TPL の actual.cost を null にする | メインエージェント |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-28 | 最初の版 |
| 2026-11-28 | 決定 67〜70 と、メインエージェントが決定した点に合わせて改訂した。節「人間が承認する点」を「決定した点」にし、10 個の点を、決定した内容と決定した者の表にした。決定 69 に従い、$x(\delta, k)$ の呼び名を ECSS の用語テーラリング（tailoring）を使用した「テーラリングの表の値」にし、既にあるパッケージへの変更の節で定義した。管理 GUI の画面の名前を mg-tailoring、題名を「テーラリングの表」にした。docs/translation/log の 6 本の記録を移すこと、用語の記録の群の分類の方法を決定する時期、SW の工程の表の除外の行の登録の手順、重要度の分類の記録を置く手順を記載した。参照するドキュメントの表と略語の表に行を追加した。レビューの指摘に従い、SDD の 4 本のファイルの文、群の分類の方法を決定する時期、静的解析と型の検査の指摘の名前を修正した。決定した点の表の並びを箇条書にした。群の数の文を修正した |
| 2026-11-29 | 規則 D-5 に合わせて、test_logs.py の試験で log_range の値を reviews-1-32、reviews-33-64 にした。レビューの指摘に従い、略語 ES、EF、TF の元の用語を記載し、主語の分かりにくい文と、ICD の行が引く節の名前を修正した。criticality.qmd に記載する三つの項目を箇条書にした |
