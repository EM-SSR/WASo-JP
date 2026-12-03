# waiso_for_management の設計

## 範囲

このファイルは、プロファイル MG を出力する Python のパッケージ waiso_for_management の設計を規定する。読み手は、コードを記載するメインエージェントと、設計を承認する人間である。このファイルは、SW のプロジェクトの成果物 SDD の一部である。計画の式と検査は [checks.md](checks.md) に、規則と値は [rules.md](rules.md) にある。このファイルは、その式を計算するモジュールと関数を決定する。タスクの 4 個の記録を置く場所と、作業中への遷移を計算する場所は、[profiles/bootstrap-docs-management-math-design.md](../profiles/bootstrap-docs-management-math-design.md)（共通の部分の設計）にある。ツールの動作について確認していない主張には、文の後に「（仮説）」を付ける。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [formalization.md](formalization.md) | 型、工程の列 $\Phi_{13}$、テーラリングの表の値 $x(\delta, k)$、成果物の表 |
| [checks.md](checks.md) | 計画 $\mathcal{P}$、CPM、資源、EVM、JCL、13 個の検査、$\mathrm{accept}(\mathcal{P})$ |
| [rules.md](rules.md) | $\Theta^{0}_{\text{MG}}$、$\Theta^{\varnothing}_{\text{MG}}$、値を使用する規則の判定の値 |
| [formalization/review.md](../formalization/review.md) | $Q^{\varnothing}$ の欄と式 |
| [documentation/design.md](../documentation/design.md) | Docs の項目の検査 items.py |
| [profiles/bootstrap-docs-management-math-design.md](../profiles/bootstrap-docs-management-math-design.md) | 共通の部分の設計 |
| [profiles/bootstrap-docs-management-math-schedule.md](../profiles/bootstrap-docs-management-math-schedule.md) | 計画の日程と、JCL の計算の順 |
| [docs/sources/standards/process/](../../sources/standards/process/README.md) の ecss-2025-e-st-40c-rev1-software.txt | ECSS-E-ST-40C Rev.1 の全文。テーラリングの附属書 S.1 |

## 略語

略語の元の用語は、[checks.md](checks.md)「略語」と [formalization.md](formalization.md)「略語」にある。このファイルで追加する略語は、次のとおりである。

| 略語 | 元の用語 |
|---|---|
| SDD | ソフトウェア設計ドキュメント（Software Design Document） |
| JSON | JavaScript Object Notation |
| LS、LF | 最も遅い開始と終了の時刻（Late Start、Late Finish） |
| API、GUI | Application Programming Interface、グラフィカルユーザーインターフェース |
| MPXJ | 日程のファイルを参照するライブラリー（[survey/management-standards.md](../survey/management-standards.md)） |

## モジュールの構成

```
waiso_for_management/
├── README.md
├── __init__.py
├── plan.py
├── cpm.py
├── evm.py
├── jcl.py
├── parameters.py
├── tailoring.py
├── tasks.py
├── runner.py
├── plugin.py
├── jobs/
│   ├── README.md
│   └── schedule.py
└── checks/
    ├── README.md
    ├── __init__.py
    ├── network.py
    ├── load.py
    ├── wbs.py
    ├── earned_value.py
    └── documents.py
```

| パス | 役割 |
|---|---|
| \_\_init\_\_.py | DOMAIN = MG、PARENT = Docs、工程の列 REVIEWS（$\Phi_{13}$ の 13 個の記号と名前）、PROCESS_MD、MODEL |
| plan.py | 計画 $\mathcal{P} = (A,\ E_{\mathcal{P}},\ h,\ d,\ \rho,\ b)$ のデータクラス。関数 load(file) は、TPL か日程か WBS のファイルから $\mathcal{P}$ を作成する |
| cpm.py | 位相の順序 $\pi$、前進と後退の計算、TF、資源の使用量 $u_r(\tau)$ |
| evm.py | BAC、BCWS、BCWP、ACWP、CPI、SPI、TCPI と、EAC の式の評価 |
| jcl.py | $\widehat{\mathrm{JCL}}$ の標本の計算 |
| parameters.py | $\Theta^{\varnothing}_{\mathrm{calc}}$ の欄 parameters の読み取り、値の条件、rules.md の判定の値の式、承認した SEMP の値 |
| tailoring.py | テーラリングの表の値 $x(\delta, k)$ を有する Σ の表と、$x = 1$ の列を除いた列で再計算する $\mu^{*}$ |
| tasks.py | タスクの 4 個の記録、TPL の読み込みと出力し、作業中に移る条件（共通の部分の設計） |
| runner.py | jobs/ の版の固定 PINS と run |
| jobs/schedule.py | MPXJ で MSPDI、XER、PMXML を参照し、作業、辺、制約、WBS、資源の割当てを JSON で返す |
| checks/\_\_init\_\_.py | 13 個の検査、拡張子と型の登録 |
| checks/network.py | mg-acyclic、mg-logic、mg-critical-path、mg-float |
| checks/load.py | mg-resource-load、mg-vertical-trace |
| checks/wbs.py | mg-wbs-cover、mg-split |
| checks/earned_value.py | mg-evm、mg-jcl |
| checks/documents.py | mg-risk-index、mg-items、mg-gate |
| plugin.py | 管理システムへのつなぎ。ツール waiso_plan、API、作業中に移る条件の関数 start_refusals、GUI のビュー |

