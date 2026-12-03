---
name: waiso-for-management
description: 計画の成果物を作成し、認証官に提出する前に規格に沿って審査する。SEMP、PMP、WBS、リスク管理の計画などの計画のドキュメントを qmd で作成するときに使用する。日程のファイル（MSPDI、XER、PMXML）とタスクの計画 TPL（.plan.json）の作業の網に、閉路と、先行と後続の欠けがあるかをテストするときにも使用する。作業の網のクリティカルパスと総余裕をテストするときにも使用する。作業の網の資源の使用量をテストするときにも使用する。出来高管理（EVM）の値と、コストと日程の同時信頼水準（JCL）をテストするときにも使用する。WBS の作業パッケージの網羅と分解、リスクの指標、レビューの決定の記録をテストするときにも使用する。評価の前に、計算の値（parameters）としきい値を成果物に記載するときにも使用する。大規模言語モデルが立てた計画を、テストの結果で修正させるときにも使用する。テーラリングの表で、レビューに該当しない成果物を除外するときにも使用する。MG の工程の表で、13 個のレビュー（ミッション定義レビュー MDR からミッション終了レビュー MCR まで）に提出する成果物を準備するときにも使用する。ドキュメントの共通の規則はスキル waiso-for-docs に、審査の共通の手順はスキル waiso-auth に、規格のデータはスキル waiso にある。
---

# waiso-for-management で計画を審査する手順

waiso-for-management は、マネジメントのプロファイルである。分野の名前は MG である。親の分野は Docs である（決定 53）。そのため、MG の qmd の成果物には、スキル waiso-for-docs の型の必須の項目と、Docs の規則も適用される。waiso-for-management は、waiso-auth に次のものを追加する。

- MG の成果物の型
- MG のテスト
- MG の工程の表と、テーラリングの表
- タスクの計画 TPL を記録に追加するツール waiso_plan と、タスクを作業中にする条件

スキル waiso-auth には、次の手順がある。

- 成果物の型の決定の方法
- 判定の値
- 所見の分類と扱い
- 提出の条件
- レビューを通る条件

規格の一覧、和訳、用語集、規則の表を参照する手順は、スキル waiso にある。

パスは全て、WASo-JP のリポジトリーのルートからの相対パスである。設計の理由は、次のファイルにある。

- docs/waiso-auth/management/formalization.md：MG のプロファイルの規格、成果物の型、工程の列、テーラリング、成果物と成熟度
- docs/waiso-auth/management/checks.md：計画の式、13 個のテスト、計画を修正する手順
- docs/waiso-auth/management/rules.md：規則、既定の値、成果物が記載するしきい値と計算の値、レビューの合格基準
- docs/waiso-auth/management/process.md：MG の工程と成果物の表
- docs/waiso-auth/management/design.md：パッケージの設計、計画のデータ、TPL の形、テーラリングの表
- docs/waiso-auth/decisions/docs-management-math.md の決定 50、53、55、56、57：規格、親の分野、レビューの列、TPL、成果物が記載する値
- docs/waiso-auth/decisions/rule-tables-and-vocabulary.md の決定 75：判定者

実装は src/WAISO-harness/waiso_for_management にある。モジュールの一覧は、src/WAISO-harness/waiso_for_management/README.md にある。サブエージェントは、src/WAISO-harness のファイルを変更しない。

## 略語

