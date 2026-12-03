# MG の日程と WBS の規則の表

## 範囲

このファイルは、MG の 14 個の規則を収録する。対象は、次の型の成果物である。

- 日程、タスクの計画
- WBS、WPD
- 日程の進捗の報告（日程のしきい値を記載する）

12 個はプログラムが判定し、2 個はエディターが判定する。表の形と記述の規則は [../README.md](../README.md) に、MG の規則の表の一覧、意図した結果、略語は [README.md](README.md) にある。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [README.md](README.md) | MG の規則の表の一覧、意図した結果、判定者の決定の方法、略語 |
| [management/checks.md](../../../waiso-auth/management/checks.md) | 計画 $\mathcal{P}$ の式、クリティカルパス法（CPM）、テストの $\psi_q$ |
| [management/rules.md](../../../waiso-auth/management/rules.md) | 元にした行、$\Theta^{0}_{\text{MG}}$、$\Theta^{\varnothing}_{\text{MG}}$、値を使用する規則の判定の式 |
| [formalization/review.md](../../../waiso-auth/formalization/review.md) | しきい値を成果物が記載する規則の欄と判定の式 |

## 規格と、規則を立てた範囲

| 規格 | 版 | 規則を立てた範囲 | 原文のユニット |
|---|---|---|---|
| GAO-16-89G | 2015-12 | 最良の実践 2、5、7、附属書 VI | best-practice-2、best-practice-5、best-practice-7、appendix-vi |
| GAO-20-195G | 2020-03 | 序文 | preface |
| ECSS-M-ST-10C Rev.1 | 2009-03-06（Rev.1） | 附属書 C.2.1、附属書 H | C.2.1、annex-h |
| ECSS-M-ST-60C | 2008-07-31 | 5.2.1 | 5.2 |

版は src/WAISO-harness/data/standards.tsv の版である。どの規格も、発行元が全文を無料で公開している。原文のユニットは .work/units/waiso/ にある。水準は、どの規則も本文である。規則の列は、根拠の箇条の原文の文である。

## 規則を立てていない範囲

次の 2 個は、management/checks.md の 13 個のテストに判定がないので、規則を立てていない。

- 開始から終了への依存（SF）を使用しないこと（GAO-16-89G の最良の実践 2 のチェックリスト）
- 要約の作業に論理の辺を付けないこと（最良の実践 2 の節「Summary Logic」）
## 規則の表

テストの「作業」は、計画 $\mathcal{P}$ の作業 $a \in A$ で、日程では activity、タスクの計画ではタスクである（management/checks.md「計画」）。

