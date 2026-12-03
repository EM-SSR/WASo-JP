# WAISO-Auth で csvsum の計画を審査した例

このファイルは、WAISO-Auth でマネジメント（MG）の成果物を審査する例を説明する。WAISO-Auth は、成果物を承認済みの規則で審査する仕組みである（.claude/skills/waiso-auth/SKILL.md）。この例の題材は、CSV（Comma-Separated Values）ファイルにある数値の列を合計する Python のコマンド csvsum を、2026-11-24 から 2026-12-04 までの間に開発するプロジェクトである。エージェントは、このプロジェクトの計画の成果物を作成する。そして、工程をミッション定義レビュー（MDR）から詳細設計レビュー（CDR）まで進める。

この例の目的は、MG のハーネス（.claude/skills/waiso-for-management/SKILL.md）を、初めから終わりまで動作させられるかを確認することである。確認には、次のものを使用する。

- Quarto の Markdown のファイル（qmd）で記載した計画のドキュメントと、そのテストの所見
- Microsoft Project Data Interchange（MSPDI）の日程と、タスクの計画（TPL）の作業の網
- 工程の表への登録と、成果物の状態

## 結果の概要

CDR までに成熟度を求める 12 行の成果物を、全て作成した。除外にした行はない。`waiso_check` は、どの成果物にも差戻しの所見を返さなかった。コストと日程の同時信頼水準（JCL）の推定値は 0.8814 である。この値は、タスクの計画から計算した値である。システムズエンジニアリングの管理の計画（SEMP）にも、この値を記載した。12 行の成果物の状態は「レビュー中」である。人間が成果物を承認した後に、管理システムが、CDR を通るかを判定する。

注意の所見は、次の 4 種類である。

- 全ての qmd：規則 WI-38 は、和文の読みやすさを、jReadability の記録で判定する。jReadability は、日本語の文章の読みやすさを計算するウェブのツールである。この例は、jReadability の記録を作成していない。
- 日程 plan/sch.xml：規則 WR-10 と WR-43 のテストが、日程のファイルにも YAML（データを記述する形式）のヘッダーを要求する（節「テストの実装の不具合」の 2）。
- 作業分解構成 docs/wbs.qmd：規則 WR-9 と WR-44 のテストが、qmd を日程のファイルとして読み込み、失敗する（節「テストの実装の不具合」の 1）。
- レビューの決定の記録 docs/revd-cdr.qmd：規則 WR-18 の決定の欄がない。決定は人間が選択するので、版 A は決定を記録していない。

## パスと略語

このファイルのパスのうち、次の文字列を先頭に有するものは、WASo-JP のリポジトリーのルートからの相対パスである。

- docs/waiso-auth/
- .claude/
- src/

ほかのパスは、examples/waiso-auth/management/ からの相対パスである。

このファイルで使用する略語は、次のとおりである。

| 略語 | 元の用語 |
|---|---|
| MG | Management。マネジメントのプロファイル |
| WAISO | 電子回路を規格に沿って設計するハーネスの名前（docs/waiso/README.md）。ハーネスは、エージェントに作業の手順と道具を与える仕組みである。 |
| MDR、PRR、SRR、PDR、CDR | ミッション定義レビュー、予備要求レビュー、システム要求レビュー、基本設計レビュー、詳細設計レビュー |
| QR、AR、ORR | 適格性確認レビュー、受入れレビュー、運用準備レビュー |
| FRR、LRR | 飛行準備レビュー、打ち上げ準備レビュー |
| CRR、ELR、MCR | 試運転の結果のレビュー、運用終了レビュー、ミッション終了レビュー |
| CSV | 値をコンマで区切るテキストの形式 |
| qmd | Quarto で描画する Markdown のファイル |
| YAML、JSON、XML | データを記述する形式の名前 |
| HTML | ウェブページを記述する言語 |
| MSPDI | Microsoft Project Data Interchange。Microsoft Project の XML の交換形式 |
| MPXJ | 日程のファイルを読み込むライブラリーの名前 |
| JCL | コストと日程の同時信頼水準 |
| CPI | コスト効率指数 |
| SHA-256 | ファイルの内容から 256 ビットの値を求める関数の名前 |
| API | プログラムから管理システムを使用するためのインターフェース |