モジュールは、17 個である。次の 3 個の検査は、checks/documents.py の 1 本にまとめた。

- mg-risk-index
- mg-items
- mg-gate

3 個とも、qmd の YAML の欄と見出しを参照するだけの短い検査だからである。検査の名前は、checks.md の名前である。checks.md の名前は、Docs の検査と重ならないように、接頭辞 mg- を有する（[documentation/design.md](../documentation/design.md)「検査の名前」）。

## 計画のデータ

plan.py のデータクラスは、次の 3 個である。時刻と所要時間は、TPL では秒、日程では日である。

| クラス | 欄 |
|---|---|
| Activity | id、title、d（lo、ml、hi）、resources（資源 →（lo、ml、hi））、budget、account、parent、constraints の数、actual（start、end、cost）、state |
| Edge | pred、succ、kind（FS、SS、FF、SF）、lag |
| Plan | activities、edges、start、finish、limits（資源 → $R_r$）、t_star、unit、source |

### TPL の形

TPL は、名前の末尾が .plan.json の JSON のファイルで、次の最上位のキーを有する。

| キー | 値 |
|---|---|
| type | 「タスクの計画」 |
| start、finish | 開始と終了のマイルストーンのタスクの ID |
| tasks | タスクの列。各要素は task（Σ のタスクの ID）、d、resources、budget、account、parent、actual を有する |
| edges | 辺の列。各要素は pred、succ、kind、lag |
| limits | 資源の最大値。既定は agents = 20（$\Theta^{0}_{\text{MG}}$ の $R_{\mathrm{agents}}$） |
| t_star | 計画した終了の時刻 $T^{*}$ |
| parent_plan | 上の水準の日程のファイルのパス。mg-vertical-trace が使用する |
| actions | 資源を移す処置の列。各要素は、SPI が $[0.90,\ 1.10]$ の外にある作業の ID と処置を有する |
| parameters、thresholds、results | rules.md と review.md の欄と同じキー |

### 日程とドキュメント

日程のファイルは、jobs/schedule.py が参照する。runner.py の PINS は mpxj==16.10.0 である（survey/management-standards.md の版）。MPXJ の Python のパッケージは、Java の実行環境を使用する（仮説）。Java がないとき、検査は MissingData を送信する。

qmd の成果物の値は、`waiso_auth.thresholds.header` で参照する YAML の欄に記載する。検査が参照する欄は、次のとおりである。欄の名前は、この設計で決定した値である。

| 型 | 欄 |
|---|---|
| WBS | elements（id、parent、answers：附属書 H の 11 個の答え）、schedule（日程のパス） |
| CMR | evm（BAC、BCWS、BCWP、ACWP と、作業ごとの値の列） |
| PRG | milestones（id、reports：報告日と計画日の列、trend：遅延か前倒し）、actions |
| RAR | risks（id、likelihood：A〜E、severity：1〜5、accepted） |
| REVD | review、decision、rids（id、severity、state）、jcl_reason |
| SEMP、CER | parameters と、results.WR-14（JCL の値と records） |

各型の項目の規則（WR-20〜WR-35）は、この表の欄の名前を使用する。

## 既にあるコードとの接続

### 登録

plugin.py の init(store) は、次の順に呼ぶ。

1. `import waiso_for_management.checks`。13 個の検査を `waiso_auth.checks.register` で登録する。qmd の型は `artifact.register_types` で登録する。`artifact.register` で登録する拡張子の規則は、次の 3 個である。
   - .xer：型の集合 {日程}
   - .xml：根の要素が MSPDI の Project か APIBusinessObjects のとき {日程} を返す関数
   - .json：名前の末尾が .plan.json のとき {タスクの計画} を返す関数