| ID | 規格 | 箇条 | 水準 | 範囲 | 対象 | テスト | 規則 | パラメーター | 判定者 | 分野 | 重大 | 件数 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WR-1 | GAO-16-89G | 最良の実践 2 | 本文 | S | 日程、タスクの計画 | mg-acyclic | Circular logic creates an endless loop of work: an activity cannot have its successor also be its predecessor. | {} | P | MG | 1 | なし |
| WR-2 | GAO-16-89G | 最良の実践 2 | 本文 | S | 日程、タスクの計画 | mg-logic | Each activity's start date--other than the start milestone--should be driven by a predecessor activity, and each activity's finish date--other than the finish milestone--must drive a successor activity's start or finish. | {"kinds": ["no-predecessor", "no-successor", "dangling-start", "dangling-finish"]} | P | MG | 0 | 3 |
| WR-3 | GAO-16-89G | 最良の実践 2 | 知識 | F | 日程、タスクの計画 | mg-logic | Any activity that is missing predecessor or successor logic--besides the start and finish milestones--is clearly justified in the schedule documentation. | {"kinds": ["no-predecessor", "no-successor", "dangling-start", "dangling-finish"]} | L | MG | 0 | 3 |
| WR-4 | GAO-16-89G | 附属書 VI | 本文 | S | 日程、タスクの計画 | mg-critical-path | This sequence of activities should be straightforward, continuous, and the same as the critical path--defined by zero total float--in the absence of date constraints. | {} | P | MG | 1 | なし |
| WR-5 | GAO-16-89G | 最良の実践 7 | 本文 | S | 日程の進捗の報告、タスクの計画 | mg-float | Therefore, any activities that appear to have a great amount of float should be examined for missing or incomplete logic. | {"threshold": "artifact", "compare": "<=", "tolerance": 0, "metric": "tf"} | P | MG | 0 | なし |
| WR-6 | GAO-16-89G | 最良の実践 2 | 本文 | S | 日程の進捗の報告、タスクの計画 | mg-float | Date constraints should be minimized because they restrict the movement of activities and can cause false dates in a schedule. | {"threshold": "artifact", "compare": "<=", "tolerance": 0, "metric": "constraints"} | P | MG | 0 | なし |
| WR-7 | GAO-16-89G | 最良の実践 2 | 本文 | S | 日程の進捗の報告、タスクの計画 | mg-float | Lags, like date constraints, must be used judiciously. | {"threshold": "artifact", "compare": "<=", "tolerance": 0, "metric": "lags"} | P | MG | 0 | なし |
| WR-8 | GAO-16-89G | 附属書 VI | 本文 | S | 日程、タスクの計画 | mg-resource-load | Overallocated resources and unrealistic resource units should be a cause for concern. | {"limits": {"agents": 20}} | P | MG | 1 | なし |
| WR-9 | GAO-16-89G | 最良の実践 5 | 本文 | S | 日程、タスクの計画 | mg-vertical-trace | The schedule should also be vertically traceable--that is, varying levels of activities and supporting subactivities can be traced. | {"kinds": ["start", "finish"]} | P | MG | 1 | なし |
| WR-44 | GAO-20-195G | 序文 | 知識 | S | 日程、タスクの計画 | mg-vertical-trace | For the purposes of this Guide, a cost estimate is the summation of individual cost elements, using established methods and valid data, to estimate the future costs of a program, based on what is known today. | {"kinds": ["budget"], "parameters": ["kappa"]} | P | MG | 1 | なし |
| WR-10 | ECSS-M-ST-10C Rev.1 | C.2.1 | 本文 | S | WBS、WPD | mg-wbs-cover | All defined work-packages together shall cover the total work scope. | {"kinds": ["uncovered-activity"]} | P | MG | 1 | なし |
| WR-43 | ECSS-M-ST-60C | 5.2.1 | 知識 | S | WBS、WPD | mg-wbs-cover | The baseline schedule is coherent with the agreed product tree and describes the flow of the work as defined in the WBS. | {"kinds": ["empty-package"]} | P | MG | 1 | なし |
| WR-16 | ECSS-M-ST-10C Rev.1 | 附属書 H | 本文 | S | WBS | mg-split | If most of the questions can be answered YES, then the WBS element analyzed should be decomposed. | {"parameters": ["split_yes", "split_no"]} | P | MG | 0 | 3 |
| WR-85 | ECSS-M-ST-10C Rev.1 | 附属書 H | 知識 | F | WBS | mg-split | If the answers are approximately 50/50, then additional judgment is needed. | {"parameters": ["split_yes", "split_no"]} | L | MG | 0 | 3 |

範囲が S の規則のテストは、MG のテストのパッケージを作成するまで、[management/checks.md](../../../waiso-auth/management/checks.md) が規定する。WR-3 のテスト mg-logic は、エディターが判定する候補の作業を集める。

## 判定者、重大、件数の理由

WR-3 と WR-85 以外の規則は、範囲が S で、[WAISO-Auth の generalization.md](../../../waiso-auth/generalization.md)「判定者の分類の方法」の P の条件を満たす。判定に必要なデータは、日程のファイル、タスクの計画、WBS にある。そのため、これらの規則の判定者の理由の列は「なし」にした。WR-3 と WR-85 の判定者は、原則のとおり L である（[README.md](README.md)「判定者の決定の方法」）。