成果物の記号は、docs/waiso-auth/management/process.md の成果物の表の記号である。各記号が指す成果物は、次の表のとおりである。

| 記号 | 成果物 |
|---|---|
| CONOPS | 運用構想書 |
| SEMP | システムズエンジニアリングの管理の計画 |
| PMP | プロジェクトの管理の計画 |
| PT | 製品の木 |
| WBS | 作業分解構成 |
| WPD | 作業パッケージの記述 |
| SCH | 日程 |
| CER | コストの見積りの報告 |
| RPOL | リスク管理の方針 |
| RMP | リスク管理の計画 |
| RAR | リスク評価の報告 |
| REVD | レビューの決定の記録 |
| SAMP | 戦略的なアセット管理の計画 |
| TPL | タスクの計画 |

## 成果物の一覧

エージェントは、このプロジェクトを、`waso_organize_plan(root="examples/waiso-auth/management", model="waiso-management")` で工程の表に登録した。モデル waiso-management の成果物の表は、docs/waiso-auth/management/process.md にある。

次の表は、CDR までに成熟度を求める 12 行の成果物である。パスは、`waso_organize_deliverable` で付けたパスである。基になるファイルは、`waso_organize_deliverable` の traces に指定したファイルである。人間が成果物を承認すると、管理システムは、パスのファイルと基になるファイルの SHA-256 を記録する。

| 記号 | パス | 基になるファイル | 審査の型 | CDR で求める成熟度 | 状態 |
|---|---|---|---|---|---|
| CONOPS | docs/conops.qmd | なし | ConOps、記述 | Baseline（PRR で求めた値を引き継ぐ） | レビュー中 |
| SEMP | docs/semp.qmd | docs/conops.qmd、plan/csvsum.plan.json | SEMP、計画 | Final（PDR で求めた値を引き継ぐ） | レビュー中 |
| PMP | docs/pmp.qmd | docs/conops.qmd、docs/semp.qmd | PMP、計画 | Final（PDR で求めた値を引き継ぐ） | レビュー中 |
| PT | docs/pt.qmd | docs/conops.qmd | 製品の木、記述 | Updated | レビュー中 |
| WBS | docs/wbs.qmd | docs/pt.qmd、plan/sch.xml | WBS、記述 | Final（PDR で求めた値を引き継ぐ） | レビュー中 |
| WPD | docs/wpd.qmd | docs/wbs.qmd、plan/sch.xml | WPD、記述 | Final（PDR で求めた値を引き継ぐ） | レビュー中 |
| SCH | plan/sch.xml | docs/wbs.qmd | 日程 | Updated | レビュー中 |
| CER | docs/cer.qmd | plan/sch.xml、plan/csvsum.plan.json | コストの見積りの報告、報告 | Final（PDR で求めた値を引き継ぐ） | レビュー中 |
| RPOL | docs/rpol.qmd | なし | リスク管理の方針、方針 | Final（PDR で求めた値を引き継ぐ） | レビュー中 |
| RMP | docs/rmp.qmd | docs/rpol.qmd | リスク管理の計画、計画 | Final（PDR で求めた値を引き継ぐ） | レビュー中 |
| RAR | docs/rar.qmd | docs/rpol.qmd、docs/rmp.qmd、plan/sch.xml、plan/csvsum.plan.json | リスク評価の報告、報告 | Updated | レビュー中 |
| REVD | docs/revd-cdr.qmd | docs/semp.qmd、plan/csvsum.plan.json | レビューの決定の記録、記録 | Baseline | レビュー中 |