| 略語 | 元の用語 |
|---|---|
| MG | マネジメント（Management）のプロファイル |
| ConOps | 運用構想書（Concept of Operations） |
| SEMP | システムズエンジニアリングの管理の計画（Systems Engineering Management Plan） |
| PMP | プロジェクトの管理の計画（Project Management Plan） |
| WBS | 作業分解構成（Work Breakdown Structure） |
| WPD | 作業パッケージの記述（Work Package Description） |
| SAMP | 戦略的なアセット管理の計画（Strategic Asset Management Plan） |
| TPL | タスクの計画（Task Plan）。管理システムが出力する .plan.json のファイル |
| MSPDI | Microsoft Project Data Interchange。Microsoft Project の XML の形式 |
| XER、PMXML | Primavera P6 のエクスポートの形式（XER）と、Primavera P6 の XML の形式（Primavera Project Management XML） |
| FRR、LRR | 飛行準備レビュー（Flight Readiness Review）、打ち上げ準備レビュー（Launch Readiness Review） |
| MPXJ | 日程のファイルを読み込むライブラリー |
| CPM | クリティカルパス法（Critical Path Method） |
| EVM | 出来高管理（Earned Value Management） |
| BAC | 完成時の総予算（Budget at Completion） |
| BCWS | 計画価値（Budgeted Cost of Work Scheduled） |
| BCWP | 出来高（Budgeted Cost of Work Performed） |
| ACWP | 実コスト（Actual Cost of Work Performed） |
| CPI | コスト効率指数（Cost Performance Index） |
| SPI | スケジュール効率指数（Schedule Performance Index） |
| TCPI | 残作業効率指数（To-Complete Performance Index） |
| ES、EF、TF | CPM の最も早い開始の時刻（Early Start）、最も早い終了の時刻（Early Finish）、総余裕（Total Float） |
| EAC | 完成時の総コストの見積り（Estimate at Completion） |
| JCL | コストと日程の同時信頼水準（Joint Cost and Schedule Confidence Level） |
| RID | レビューの指摘（Review Item Discrepancy） |
| ECSS | 欧州宇宙標準化協力機構（European Cooperation for Space Standardization） |
| LLM | 大規模言語モデル（Large Language Model） |
| JSON | データの交換の形式（JavaScript Object Notation） |
| GUI | グラフィカルユーザーインターフェース（Graphical User Interface）。管理 GUI は、ブラウザーで開く管理システムの GUI である |
| API | アプリケーションプログラミングインターフェース（Application Programming Interface）。管理システムが HTTP で受け付ける要求の仕様 |

## 成果物の型

MG の成果物の型と、型の決定の方法は、次のとおりである（src/WAISO-harness/waiso_for_management/\_\_init\_\_.py の TYPES、SCHEDULE、PLAN と、checks/\_\_init\_\_.py）。

| 型 | 形式 | 決定の方法 | 15289 の型 |
|---|---|---|---|
| ConOps | qmd | YAML の type | 記述 |
| SEMP、PMP | qmd | YAML の type | 計画 |
| 製品の木、WBS、WPD | qmd | YAML の type | 記述 |
| コストの見積りの報告、日程の進捗の報告、コストと工数の報告 | qmd | YAML の type | 報告 |
| リスク管理の方針、リスク管理の計画、リスク評価の報告 | qmd | YAML の type | 方針、計画、報告 |
| SAMP、プログラムのロードマップ | qmd | YAML の type | 計画 |
| レビューの決定の記録 | qmd | YAML の type | 記録 |
| 日程 | MSPDI（.xml）、XER（.xer）、PMXML（.xml） | 拡張子が .xer か、拡張子が .xml で根の要素が Project か APIBusinessObjects | 計画 |
| タスクの計画 | JSON | 名前の末尾が .plan.json である | 計画 |

qmd の成果物の type には、MG の型と 15289 の型の両方を記載する（決定 53）。例えば、PMP の type の値は「PMP、計画」である。

## 計画のデータ

テストは、日程のファイルと TPL を、同じ計画 $\mathcal{P} = (A,\ E_{\mathcal{P}},\ h,\ d,\ \rho,\ b)$ として読み込む（src/WAISO-harness/waiso_for_management/plan.py）。時刻と所要時間の単位は、TPL では秒、日程では日である。

日程のファイルは、MPXJ（mpxj 16.10.0）で読み込む。MPXJ は Java の実行環境を使用する。Java がないとき、管理システムは日程のファイルを読み込めず、判定の値は情報不足になる。

### TPL の形

TPL は、名前の末尾が .plan.json の JSON のファイルで、次の最上位のキーを有する（docs/waiso-auth/management/design.md「TPL の形」）。

| キー | 値 |
|---|---|
| type | タスクの計画 |
| start、finish | 開始と終了のマイルストーンのタスクの ID |
| tasks | タスクの列。各要素は task、d（lo、ml、hi の三点見積り）、resources、budget、account、parent、actual を有する |
| edges | 辺の列。各要素は pred、succ、kind（FS、SS、FF、SF）、lag を有する |
| limits | 資源の最大値。既定は agents = 20 |
| t_star | 計画した終了の時刻 $T^{*}$ |
| parent_plan | 上の水準の日程のファイルのパス。mg-vertical-trace が使用する |
| actions | 資源を移す処置の列。各要素は、作業の ID（activity）と処置を有する |
| parameters、thresholds、results | 節「しきい値と計算の値」の欄と同じキー |