2. `artifact.depends(DOMAIN, PARENT)` で、辺 (MG, Docs) を登録する。
3. `waiso_auth.process.register(MODEL, PROCESS_MD, domain=DOMAIN, reviews=REVIEWS, adjust=tailoring.adjust)`。reviews と adjust は、共通の部分の設計で waiso_auth.process に追加する引数である。
4. tasks.init(store) と tailoring.init(store) で、Σ の表を作成する。

.xml の関数は、Software の JUnit XML の関数と同じ拡張子に並ぶ。二つの関数が返す型は互いに素なので、artifact.register の条件を満たす。PROCESS_MD は docs/waiso-auth/management/process.md である。process.md は、formalization.md の成果物の表を改訂したファイルである。表の形は、ほかのプロファイルの process.md の表の形である。management/process.md の表は、13 個のレビューの列と、「15289 の型」と「15288 の工程」の 2 個の列を有する。

### しきい値と計算の値

規則 WR-5〜WR-7 と WR-13 は、$Q^{\varnothing}$ の規則である。WR-5〜WR-7 は mg-float の 3 個の量を、WR-13 は mg-evm の CPI を判定する。検査は、規則のパラメーターの metric で量を選択し、$\hat v_q(\delta)$ の 1 行を返す。値としきい値の比較は、`waiso_auth.thresholds.judge` が行う。TPL の JSON から thresholds と results を参照できるように、thresholds.header に JSON のファイルの読み方を追加する（共通の部分の設計）。

parameters.py の `use(file, keys, evaluated)` は、rules.md「成果物が書く計算の値」の判定の値の式を計算する。値か written がないか、値の条件を満たさないとき、MissingData を送信する。written が評価の日付より後のとき、kind が parameter-late の行を返す。$\kappa$ と $\lambda$ は、`semp(file)` が、成果物と同じ organize のプロジェクトで承認した SEMP の行から参照する。行は waiso_auth.process.row で探す。

### 項目の検査

mg-items は、Docs の items.miss を、規則のパラメーターの items と names で呼ぶ。MG の型の必須の項目（WR-20〜WR-35）は、規則のパラメーターの names に記載する。PRG の $\beta$ は、mg-items が追加で計算する。

## 検査ごとの設計

| 検査 | 入力の型 | 計算 | kind |
|---|---|---|---|
| mg-acyclic | 日程、TPL | cpm.order(plan) が閉路を返す | cycle |
| mg-logic | 日程、TPL | 次の 4 種類の作業<br>・先行のない作業（start 以外）<br>・後続のない作業（finish 以外）<br>・先行の辺が全て FF か SF の作業<br>・後続の辺が全て SS か SF の作業 | no-predecessor、no-successor、dangling-start、dangling-finish |
| mg-critical-path | 日程、TPL | $\mathrm{TF} = 0$ の作業と、その間の辺で、start から finish へ道がない | broken-path |
| mg-float | PRG、TPL | metric が tf なら $\max \mathrm{TF}_a$、constraints なら制約の数、lags なら $l \ne 0$ の辺の数 | tf、constraints、lags |
| mg-resource-load | 日程、TPL | 作業の ES の時刻 $\tau$ ごとに、$u_r(\tau) = \sum_{a :\ \mathrm{ES}_a \le \tau < \mathrm{EF}_a} \hat\rho_{a,r} > R_r$ | overload |
| mg-vertical-trace | 日程、TPL、WBS | checks.md「計画」の 3 個の不等式。上の水準の作業は、TPL では、parent_plan が指す日程にある、account が同じ作業である。日程では、要約の作業である | start、finish、budget |
| mg-wbs-cover | WBS | WBS の葉（作業パッケージ）の集合と、日程の作業の WBS のコードの集合を比べる | uncovered-activity、empty-package |
| mg-evm | CMR、TPL | 節「EVM」の表 | tcpi、spi、cpi |
| mg-jcl | SEMP、CER、TPL | jcl.estimate(plan, params) | jcl |
| mg-risk-index | RAR | accepted が真で、likelihood と severity をつないだ指標が E4、E5、D5 のどれか | risk |
| mg-split | WBS | 葉 $w$ の「はい」の数 $s(w)$ が $y^{+}$ 以上なら違反、$y^{-} < s(w) < y^{+}$ なら判定の値が人の確認の行 | split |
| mg-items | 項目の表を有する型 | items.miss と、PRG の $\beta$ の符号と trend の比較 | missing-field、missing-section、empty-section、trend |
| mg-gate | REVD | state が閉じていない重大な RID か、decision が 5 個の選択肢の外 | open-rid、no-decision |

### CPM