| ID | 判定者の理由 | 重大の理由 | 件数の理由 |
|---|---|---|---|
| WR-1 | なし | 循環があると、前進と後退の計算が終了せず、作業の日付を予測できない。 | 1 個の循環で全体の日付が決定されないので、件数で上げる必要がない。 |
| WR-2 | なし | 開始日を決定する先行がない作業や、終了日で決定される後続がない作業があっても、ほかの作業の日付は計算できる。最良の実践 2 は、理由を記録した例外を認める。 | 論理の記載漏れは、日程の作業ごとに 1 件出る。3 件以上あれば、日程を作成する手順の誤りと判断する。 |
| WR-3 | 理由が日程のドキュメントに明確に記載されているかは、文の意味で判定する。エディターは、日程のドキュメントの文字を参照できる。人間を判定者にする理由はない。 | 理由の記載漏れがあっても、作業の日付は計算できる。 | 例外の作業は、日程の作業ごとに 1 件出る。3 件以上の記載漏れは、手順の誤りと判断する。 |
| WR-4 | なし | クリティカルパスがつながらないと、終了の日付を決定する作業が分からず、終了の日付を予測できない。 | クリティカルパスは計画に 1 本なので、件数で上げる必要がない。 |
| WR-5 | なし | 最良の実践 7 は、総余裕の大きい作業について、論理の欠落の調査を求める。違反しても、作業の日付は計算できる。 | テストは、成果物ごとに 1 個の値を返すので、件数で上げる必要がない。 |
| WR-6 | なし | 日付の制約は、日付の予測を固定する。制約の数が多くても、作業の日付は計算できる。 | 理由は WR-5 と同じである。 |
| WR-7 | なし | ラグは、作業の時間を資源のない待ちで表す。ラグの数が多くても、作業の日付は計算できる。 | 理由は WR-5 と同じである。 |
| WR-8 | なし | 使用量が最大値を超えると、計画のとおりに作業を進められない。タスクの計画では、21 体目のサブエージェントの起動が失敗する。 | 1 件の超過で計画が実行できないので、件数で上げる必要がない。 |
| WR-9 | なし | 期間が親に収まらないと、上の水準の日程は、下の水準の計画から予測した日付と合わない。 | 1 件の不一致で上の水準の予測が崩れるので、件数で上げる必要がない。 |
| WR-44 | なし | 予算の和が親を超えると、上の水準の予算で、下の水準の作業を完了できない。 | 理由は WR-9 と同じである。 |
| WR-10 | なし | 作業パッケージに属さない作業には、予算と責任者がない。C.2.1 の e は、作業パッケージが作業の範囲の全体を覆うことを求める。 | 1 件の漏れで作業の範囲の全体が覆われないので、件数で上げる必要がない。 |
| WR-43 | なし | 作業のない作業パッケージについては、日程から完了の日付を予測できない。 | 理由は WR-10 と同じである。 |
| WR-16 | なし | 附属書 H は参考（informative）の附属書である。分解の不足は、費用と進捗の計測を粗くするが、計画の予測を妨げない。 | 分解の不足は、WBS の葉の要素ごとに 1 件出る。3 件以上あれば、WBS を作成する手順の誤りと判断する。 |
| WR-85 | 分解するかは、WBS の要素の記述と、附属書 H の 11 個の質問への答えを照合して判定する。エディターは、WBS の文字を参照できる。人間を判定者にする理由はない。 | 理由は WR-16 と同じである。 | 理由は WR-16 と同じである。 |

## パラメーターの値と根拠

### kinds

management/checks.md は、mg-logic、mg-vertical-trace、mg-wbs-cover の指摘の種類を規定していない。このファイルで、次の種類を規定する。規則ごとに、担当する種類を kinds で指定する（../README.md「表の形」）。

- start-logic（WR-2、WR-3）：開始のマイルストーン以外の作業で、開始日を決定する FS か SS の先行がない作業。先行が全くない作業を含む。
- finish-logic（WR-2、WR-3）：終了のマイルストーン以外の作業で、終了日で決定される FS か FF の後続がない作業。後続が全くない作業を含む。
- dates（WR-9）：management/checks.md「計画」の最初の 2 個の不等式のどちらかが偽になる作業。下の水準の作業が、親の作業の開始日から終了日までの期間に収まらないことを表す。
- budget（WR-44）：同じ節の 3 個目の不等式が偽になる作業。下の水準の作業の予算の和が、親の作業の予算を超えることを表す。
- unassigned-activity（WR-10）：WBS のどの作業パッケージにも属さない日程の作業。
- empty-package（WR-43）：日程の作業が 1 個もない WBS の作業パッケージ。