### qmd の欄

qmd の成果物では、テストが次の YAML の欄を読み込む。

| 型 | 欄 |
|---|---|
| WBS | elements（id、parent、answers：ECSS-M-ST-10C の附属書 H の 11 個の質問への答え）、schedule（日程か TPL のパス） |
| コストと工数の報告 | evm（BAC、BCWS、BCWP、ACWP と、作業ごとの値の列 activities：id、spi）、actions |
| 日程の進捗の報告 | milestones（id、reports：報告日と計画日の組の列、trend：遅延か前倒し）、actions |
| リスク評価の報告 | risks（id、likelihood：A〜E、severity：1〜5、accepted） |
| レビューの決定の記録 | review、decision、rids（id、severity、state）、jcl_reason |
| SEMP、コストの見積りの報告 | parameters と、results の WR-14（JCL の値と records） |

## SEMP、日程、TPL

### SEMP

SEMP は、計画ごとに決定される計算の値を記載する。キーは、次の 6 個である（節「しきい値と計算の値」）。

- kappa
- jcl_distribution
- jcl_samples
- jcl_seed
- replan_max
- launch

人間は、SEMP を承認するときに、この 6 個の値も承認する。テストは、$\kappa$（kappa）と $\lambda$（launch）に、承認した SEMP の値を使用する。

$\lambda = 0$ は、計画の対象に打ち上げがないことを表す。$\lambda = 0$ の計画では、FRR と LRR を開かない。

テーラリングの表は、成果物の記号とレビューの組ごとに、値 $x(\delta, k)$ を有する（節「テーラリングの表」）。人間が値を記載していない組の値は、$\lambda$ で決定される（決定 55）。

- $\lambda = 0$：FRR と LRR の列で $x(\delta, k) = 1$（除外）、ほかの列で 0
- $\lambda = 1$ か、承認した SEMP がない：全ての列で 0

### 日程

日程のファイルには、次の CPM のテストが適用される。

- mg-acyclic
- mg-logic
- mg-critical-path
- mg-float
- mg-resource-load
- mg-vertical-trace

規則 WR-5〜WR-7 のしきい値は、日程の進捗の報告に記載する。日程の進捗の報告は、日程のファイルを記録に挙げ、YAML のヘッダーにしきい値を記載する（rules.md「規則のしきい値」）。

### TPL

TPL は、管理システムが、タスクの記録から .work/waiso-auth/tasks/ に出力する。計画を記載したライターは、しきい値を JSON の thresholds に、計算の値を JSON の parameters に記載する。

1. `waiso_plan(path)` で、TPL を読み込み、タスクの記録に追加する。辺に閉路があれば、管理システムは TPL を拒否し、記録を変更しない。
2. 管理システムは、次の二つを確認してから、タスクを作業中にする。どちらかが成り立たないとき、タスクは作業中にならず、理由が返る。
   - 先行のタスクが全て完了である
   - 出力した TPL の審査で、差戻しの所見がない
3. 人間は、管理 GUI の「タスクの計画」のビューで、各タスクの ES、EF、TF と、TPL の所見を確認する。API は GET /api/waiso-for-management/plan?session= である。

### 計画を修正する手順

ライターが計画の案を提出し、審査が合否を決定する（checks.md「計画を修正する手順」）。$\mathrm{accept}(\mathcal{P}) \iff \mathrm{submit}(\mathcal{P})$ である。

1. ライターが、案 $\mathcal{P}$ を記載する。
2. `waiso_check` で審査する。$\mathrm{submit}(\mathcal{P})$ が真なら、計画は受理される。
3. 偽なら、ライターは、所見（違反した作業の ID と値）で計画を修正し、手順 2 から繰り返す。
4. 修正の回数が replan_max に達したら、計画と所見を人間に提出する。

受理した後も、実績が追加されるごとに計画を審査する。次のどちらかが成り立つと、計画は「要更新」になる。