cpm.forward は、位相の順序で作業を進め、$\mathrm{ES}_j$ を checks.md の 4 個の不等式を満たす最小の値にする。開始の作業の ES は 0 である。cpm.backward は、finish の EF から逆の順序で LS と LF を計算し、$\mathrm{TF} = \mathrm{LS} - \mathrm{ES}$ にする。日程の TF を 0 と比べるときは、$\lvert \mathrm{TF} \rvert < 10^{-9}$ を 0 とする。

### EVM

evm.py は、checks.md「EVM」の式で値を計算する。TPL では、完了したタスクの budget の和を BCWP にし、全てのタスクの actual.cost の和を ACWP にする。3 個の指数の式は、次のとおりである。

- CPI = BCWP / ACWP
- SPI = BCWP / BCWS
- TCPI = (BAC − BCWP) / (EAC − ACWP)

evm.py は、parameters の eac の文字列を Python の ast で参照する。evm.py が評価できる木の節点は、次の 4 種類である。

- 5 個の変数の名前
- 数の定数
- 四則演算
- 符号の演算

式の括弧は、ast の木では演算の順で表される。ほかの節点を有する式は、値の条件を満たさないので MissingData にする。

| kind | 違反の条件 | 規則 |
|---|---|---|
| tcpi | $\mathrm{TCPI} - \mathrm{CPI} > 0.05$ | WR-11 |
| spi | SPI が $[0.90,\ 1.10]$ の外の作業で、actions に処置がない | WR-12 |
| cpi | metric が cpi のとき、検査は $\hat v_q(\delta) = \mathrm{CPI}$ の 1 行を返す。thresholds.judge が、この行を判定する | WR-13 |

### JCL

jcl.estimate は、parameters.use で、次の 3 個の値を参照する。

- 分布
- 標本の数
- 乱数の種

jcl.estimate が計算できる分布は、triangular である。ほかの分布の名前は、値の条件を満たさない。jcl.estimate は、`random.Random(jcl_seed)` で標本を引く。標本ごとに、jcl.estimate は、タスクの ID の順に幅のある所要時間を引き、次に同じ順にトークンを引く。この順は、[schedule.md](../profiles/bootstrap-docs-management-math-schedule.md)「JCL」の計算の順である。所要時間の標本ごとに cpm.forward を再計算する。$\widehat{\mathrm{JCL}} < 0.50$ は違反である。$0.50 \le \widehat{\mathrm{JCL}} < 0.70$ で、REVD の jcl_reason がないときも違反である。jcl.estimate は、成果物のディレクトリーから親へたどり、REVD を探す。REVD は、type にレビューの決定の記録を有する qmd である。

## テーラリングの表

tailoring.py は、[formalization.md](formalization.md)「テーラリング」の表を、Σ の表 mg_tailoring に有する。テーラリングは、規格の要求を見直し、要求ごとにプロジェクトで適用するかどうかを表に記載する手続である（ECSS-E-ST-40C Rev.1 の附属書 S.1）。mg_tailoring の列は、次のとおりである。

| 列 | 値 |
|---|---|
| root | organize のプロジェクトのルート |
| code、review | 成果物の記号と、レビューの記号 |
| tailored_out | テーラリングの表の値 $x(\delta, k)$。0 か 1 |
| reason、actor、decided_at | 理由、変えた人間、変えた時刻 |

行のない組の値は、承認した SEMP の $\lambda$ で決定する。$\lambda = 0$ なら、FRR と LRR の列で $x = 1$ で、ほかの列で $x = 0$ である。$\lambda = 1$ なら、全ての列で $x = 0$ である。adjust(root, table) は、organize の成熟度の表から $x = 1$ の列を除き、formalization.md「表 F-1 から成熟度を決定する式」で $\mu^{*}$ を再計算する。成果物の表のうち、15289 の型が記録である行は、REVD の 1 行である。adjust の後も、REVD の成熟度は Baseline である。

## 試験の設計

試験は src/WAISO-harness/tests/test_management.py に記載する。入力は、src/WAISO-harness/tests/fixtures/management/ の下に置く。TPL の例は、日程のファイルを使用せずに計画の検査を試せる。そこで、13 個の検査のうち、次の 7 個の検査の例を TPL で記載する。

- mg-acyclic、mg-logic、mg-critical-path、mg-float
- mg-resource-load、mg-vertical-trace、mg-jcl