この例は、MDR から PDR までの版を作成せず、CDR に提出する版を最初の版として作成した。そのため、全てのドキュメントの改訂の記号は A である。REVD は、CDR の決定の記録である。

### 工程の表にない成果物

| 記号 | 理由 |
|---|---|
| SAMP | 成果物の表の全ての列が空か「なし」なので、管理システムは SAMP の行を工程の表に登録しない |
| TPL | process.md の表「レビューに出さない成果物」の成果物で、どのレビューも成熟度を求めない。工程の表に登録しないので、パスと状態がない。plan/csvsum.plan.json を作成し、審査した。 |

### テーラリング

csvsum には打ち上げがない。そのため、SEMP は、計算の値 launch（$\lambda$）を 0 にした。管理システムは、承認した SEMP の $\lambda$ を参照する。$\lambda = 0$ なので、FRR と LRR の列で、全ての成果物の値 $x(\delta, k)$ が 1（除外）になる。人間が SEMP を承認する前は、管理システムは、全ての列で $x(\delta, k) = 0$ にする。FRR と LRR は CDR より後のレビューなので、この除外は、CDR を通る条件に影響しない。

## 実行の方法

この例のテストは、管理システムのツールで実行する。

1. `waso_organize_plan(root="examples/waiso-auth/management", model="waiso-management")` で、工程の表に登録する。
2. 各成果物で、`waiso_check(path, target, domain="MG")` を実行する。path は、リポジトリーのルートからの相対パスである。target は、審査の型の最初の値である。
3. `waso_organize_state(root="examples/waiso-auth/management")` で、成果物の状態を確認する。

日程のテストは、MPXJ 16.10.0 を使用する。MPXJ は Java の実行環境を必要とする。`quarto render` は、qmd を 1 個ずつ HTML に描画する。例えば、リポジトリーのルートで `quarto render examples/waiso-auth/management/docs/semp.qmd` を実行する。2026-11-30 に、Quarto 1.11.9 で、11 個の qmd の全てを描画できることを確認した。

## waiso_check の結果

次の表は、2026-11-30 に実行した `waiso_check(path, target, domain="MG")` の結果である。

| パス | target | 差戻し | 注意 | 注意の規則 | 結果 |
|---|---|---|---|---|---|
| docs/conops.qmd | ConOps | 0 | 1 | WI-38 | 提出できる |
| docs/semp.qmd | SEMP | 0 | 1 | WI-38 | 提出できる |
| docs/pmp.qmd | PMP | 0 | 1 | WI-38 | 提出できる |
| docs/pt.qmd | 製品の木 | 0 | 1 | WI-38 | 提出できる |
| docs/wbs.qmd | WBS | 0 | 3 | WI-38、WR-9、WR-44 | 提出できる |
| docs/wpd.qmd | WPD | 0 | 1 | WI-38 | 提出できる |
| plan/sch.xml | 日程 | 0 | 2 | WR-10、WR-43 | 提出できる |
| docs/cer.qmd | コストの見積りの報告 | 0 | 1 | WI-38 | 提出できる |
| docs/rpol.qmd | リスク管理の方針 | 0 | 1 | WI-38 | 提出できる |
| docs/rmp.qmd | リスク管理の計画 | 0 | 1 | WI-38 | 提出できる |
| docs/rar.qmd | リスク評価の報告 | 0 | 1 | WI-38 | 提出できる |
| docs/revd-cdr.qmd | レビューの決定の記録 | 0 | 2 | WI-38、WR-18 | 提出できる |
| plan/csvsum.plan.json | タスクの計画 | 0 | 0 | なし | 提出できる |

## テストの関数の値

成果物が記載した値と、テストが計算した値を比べるため、エージェントは、src/WAISO-harness/waiso_for_management/checks のテストの関数を Python から呼んだ。スクリプトは作業用のファイルで、この例には含めない。