- WR-8、WR-11、WR-12、WR-14 の所見がある
- 作業中のタスクの経過時間が、所要時間の悲観の値を超える

「要更新」になった計画は、修正の回数 0 から手順 1 を繰り返す。

## テスト

1. `waiso_check(path, target, domain="MG")` を呼ぶ。path は、リポジトリーのルートからの相対パスである。
2. 結果の所見を、スキル waiso-auth の「審査」の手順で参照し、成果物を修正する。
3. 手順 1 から繰り返す。

### テストの一覧

MG のテストは、次の表のとおりである（src/WAISO-harness/waiso_for_management/checks/\_\_init\_\_.py）。規則の表の「テスト」の列が、この名前を指す。パラメーターの列は、テストの関数が規則のパラメーターから読み込むキーである。

| テスト | 対象の型 | 違反の条件と kind | パラメーター |
|---|---|---|---|
| mg-acyclic | 日程、タスクの計画 | 作業の辺に閉路がある（cycle） | なし |
| mg-logic | 日程、タスクの計画 | 開始以外の作業に先行がない（no-predecessor）、終了以外の作業に後続がない（no-successor）、入る辺が全て FF か SF である（dangling-start）、出る辺が全て SS か SF である（dangling-finish） | なし |
| mg-critical-path | 日程、タスクの計画 | 開始から終了まで、総余裕 0 の作業がつながらない（broken-path） | なし |
| mg-float | 日程、タスクの計画 | metric の値を 1 行で返す。比べ方は、成果物が記載したしきい値による | metric：tf（総余裕の最大値。既定）、constraints（日付の制約の数）、lags（0 でないラグの数） |
| mg-resource-load | 日程、タスクの計画 | 資源の使用量が、limits の最大値を超える時刻がある（overload） | limits：資源 → 最大値。TPL の limits より小さい値が効く |
| mg-vertical-trace | 日程、タスクの計画 | 上の作業と子の作業の間で、次のどれかが成り立つ。<br>・子の開始が上の開始より前（start）<br>・子の終了が上の終了より後（finish）<br>・子の予算の合計 × $\kappa$ が上の予算を超える（budget）<br>上の作業がないときは情報不足 | なし。上の作業は、次のどちらかである。<br>・作業の parent が指す作業<br>・TPL の parent_plan が指す日程で、作業の account が指す作業 |
| mg-wbs-cover | WBS | 作業の WBS のコードが作業パッケージにない（uncovered-activity）、作業パッケージに作業がない（empty-package） | なし |
| mg-split | WBS | 作業パッケージの「はい」の数 $s$ が split_yes 以上である（split）。split_no < $s$ < split_yes の行は、判定の値が人の確認になる。計算の値を評価の後に記載した（parameter-late） | なし。split_yes と split_no は WBS の parameters |
| mg-evm | コストと工数の報告、タスクの計画 | TCPI − CPI > 0.05（tcpi）、SPI が [0.90, 1.10] の外で、actions に処置がない作業がある（spi）、EAC の式を評価の後に記載した（parameter-late）。metric が cpi のときは、CPI を 1 行で返す（cpi） | metric |
| mg-jcl | タスクの計画、SEMP、コストの見積りの報告 | JCL が下限を下回る（jcl-floor）。JCL が目標を下回り、jcl_reason を記載したレビューの決定の記録がない（jcl-reason）。計算の値を評価の後に記載した（parameter-late） | floor（既定 0.50）、target（既定 0.70） |
| mg-risk-index | リスク評価の報告 | 受け入れたリスクの指標が、受け入れない指標である（risk） | unacceptable：受け入れない指標の列（既定 E4、E5、D5） |
| mg-items | MG の qmd の型 | 必須の項目がない（missing-field、missing-section、empty-section）。日程の進捗の報告では、計画日の傾きの符号と trend が合わない（trend） | yaml：YAML の欄の列。names：キー → 見出しの名前の列 |
| mg-gate | レビューの決定の記録 | 重大な RID が閉じていない（open-rid）、decision が 5 個の選択肢のどれでもない（no-decision） | なし |