| 検査 | 違反を追加した例 | 期待する行 | 違反のない例 |
|---|---|---|---|
| mg-acyclic | cycle.plan.json：辺 (t1, t2)、(t2, t1) | cycle | ok.plan.json |
| mg-logic | logic.plan.json：先行のない作業と、先行が FF だけの作業 | no-predecessor、dangling-start | ok.plan.json |
| mg-critical-path | gap.plan.json：TF = 0 の作業がつながらない | broken-path | ok.plan.json |
| mg-float | 次の 4 値の表 | なし | なし |
| mg-resource-load | load.plan.json：agents が 21 体になる時刻がある | overload | ok.plan.json（最大 18 体） |
| mg-vertical-trace | trace.plan.json：子の EF が親の EF より後 | finish | ok.plan.json |
| mg-wbs-cover | wbs-bad.qmd：作業のない作業パッケージ | empty-package | wbs-ok.qmd |
| mg-evm | cmr-bad.qmd：TCPI − CPI = 0.08 | tcpi | cmr-ok.qmd |
| mg-jcl | jcl-low.plan.json：$\widehat{\mathrm{JCL}} < 0.50$ | jcl | schedule.plan.json：$T^{*} = 70$ 時間で 0.718 |
| mg-risk-index | rar-bad.qmd：受け入れた E5 | risk | rar-ok.qmd |
| mg-split | wbs-split.qmd：「はい」が $y^{+}$ 以上の葉 | split | wbs-ok.qmd |
| mg-items | prg-bad.qmd：$\beta > 0$ で trend が前倒し | trend | prg-ok.qmd |
| mg-gate | revd-bad.qmd：閉じていない重大な RID | open-rid | revd-ok.qmd |

schedule.plan.json は、schedule.md の計画を写した TPL である。写す値は、次のとおりである。

- 18 個の作業の三点見積り
- 作業の間の辺
- schedule.md の TPL が記載する parameters の値

この例で $\widehat{\mathrm{JCL}} = 0.718$ になることを確認する。日程のファイル（MSPDI）を参照する試験は、Java がある端末で実行する（unittest の skipUnless）。

WR-5 の試験では、mg-float で、review.md の 4 値をそれぞれの条件の例でテストする。

| 例 | 条件 | 期待する判定の値 |
|---|---|---|
| float-ok.plan.json | thresholds.WR-5 が 216,000 秒、最大の TF が 144,000 秒、written が評価より前 | 合格 |
| float-late.plan.json | written が results.WR-5.evaluated より後 | 違反 |
| float-lack.plan.json | thresholds.WR-5 がない | 情報不足 |
| conops.qmd | 型が ConOps | 対象外 |

計算の値の式もテストする。jcl_samples がない TPL では mg-jcl が情報不足に、jcl_seed の written が評価より後の TPL では違反になることを確認する。

## 確認する点

- MPXJ の Python のパッケージが使用する Java の版
- この端末の Java（Amazon Corretto 25）で MPXJ が動くか

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-28 | 最初の版 |
| 2026-11-28 | 決定 69 に従い、$x(\delta, k)$ の呼び名を ECSS の用語テーラリング（tailoring）を使用した「テーラリングの表の値」にした。節「テーラリングの表」で、テーラリングを定義した。次の 3 個の名前を変えた。<br>・モジュール exclusions.py を tailoring.py に<br>・Σ の表 mg_exclusions を mg_tailoring に<br>・列 excluded を tailored_out に<br>検査の名前の文を、checks.md の名前が接頭辞を有することに合わせた。メインエージェントが決定した点に合わせて、process.md を記載するライターと、YAML の欄の名前を記載した。レビューの指摘に従い、略語の表に LS と LF を追加し、resources の括弧を全角にした。タスク 194 のライターが process.md を記載したことに合わせて、PROCESS_MD の文と確認する点を修正した。REVD の文の主語を明らかにした。標本を引く順の参照先を schedule.md「JCL」にした。process.md の表の形の文と、jcl.estimate が参照する値の並びを修正した |
| 2026-11-28 | フェーズ 3 の実装に合わせて、checks/ の risk.py、items.py、gate.py を documents.py の 1 本にし、モジュールの数を 17 個にした。13 個のレビューの名前が process.md の名前に一致することを確認し、確認する点から除いた。レビューの指摘に従い、次の点を修正した。<br>・略語の表に API と GUI を追加した<br>・係り方と主語が分かりにくい文を修正し、3 個以上の並びを箇条書にした<br>・PROCESS_MD の文から、記載した作業者を除いた<br>・確認する点の節から、決定した事項を除いた。<br>・PROCESS_MD の文の「このファイル」を process.md にした<br>・plan.py と mg-vertical-trace の行の係り方を修正した<br>・項目の規則が欄の名前を使用する文を、節「日程とドキュメント」に移した<br>・参照するドキュメントの表に、schedule.md と ECSS-E-ST-40C Rev.1 を追加した |