| テスト | 対象 | テストが計算した値 | 成果物が記載した値 |
|---|---|---|---|
| mg-float（metric は tf） | plan/csvsum.plan.json | 総余裕の最大値 0 秒 | WR-5：0（しきい値 0 以下） |
| mg-float（metric は constraints） | plan/csvsum.plan.json | 日付の制約の数 0 | WR-6：0（しきい値 0 以下） |
| mg-float（metric は lags） | plan/csvsum.plan.json | ラグの数 0 | WR-7：0（しきい値 0 以下） |
| mg-evm（metric は cpi） | plan/csvsum.plan.json | CPI 1.0976 | WR-13：1.0976（しきい値 0.9 以上） |
| mg-jcl | plan/csvsum.plan.json | JCL 0.8814 | WR-14：0.8814 |
| mg-critical-path | plan/sch.xml | 総余裕 0 の作業が開始から終了までつながる | なし |
| mg-vertical-trace | plan/sch.xml | 日程の 6 個の作業の開始、終了、予算は、どれも要約の作業 1 の範囲にある | なし |

JCL の推定値は、次の 3 個の計算の値で計算した。

- 分布：triangular
- 標本の数：10,000
- 乱数の種：`20261130`

標本の数が 10,000 なので、推定の標準誤差は 0.005 以下である。計画した終了の時刻 25,200 秒を 21,600 秒にすると、推定値は 0.5632 になる。

## テストの実装の不具合

この例を審査したとき、テストの実装に次の 4 個の不具合があった。src/ のファイルは変更していない。

1. mg-vertical-trace は、規則 WR-9 と WR-44 で WBS も対象にする。しかし、テストは、WBS の qmd を日程のファイルとして MPXJ で読み込み、例外で失敗する。
2. mg-wbs-cover は、規則 WR-10 と WR-43 で日程と WPD も対象にする。しかし、テストは、日程のファイルにも、YAML のヘッダーの欄 schedule を要求する。日程のファイルは YAML のヘッダーを有しないので、日程の判定の値は常に注意になる。
3. mg-vertical-trace は、TPL のタスクと、parent_plan が指す日程の作業を比べる。しかし、時刻の単位を換算しない。TPL の時刻は秒、日程の時刻は日なので、子の終了が上の作業の終了より後になる。エージェントは、作業用のファイルで、時刻の単位を換算しない不具合を確認した。この不具合を避けるため、この例の TPL は parent_plan を使用せず、同じ計画の要約のタスク w1 を上の作業にした。
4. mg-gate は、欄 decision の値を、DECISIONS の 5 個の文字列と比べる。欄 decision は、レビューの決定の記録の YAML のヘッダーにある。DECISIONS は、src/WAISO-harness/waiso_for_management/checks/documents.py にある。5 個の文字列のうち 3 個は、強いルールが禁止する語を含む。そのため、その 3 個の決定を記録したドキュメントは、強いルールのレビューを通らない。

## 各レビューの状態

次の表は、`waso_organize_state` が返した、各レビューの状態である。

| レビュー | process.md が成熟度を求める成果物 | 状態 |
|---|---|---|
| MDR | SCH、RPOL、RMP、REVD | 未通過 |
| PRR | CONOPS、SEMP、PMP、PT、WBS、WPD、SCH、CER、RPOL、RMP、RAR、REVD | 未通過 |
| SRR | PMP、PT、WBS、WPD、CER、RPOL、RMP、RAR、REVD | 未通過 |
| PDR | SEMP、PMP、PT、WBS、WPD、SCH、CER、RPOL、RMP、RAR、REVD | 未通過 |
| CDR | PT、SCH、RAR、REVD | 未通過 |
| QR〜MCR | process.md の各列の成果物 | 未通過 |

`waso_organize_state` の結果は、各成果物を 1 回だけ表示する。表示する位置は、その成果物に成熟度を最初に求めるレビューの節である。管理システムは、前のレビューで求めた成熟度を、後のレビューに引き継ぐ。MDR から CDR までの各レビューは、人間が 12 行の成果物を承認すると通過する。FRR と LRR の列は、人間が SEMP を承認すると除外になる。