mg-jcl は、TPL では、jcl_distribution、jcl_samples、jcl_seed で標本を作成して JCL を推定する。qmd では、results の WR-14 の value を読み込む。mg-jcl は、成果物のディレクトリーから親へたどり、jcl_reason を有するレビューの決定の記録を探す。

レビューの決定の decision には、ISO/IEC/IEEE 24748-1 の表 1 の 5 個の選択肢のどれかを記載する。文字列は、src/WAISO-harness/waiso_for_management/checks/documents.py の DECISIONS の値と一致させる（rules.md「レビューの合格基準と決定」）。

### 判定者

判定者は、決定 75 に従う。規則の判定者は、原則としてエディター（L）である。判定者を人間（H）にする規則は、エディターでは判定できない理由がある規則である。

- テストで判定できる規則の判定者は、プログラムのテスト（P）である。
- テストを有しない規則と、テストの行を候補にする規則の判定者は L である。エディターは、ライターが `waso_review` を受けるときに、これらの規則を判定する。
- mg-split の中間の行は、規則の判定者が P でも、判定の値が人の確認になる。人間が、管理 GUI の「所見」のビューで決定する。

2026-11-30 の規則の表（docs/waiso/rules/management/）では、MG の規則は 85 個で、判定者は P が 74 個、L が 11 個である。判定者が H と LH の規則はない。

## しきい値と計算の値

出典のあるしきい値 $\Theta^{0}_{\text{MG}}$ は、次のとおりである（rules.md「既定の値と、成果物が書くしきい値と、計算の値」）。人間が規則を承認した後に、テストがこの値を使用する。

| しきい値 | 値 |
|---|---|
| 先行のない作業と後続のない作業の数 | 0 |
| TCPI − CPI | 0.05 以下 |
| SPI の範囲 | 0.90 以上 1.10 以下。外の作業には、資源を移す処置を求める |
| JCL | 0.70 以上。最小値は 0.50 |
| 受け入れないリスクの指標 | E4、E5、D5 |
| 同時に動くサブエージェントの数 $R_{\mathrm{agents}}$ | 20 |

### 成果物が記載するしきい値

次の 4 個の規則は、出典にしきい値がなく、パラメーターの threshold が artifact である（決定 42、57）。ライターは、評価の前に、YAML のヘッダー（TPL では JSON の最上位）に thresholds と results の欄を記載する。

| 規則 | 量 | 比べ方 |
|---|---|---|
| WR-5 | 総余裕の最大値 | 小なりイコール（<=） |
| WR-6 | 日付の制約の数 | 小なりイコール（<=） |
| WR-7 | ラグの数 | 小なりイコール（<=） |
| WR-13 | CPI の最小値 | 大なりイコール（>=） |

| 欄 | 値 |
|---|---|
| thresholds の規則の ID | value（しきい値）、written（記載した日時） |
| results の規則の ID | value（成果物が記載した値）、records（記録のファイルの相対パスの列）、evaluated（評価を開始した日時） |

written が evaluated より前でないとき、判定の値は違反になる。同じ日付で、どちらかが日付だけのときは、前でないとみなす。同じ日に記載するときは、時刻まで記載する。

### 成果物が記載する計算の値

計算の値は、YAML のヘッダーの欄 parameters に記載する。TPL では、JSON の最上位のキー parameters に記載する。各キーは、value（値）と written（記載した日付）を有する（src/WAISO-harness/waiso_for_management/parameters.py の CONDITIONS）。

| キー | 記載する成果物 | 使用する規則と手順 | 値の条件 |
|---|---|---|---|
| kappa | SEMP | WR-9、WR-44 | 0 より大きい数 |
| eac | コストと工数の報告、TPL | WR-11 | ACWP、BAC、BCWP、CPI、SPI を変数に有する式の文字列 |
| jcl_distribution | SEMP、コストの見積りの報告、TPL | WR-14 | triangular |
| jcl_samples | SEMP、コストの見積りの報告、TPL | WR-14 | 1 以上の整数 |
| jcl_seed | SEMP、コストの見積りの報告、TPL | WR-14 | 0 以上の整数 |
| replan_max | SEMP、TPL | 計画を修正する手順 | 1 以上の整数 |
| launch | SEMP | テーラリングの表の値 | 0 か 1 |
| split_yes、split_no | WBS | WR-16 | 整数で、0 ≤ split_no < split_yes ≤ 11 |