start-logic と finish-logic の判定は、最良の実践 2 のチェックリストにある、宙に浮いた論理（dangling logic）の 2 項目による。$\Theta^{0}_{\text{MG}}$ の $n_{\mathrm{pred}} = n_{\mathrm{succ}} = 0$ は、start-logic と finish-logic の指摘の数の最大値である。WR-2 では、この 2 個の種類の指摘の数を、プログラムが計数する。WR-3 では、同じ指摘の作業を候補にし、日程のドキュメントに理由があるかを、エディターが判定する。

### WR-5〜WR-7 の threshold、compare、tolerance、metric

- threshold：artifact。最良の実践 2、7 と附属書 VI は、総余裕と、制約の数と、ラグの数について、合否のしきい値を規定しない。そのため、成果物が評価の前に記載する（決定 57）。
- compare：3 個の量は、どれも小さいほど良いので、<= にした。
- tolerance：0。3 個の量は、同じ日程のファイルから CPM と計数で決定され、丸めの誤差がない。
- metric：テスト mg-float が計算する量の名前である。total-float-max は、完了していない作業の総余裕の最大値で、単位はプロジェクトでは日、タスクでは秒である。date-constraints は、完了していない作業に付けた日付の制約の数である。lags は、完了していない作業の間のラグの数である。ラグは、附属書 VI の表 11 のとおり、先行の側と後続の側の一方で計数する。

日程のファイルには YAML のヘッダーがないので、日程のしきい値と値は、日程の進捗の報告が記載する（management/rules.md「規則のしきい値」）。タスクの計画は、JSON の thresholds と results に記載する。

### WR-8 の limits

limits は、資源の名前から最大値 $R_r$ への対応である。テストは、各資源の使用量が、どの時刻でも最大値以下かを判定する。agents の 20 は、Claude Code が同時に実行できるサブエージェントの最大値である（management/checks.md「資源」）。日程の資源の最大値は、日程のファイルにある、資源ごとの最大の単位の値である。

### WR-44、WR-16 の parameters

parameters は、規則が使用する、成果物が記載する計算の値のキーの集合 $\mathrm{par}(q)$ である（management/rules.md の、成果物が記載する計算の値の節）。キーの value の欄か written の欄がないとき、判定の値は情報不足になる。

- kappa：1 トークンの金額 $\kappa$。SEMP が記載する。
- split_yes、split_no：分解するかを決定する「はい」の数 $y^{+}$ と $y^{-}$。WBS が記載する。テストは、WBS の葉の各要素で、附属書 H の 11 個の質問に「はい」と答えた数が $y^{+}$ より小さいかを判定する。WR-16 のテストは、$y^{-} < \sum_k y_k(w) < y^{+}$ の要素を指摘にしない。この要素は、附属書 H が更に判断を求める要素である。management/rules.md は、この要素を人間が判定するとする。版 2 では、この要素の判定を WR-85 にした。WR-85 のテスト mg-split は、この要素を候補として集める。

## 本文で確認する点

このファイルの規則は、どれも水準が本文である。本文で確認する点はない。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-29 | 最初の版 |
| 2026-11-29 | 規則の列を、根拠の箇条の原文の文にした。WR-3 を、論理のない作業の理由の規則にし、判定者を L にした。WR-6、WR-7 の箇条を最良の実践 2 に、WR-43 の規格を ECSS-M-ST-60C に、WR-44 の規格を GAO-20-195G にした。附属書 H の約半々の要素の判定の規則 WR-85 を追加した |
| 2026-11-30 | パラメーターの kinds と metric を、テストの実装（src/WAISO-harness/waiso_for_management/checks/）の出力する名前に合わせた。テスト test_rule_kinds.py で照合する |
| 2026-11-30 | WR-9 と WR-44 の対象から WBS を、WR-10 と WR-43 の対象から日程を除いた。テスト mg-vertical-trace は日程とタスクの計画を、mg-wbs-cover は WBS と WPD の欄 schedule を読む |
