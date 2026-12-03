# math：waiso-for-math の設計の一覧

## 範囲

このディレクトリーには、数学の成果物を審査するプロファイル waiso-for-math の設計を置く。次の事項は、[decisions/docs-management-math.md](../decisions/docs-management-math.md) の決定による。

- プロファイルの規格：決定 51、52
- 親のプロファイル：決定 54。親は waiso-for-software である
- 美しさの評定の扱い：決定 58
- 形式の証明がない定理の扱い：決定 59

ソースは、Python のパッケージ src/WAISO-harness/waiso_for_math である。その場所を規定するのは、決定 24 と、[formalization/tree.md](../formalization/tree.md)「依存の木と部分の場所」の表である。パッケージのモジュールの構成は、[design.md](design.md) にある。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [decisions/docs-management-math.md](../decisions/docs-management-math.md) | 決定 49〜60 |
| [profiles/generalization-docs-management-math.md](../profiles/generalization-docs-management-math.md) | 3 個のプロファイルを追加するときの一般化 |
| [survey/math-standards.md](../survey/math-standards.md) | 調査 math-standards |

## 略語

| 略語 | 元の用語 |
|---|---|
| SMT | Satisfiability Modulo Theories。理論付きの充足可能性 |
| SOS | 二乗和（sum of squares） |
| THM | 成果物「定理と証明の対応の記録」 |
| API | Application Programming Interface |
| H1〜H6 | ハーネスの変更の番号。TMB-SDP「ハーネスの変更が必要な点」の番号である |
| TMB-SDP | ツイ数幾何と Common を改訂する開発の計画（Software Development Plan）。[sdp.qmd](../../../../common_lang_works/docs/math/process/plans/sdp.qmd) にある |

## ファイル

識別番号は、docs/waiso-auth を起点にしたパスである。改訂は、各ドキュメントにある表「変更の履歴」の行数である。

| 識別番号 | 題名 | 改訂 | 種類 | 内容 |
|---|---|---|---|---|
| math/README.md | math：waiso-for-math の設計の一覧 | 7 | 一覧 | このディレクトリーのファイルの一覧 |
| [math/formalization.md](formalization.md) | プロファイル Math の定式化 | 4 | 定式化 | プロファイル Math の式。次の節から成る。<br>・Scope<br>・References<br>・Glossary<br>・Notation for description<br>・規格<br>・Software との関係<br>・成果物の形式と型<br>・テスト<br>・正しさと美しさ<br>・定理と形式の証明<br>・しきい値<br>・工程と成果物<br>・確認する点<br>・Change history |
| [math/checks.md](checks.md) | Math の検査と規則の候補 | 3 | 定式化 | 次の事項を記載する。<br>・8 個の検査の入力<br>・指摘の種類<br>・判定の式<br>・28 個の規則の候補（WT-1〜WT-28） |
| [math/design.md](design.md) | waiso_for_math の設計 | 3 | 設計 | パッケージ waiso_for_math の設計。次の節から成る。<br>・モジュールの構成<br>・既にあるコードとの接続<br>・検査ごとの設計<br>・定理の文の承認の画面<br>・試験の設計<br>・実装で決定された点 |
| [math/design-tests.md](design-tests.md) | waiso_for_math の試験の設計 | 1 | 試験の設計 | design.md の設計の試験。次の節から成る。<br>・検査ごとの試験<br>・WT-17 と型の試験 |
| [math/design-branches.md](design-branches.md) | ハーネスの変更 H6（形式の文の承認を全ての枝に広げる変更）の設計 | 3 | 設計 | 次の 3 個を、全ての枝に広げる設計。<br>・定理の形式の文の出力<br>・承認<br>・検査 math-theorems<br>次の節から成る。<br>・枝の種類<br>・THM の行<br>・枝ごとの文の出力<br>・math-theorems の判定<br>・H1〜H5 のアダプターに求める条件<br>・モジュールの変更<br>・API と、ビュー「定理の文」 |
| [math/design-branches-printers.md](design-branches-printers.md) | ハーネスの変更 H6 の設計：系統ごとの形式の文の出力 | 2 | 設計 | 4 系統で形式の文を出力する方法。系統ごとの節は、次のとおりである。<br>・Rocq<br>・Isabelle<br>・SMT<br>・SOS |
| [math/design-branches-tests.md](design-branches-tests.md) | ハーネスの変更 H6 の試験の設計 | 1 | 試験の設計 | H6 の試験。次の節から成る。<br>・入力<br>・枝の種類ごとの試験<br>・共通の試験 |
| [math/process.md](process.md) | Math の工程と成果物の表 | 1 | 工程の表 | Math の 21 行の成果物の表。Math の 8 行の値と理由を記載し、残りの 13 行は Software の表の行を記号で引く。次の節から成る。<br>・表の読み方<br>・Software の表の行<br>・成果物の表<br>・レビューと成熟度を選択した理由<br>・確認する点 |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-28 | 最初の版 |
| 2026-11-28 | ファイルの表に、題名、改訂、種類の列を追加した |
| 2026-11-28 | formalization.md の節の一覧から「ほかのファイルへの変更」を除いた。checks.md の行に、規則の ID の範囲を記載した |
| 2026-11-28 | design.md の行を追加した。ソースのディレクトリーの文を、tree.md と design.md を引く文に修正した |
| 2026-11-28 | process.md の行を追加した。範囲の文が引く決定のファイルを、decisions/docs-management-math.md にした |
| 2026-11-28 | design.md を実装に合わせて改訂したので、ファイルの表の design.md の行とこのファイルの行で、改訂の値を更新した。レビューの指摘に従い、design.md の行の節の名前を design.md の見出しに合わせ、checks.md の行の並びを箇条書にした。表記のルールに従い、「からなる」を「から成る」にした |
| 2026-12-02 | 次の 4 本のファイルの行を追加した。<br>・design-branches.md<br>・design-branches-printers.md<br>・design-branches-tests.md<br>・design-tests.md<br>このファイルの行が 2 行あったので、1 行にした。識別番号の起点を docs/waiso-auth にした。節「略語」を追加した。次のファイルの改訂の値を更新した。<br>・formalization.md<br>・checks.md<br>・design.md |