値を使用する規則の判定の値は、次のとおりである。

- value か written がないか、値が値の条件を満たさない：情報不足
- written が評価の日付より後である：違反
- それ以外：テストの式による値

評価の日付は、規則の ID ごとの results に記載した evaluated である。その欄がないときは、最上位の evaluated を使用する。

## 工程

1. `waso_organize_plan(root, model="waiso-management")` で、プロジェクトを MG の工程の表に登録する。
2. docs/waiso-auth/management/process.md の「成果物の表」で、各成果物を提出するレビューと、求める成熟度を参照する。
3. テーラリングの表で、レビューに該当しない成果物を除外する。
4. 成果物の状態を、スキル waiso-auth の「工程とレビュー」の手順で進める。

### レビュー

MG の工程の列は、ECSS-M-ST-10C の 4.4.3 の 13 個のレビューである（決定 55。src/WAISO-harness/waiso_for_management/\_\_init\_\_.py の REVIEWS）。

| 略語 | レビュー | 段階 |
|---|---|---|
| MDR | ミッション定義レビュー | 0 |
| PRR | 予備要求レビュー | A |
| SRR | システム要求レビュー | B |
| PDR | 基本設計レビュー | B |
| CDR | 詳細設計レビュー | C |
| QR | 適格性確認レビュー | D |
| AR | 受入れレビュー | D |
| ORR | 運用準備レビュー | D |
| FRR | 飛行準備レビュー | E |
| LRR | 打ち上げ準備レビュー | E |
| CRR | 試運転の結果のレビュー | E |
| ELR | 運用終了レビュー | E |
| MCR | ミッション終了レビュー | F |

ほかの分野のレビュー SRR〜ORR は、MG の同じ略語のレビューに対応する。

### 成果物の表

成果物の表は 13 行である。ほかの分野の表に共通の 11 行（SYRS、SDP、REVP、VERP、ARCH、VERR、ACCP、USRD、MNTP、DOCL、HDR）は、MG の表にない（docs/waiso-auth/management/process.md「共通の行」）。

| 記号 | 成果物 | 15289 の型 |
|---|---|---|
| CONOPS | 運用構想書（ConOps） | 記述 |
| SEMP | システムズエンジニアリングの管理の計画（SEMP） | 計画 |
| PMP | プロジェクトの管理の計画（PMP） | 計画 |
| PT | 製品の木 | 記述 |
| WBS | 作業分解構成（WBS） | 記述 |
| WPD | 作業パッケージの記述（WPD） | 記述 |
| SCH | 日程 | 計画 |
| CER | コストの見積りの報告 | 報告 |
| RPOL | リスク管理の方針 | 方針 |
| RMP | リスク管理の計画 | 計画 |
| RAR | リスク評価の報告 | 報告 |
| SAMP | 戦略的なアセット管理の計画（SAMP） | 計画 |
| REVD | レビューの決定の記録 | 記録 |

次の 4 個の成果物は、成果物の表にない。どのレビューも、これらの成果物に成熟度を求めない。MG のテストは、ファイルが変更されるごとに適用される。

| 記号 | 成果物 |
|---|---|
| PRG | 日程の進捗の報告 |
| CMR | コストと工数の報告 |
| ROAD | プログラムのロードマップ |
| TPL | タスクの計画 |

### テーラリングの表

テーラリングは、規格の要求を見直し、要求ごとにプロジェクトで適用するかどうかを表に記載する手続である（ECSS-E-ST-40C Rev.1 の附属書 S.1）。$x(\delta, k) = 1$ は、成果物 $\delta$ をレビュー $k$ に提出する要求をテーラリングで外すことを表す。このとき、その列で $\delta$ は除外になる。

- 人間は、管理 GUI の「テーラリングの表」のビューで、$x(\delta, k)$ と理由を変更する。
- API は、GET /api/waiso-for-management/tailoring?root= と、POST /api/waiso-for-management/tailoring（本文 {root, code, review, tailored_out, reason}）である。
- 管理システムは、$x = 1$ の列を除いて、各行の求める成熟度を再計算する。REVD の成熟度は、全ての列で Baseline である。