## 人の承認の一覧

次の承認は、人間が決定する。メインエージェントが、まとめて依頼する。

| 承認 | 対象 | 決定すること |
|---|---|---|
| 成果物の承認 | 節「成果物の一覧」の 12 行 | 各行を、「CDR で求める成熟度」の列の値で承認する。`waso_organize_deliverable(root="examples/waiso-auth/management", code=記号, state="承認", maturity=成熟度)` を使用する。 |
| SEMP の計算の値 | docs/semp.qmd の parameters | kappa、jcl_distribution、jcl_samples、jcl_seed、replan_max、launch の 6 個の値 |
| CDR の決定 | docs/revd-cdr.qmd | 5 個の選択肢のどれを決定にするか。エージェントは、決定を記載した版 B の記録を作成する。 |
| リスクの受入れ | docs/rar.qmd の R1〜R3 | 3 個のリスクを受け入れるか |

人間は、SEMP を最初に承認する。管理システムは、承認した SEMP の $\lambda$ で、テーラリングの表の値を計算するからである。成果物 REVD は、決定を記載した版 B を作成した後に承認する。版 B は、docs/revd-cdr.qmd の名前で置く。版 A は、内容を変えずに、名前を docs/revd-cdr-a.qmd に変える。

## 承認とレビューを通る条件

CDR を通る条件は、docs/waiso-auth/formalization/review.md の「レビューを通る条件」の式である。MG では、テーラリングの表で $x(\delta, k) = 1$ の列を除いて、求める成熟度を計算する。CDR の列では、全ての成果物で $x(\delta, \mathrm{CDR}) = 0$ である。そのため、条件は次の式になる。

```math
\mathrm{pass}_{\mathrm{MG}}(\mathrm{CDR}) \iff \forall \delta \in \Delta_{\mathrm{MG}} :\ \mu^{*}(\delta, \mathrm{CDR}) \text{ がある} \Rightarrow
\bigl(\sigma(\delta) = \text{承認} \land \hat\mu(\delta) \ge \mu^{*}(\delta, \mathrm{CDR}) \land \mathrm{submit}(\delta)\bigr) \lor \sigma(\delta) = \text{除外}
```

今の状態では、12 行の $\sigma(\delta)$ がレビュー中なので、$\mathrm{pass}_{\mathrm{MG}}(\mathrm{CDR})$ は偽である。12 行の $\mathrm{submit}(\delta)$ は、最新の審査で差戻しの所見がないので真である。条件は、次の手順で確認する。

1. `waso_organize_state(root="examples/waiso-auth/management")` を呼ぶ。12 行の状態が全て「承認」であることと、各行の成熟度が「CDR で求める成熟度」以上であることを確認する。承認の後にファイルが変わった成果物は、「要更新」になる。
2. 管理システムの API で /api/waiso-auth/gates?root=examples/waiso-auth/management を要求し、MDR から CDR までの 5 回のレビューの passed が、どれも真であることを確認する。unsubmittable が空なら、最新の審査で差戻しの所見を有する成果物はない。
3. unsubmittable に記号があれば、その成果物のパスで `waiso_check` を再び呼び、差戻しの所見を修正する。

## ディレクトリーの内容

examples/waiso-auth/ の下の各分野の例は、成果物の種類ごとにディレクトリーを分ける。例えば、examples/waiso-auth/software/ は、docs/ と out/ を有する。この例も、qmd の docs/ と、作業の網の plan/ を分けた。docs/ と plan/ は、リポジトリーのルートから 4 階層目のディレクトリーである。プロジェクトの構造の規則が基準にする深さは 2 階層である。

| パス | 内容 |
|---|---|
| README.md | このファイル |
| docs/ | qmd で記載した 11 個の成果物と、成果物の一覧の docs/README.md |
| plan/ | 日程 plan/sch.xml、タスクの計画 plan/csvsum.plan.json、作業の網の説明の plan/README.md |
