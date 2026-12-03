# ハーネスの変更 H6 の設計記述

## Scope

このドキュメントはハーネスの変更 H6 の設計を規定する。H6 は [TMB-SDP](../../../../common_lang_works/docs/math/process/plans/sdp.qmd)「ハーネスの変更が必要な点」の 6 番目の変更である。ユーザーは H6 を承認した。

このドキュメントは [design.md](design.md) を補う。読み手はコードを書くメインエージェントと設計を承認する人間である。

H6 は、次の 3 個を Lean のブランチから[ブランチの種類の表](../../../../common_lang_works/docs/math/process/formalization/branches.md)の全てのブランチに拡張する。

- 定理の形式の文 $\mathrm{stmt}(t)$ の出力
- 人間の承認 $h^{*}(t)$
- テスト math-theorems

人間は既存の管理 GUI のビュー「定理の文」でブランチごとの文を承認する。この手順は TMB の[決定 7](../../../../common_lang_works/docs/math/process/decisions.md)「翻訳のリークへの対策」に従う。決定 7 は各ブランチの形式の文を人間が管理 GUI で承認することを規定する。API の URL と承認の手順 1〜5（[formalization.md](formalization.md)「定理と形式の証明」）は変えない。

この設計は、次のドキュメントに反映してある。

- design.md
- checks.md「math-theorems」
- formalization.md「定理と形式の証明」
- waiso_for_math の README.md

ツールの動作について確認していない主張には、文の後に「（仮説）」を付ける。

## References

| ドキュメント | 内容 |
|---|---|
| [design.md](design.md) | waiso_for_math の設計 |
| [design-branches-printers.md](design-branches-printers.md) | Rocq、Isabelle、SMT、SOS の系統で文を出力する方法 |
| [design-branches-tests.md](design-branches-tests.md) | この設計のテスト |
| [checks.md](checks.md)「math-theorems」 | 記録の欄と、5 個の kind の条件 |
| [formalization.md](formalization.md) | $\mathrm{accept}(t)$ と承認の手順 1〜5 |
| [software/languages-lean.md](../software/languages-lean.md) | Lean の証明のテストと SARIF の ruleId |
| [TMB-SYRS](../../../../common_lang_works/docs/math/process/plans/syrs.qmd) | 要求 REQ-10〜REQ-13。ブランチの集合、リーク、受理の式 $\alpha(x)$、MBOM の記録 |
| [branches.md](../../../../common_lang_works/docs/math/process/formalization/branches.md) | ブランチの種類と、ブランチが共有するコンポーネント |
| [TMB-VERP](../../../../common_lang_works/docs/math/process/plans/verp.qmd) | REQ-10 の検証と、H6 がない状態のリスク |
| [TMB の decisions.md](../../../../common_lang_works/docs/math/process/decisions.md) | 決定 7「翻訳のリークへの対策」 |
| IEEE 1016-2009 | 見出しの出典。設計の節の見出しには、箇条 5 の設計ビューポイントの名前を英語の原文で使用する |
| ISO/IEC/IEEE 15289:2019 | 見出し Scope、References、Glossary、Notation for description、Change history の出典（7.2） |

## Glossary

| 略語 | 元の用語 |
|---|---|
| API | Application Programming Interface |
| GUI | グラフィカルユーザーインターフェース（Graphical User Interface） |
| THM | 成果物「定理と証明の対応の記録」 |
| SARIF | 静的解析の結果の交換の形式（Static Analysis Results Interchange Format） |
| SMT | Satisfiability Modulo Theories。理論付きの充足可能性 |
| SOS | 二乗和（sum of squares） |
| ML | Isabelle の実装に使用する言語 Standard ML（Meta Language） |
| qmd | Quarto が読み込む Markdown のファイルの形式（Quarto Markdown） |
| JSON | JavaScript Object Notation。証明書と comparator.json の形式 |
| SHA-256 | Secure Hash Algorithm 2 の 256 ビットのハッシュ関数 |
| UTF-8 | Unicode の文字の符号化方式（8-bit Unicode Transformation Format） |
| URL | Web の資源の場所（Uniform Resource Locator） |
| TMB | タスク tarski-mbom の成果物に付ける識別子の接頭辞 |
| H1〜H6 | TMB-SDP「ハーネスの変更が必要な点」の変更の番号 |
| TMB-SDP | ツイ数幾何と Common を改訂する開発の計画（Software Development Plan） |
| TMB-SYRS | ツイ数幾何の改訂の要求仕様（System Requirements Specification） |
| TMB-VERP | ツイ数幾何の改訂の検証の計画（Verification Plan） |
| AFP | Isabelle の Archive of Formal Proofs |
| MBOM | Math BOM。証明が依存する主張とコンポーネントの表（Bill of Materials） |
| REQ-n | TMB-SYRS の要求の番号 |
| FRM | 成果物「定式化のドキュメント」 |
| VERR | 成果物「検証の報告書」（Verification Report） |

## Notation for description

表の最後の 5 行は TMB-SYRS の記号である。

| 記号 | 意味 |
|---|---|
| $\mathfrak{B}$ | ブランチの種類の識別子の集合。節「ブランチの種類」の 10 個 |
| $R(t)$ | THM の行のうち、ラベルが定理 $t$ である行の集合 |
| $b(r)$、$\lambda(r)$ | 行 $r$ のブランチの種類と宣言の名前 |
| $P(r)$、$S(r)$ | 行 $r$ の証明を有するプロジェクトのディレクトリーと、欄 proof が示す SARIF のファイル |
| $\mathrm{Thm}(P)$ | プロジェクト $P$ の comparator.json の theorem_names |
| $\mathrm{stmt}_b(P, \lambda)$ | ブランチの種類 $b$ の方法で出力した、宣言 $\lambda$ の形式の文 |
| $\sigma(r)$、$h^{*}(r)$ | 行 $r$ の承認の状態と、承認した文の SHA-256 |
| $k(r)$ | 行 $r$ に節「行の kind」の 4 個の条件を順に適用したとき、最初に成り立つ条件の kind。どの条件も成り立たないとき $\bot$ |
| $\lambda_i(t)$、$\mathrm{stmt}_i(t)$ | 主張 $t$ に対するブランチ $i$ の宣言の名前と、その宣言の形式の文 |
| $\nu_i$ | ブランチ $i$ のチェッカーの判定。値は合格、不合格、情報不足のどれか |
| $\sigma_i(t)$、$h^{*}_i(t)$ | 主張 $t$ に対するブランチ $i$ の承認の状態（値は案か承認）と、承認した文の SHA-256 |
| $I(t)$、$\alpha(t)$ | 主張 $t$ のブランチの集合と、全てのブランチの受理 |
| $\mathrm{accept}_u(t)$、$c_{\mathrm{leak}}(u)$ | ユニット $u$ の受理と、ユニット $u$ にリークがないことを述べる定理 |

## Information viewpoint

### ブランチの種類

欄 branch の値は次の 10 個で、1 個の値がブランチの表の 1 行に対応する。文を出力する方法は 5 系統ある。同じ系統のブランチは同じ方法で文を出力する。

| branch | ブランチ | 文の出力 | name の値 |
|---|---|---|---|
| lean | Lean の C++ のカーネル | Lean | Lean の宣言の名前 |
| lean4lean | Lean4Lean | Lean | Lean の宣言の名前 |
| nanoda | nanoda_lib | Lean | Lean の宣言の名前 |
| geocoq | GeoCoq | Rocq | Rocq の定数の修飾名 |
| rocq-qe | Rocq で形式化した量化子消去 | Rocq | Rocq の定数の修飾名 |
| rocq | Rocq で自作した定義と補題 | Rocq | Rocq の定数の修飾名 |
| isabelle | Isabelle（AFP Tarskis_Geometry） | Isabelle | 定理の長い名前（理論の名前.名前） |
| z3 | Z3 の nlqsat | SMT | 定理の名前 $t$。ファイルは t.smt2 |
| cvc5 | cvc5 | SMT | 定理の名前 $t$。ファイルは t.smt2 |
| sos | SOS の証明書 | SOS | 定理の名前 $t$。ファイルは t.sos |

Lean の 3 本のブランチは同じ宣言を参照するので、3 本の行の $\mathrm{stmt}$ は同じ文字列になる。Z3 と cvc5 も同じ .smt2 のファイルを参照するので、2 本の行の $\mathrm{stmt}$ は同じである。これは branches.md が規定する翻訳の共有に対応する。

### THM の行の欄

REQ-13 は THM の行とブランチを 1 対 1 で対応させることを求める。欄 theorems の各行は次の欄を有する。

| 欄 | 値 | 省いたとき |
|---|---|---|
| label | Quarto の定理の div のラベル | 省けない |
| document | ラベルを有する qmd のパス | 省ける。判定に使用しない |
| branch | $b(r) \in \mathfrak{B}$ | lean。欄 lean の値を name にする |
| name | $\lambda(r)$ | branch があるとき、省けない |
| project | $P(r)$。記録のディレクトリーからの相対パス | ヘッダーの project |
| proof | $S(r)$。記録のディレクトリーからの相対パス | ヘッダーの proof |
| statement_sha256 | $h^{*}(r)$ | 未承認 |
| status、approved_by、approved | $\sigma(r)$、承認した人、日付 | 未承認 |

ヘッダーの欄 documents は design.md「math-theorems」の規定と同じく必須である。ヘッダーの project と proof は全ての行がその欄を有するときに省ける。

### 既存の行の解釈

既存の記録の行は欄 lean を有し、欄 branch を有しない。branches.py の関数 rows は記録の各行 $r$ を次の値にする。

```math
\bigl(b(r),\ \lambda(r)\bigr) =
\begin{cases}
(r.\mathrm{branch},\ r.\mathrm{name}) & r \text{ が branch を有する} \\
(\text{lean},\ r.\mathrm{lean}) & r \text{ が lean を有し、branch を有しない}
\end{cases}, \qquad
P(r) = r.\mathrm{project} \mathbin{?\!?} \mathit{head}.\mathrm{project}, \qquad
S(r) = r.\mathrm{proof} \mathbin{?\!?} \mathit{head}.\mathrm{proof}
```

$x \mathbin{?\!?} y$ は、$x$ があるとき $x$ を、ないとき $y$ を表す。

既存の行は H6 の後も同じ意味で有効である。Lean で文を出力する方法を変えないので、既存の行の statement_sha256 も有効なままになる。関数 approve が書き換える欄は、元の行の次の欄である。

- statement_sha256、status
- approved_by、approved

そのため既存の行は、承認の後も欄 lean を有する形を保つ。

次のどれかに該当するとき、関数 rows は例外 MissingData を送出する。メッセージにはラベルとブランチを記載する。

- 行が branch と lean の両方を有する
- branch の値が $\mathfrak{B}$ の外にある
- branch を有する行が name を有しない
- 同じラベルと同じ branch の行が 2 個以上ある
- $P(r)$ か $S(r)$ が決定されない

## Algorithm viewpoint

### ブランチごとの文の出力

文 $\mathrm{stmt}_b(P, \lambda)$ は、ツールの出力を次の 2 段で正規化した文字列である。正規化は全ての系統で同じである。

1. 連続する空白を、空白 1 個に置き換える。
2. 両端の空白を除く。

$H$ は、その文字列を UTF-8 で符号化し、SHA-256 で計算したハッシュ値である。値は 16 進で記載する。

| 系統 | ビルド | 一時ファイル | 実行 | ツールがないとき |
|---|---|---|---|---|
| Lean | `lake build` | `import` の行と `#check @λ` | `lake env lean ファイル` | MissingData |
| Rocq | H1 のアダプターの関数 build | `Require Import` の行と `Check @λ.` | Rocq のコンパイラー | MissingData |
| Isabelle | H2 のアダプターのクラス Isabelle | `imports` と `thm λ` を有する理論 Statement と ROOT | Statement を、プロジェクトのセッションの上のセッションとしてビルドする | MissingData |
| SMT | なし | なし | Python で .smt2 を構文解析する | 発生しない |
| SOS | なし | なし | Python の Fraction で証明書の多項式を展開する | 発生しない |

系統ごとに文を出力する方法は [design-branches-printers.md](design-branches-printers.md) に記載する。

### math-theorems の判定

#### 行の kind

定理 $t$ の行の集合 $R(t)$ について、各行 $r$ に既存の 4 個の条件をこの順に適用する。

```math
k(r) =
\begin{cases}
\text{no-formal-proof} & \lambda(r) \notin \mathrm{Thm}\bigl(P(r)\bigr) \\
\text{proof-rejected} & \mathrm{rej}(r) \\
\text{not-approved} & \sigma(r) \ne \text{承認} \\
\text{statement-changed} & H\bigl(\mathrm{stmt}_{b(r)}(P(r), \lambda(r))\bigr) \ne h^{*}(r) \\
\bot & \text{上のどれも成り立たない}
\end{cases}
```

$\mathrm{rej}(r)$ は SARIF $S(r)$ の result $\rho$ で判定する。

```math
\mathrm{rej}(r) \iff \exists \rho \in \mathrm{SARIF}\bigl(S(r)\bigr) :\ \mathrm{file}(\rho) = \lambda(r) \ \lor\ \bigl(\mathrm{rule}(\rho) = \mathit{KERNEL} \land \mathrm{file}(\rho) \notin \mathrm{Thm}(P(r))\bigr)
```

$\mathit{KERNEL}$ は checks/theorems.py の定数 KERNEL の値である。Lean のアダプターは、ビルドが失敗したときに result の ruleId をこの値にする。右辺の 2 個目の項はプロジェクト全体の失敗を表す。プロジェクト全体が失敗すると、Lean のアダプターは file が lakefile である result を記載する。そのため Lean の行の $\mathrm{rej}(r)$ は、既存の関数 rejected と同じ値になる。

テストが定理 $t$ について返す行は、次の集合である。

```math
\mathit{out}(t) =
\begin{cases}
\{\text{no-record}\} & R(t) = \emptyset \\
\{\, (b(r),\ k(r)) : r \in R(t),\ k(r) \ne \bot \,\} & R(t) \ne \emptyset
\end{cases}
```

行のメッセージには、次の 2 点を記載する。

- 定理 $t$ のブランチ $b(r)$ が受理されないこと
- kind $k(r)$

行の value はラベルのままにする。定式化のドキュメントから呼び出されたとき、テストは既存の関数 check と同じくラベルで行を選択する。

#### $\mathit{out}(t)$ と REQ-12 の受理の式 $\alpha(t)$ の対応

$k(r) = \bot$ はブランチ $i = b(r)$ について REQ-12 の 3 条件が全て成り立つことと同値である。

```math
k(r) = \bot \iff \nu_i\bigl(\lambda_i(t)\bigr) = \text{合格} \land \sigma_i(t) = \text{承認} \land H\bigl(\mathrm{stmt}_i(t)\bigr) = h^{*}_i(t)
```

したがって $\mathit{out}(t) = \emptyset$ は、記録にあるブランチの集合 $B_{\mathrm{rec}}(t) = \{b(r) : r \in R(t)\}$ についての $\alpha$ である。

```math
\mathit{out}(t) = \emptyset \iff R(t) \ne \emptyset \ \land\ \bigwedge_{i \in B_{\mathrm{rec}}(t)} \Bigl[\nu_i = \text{合格} \land \sigma_i = \text{承認} \land H(\mathrm{stmt}_i) = h^{*}_i\Bigr]
```

$I(t)$ は REQ-10 が定理 $t$ に求めるブランチの集合である。$B_{\mathrm{rec}}(t) = I(t)$ のとき、上の式は REQ-12 の $\alpha(t)$ と同じ値になる。$B_{\mathrm{rec}}(t) = I(t)$ は REQ-10 の検証で確認する（TMB-VERP）。

$c_{\mathrm{leak}}(u)$ は、ユニット $u$ にリークがないことを述べる定理で、$t$ と別のラベルを有する。テストはそのラベルにも同じ式を適用する。検証者は、FRM にある依存とコンポーネントの表を参照して $t$ と $c_{\mathrm{leak}}(u(t))$ の組を決定する。次に $\mathrm{accept}_u(t) = \alpha(t) \land \alpha(c_{\mathrm{leak}}(u(t)))$ を計算し、VERR に記載する。

#### 計算できない値

design.md「一部の値を計算できない行の判定の値」の方法を行ごとに適用する。ある kind の条件の値を計算できないとき、テストはその kind の行を、判定の値 z を情報不足にして返す。ほかの行の判定は続ける。

| 計算できない値 | 返す行 |
|---|---|
| $P(r)$ に comparator.json がない | no-formal-proof、z = 情報不足 |
| $S(r)$ のファイルがない | proof-rejected、z = 情報不足 |
| $\mathrm{stmt}_{b(r)}$ が例外 MissingData を送出した | statement-changed、z = 情報不足 |

lake がないとき、情報不足になるのは Lean の行である。ほかの系統の行は判定される。

## Interface viewpoint

### H1〜H5 のアダプターに求める条件

H6 は H1〜H5 のアダプターの出力を参照するので、H1〜H5 の設計は次の条件を満たす。

| 番号 | 条件 | 使用する箇所 |
|---|---|---|
| A-1 | 各ブランチのプロジェクトは、ルートに comparator.json を有する。theorem_names は、そのブランチの $\lambda$ を全て記載する | $\mathrm{Thm}(P)$ |
| A-2 | proof の SARIF は、失敗した宣言 $\lambda$ ごとに、file が $\lambda$ である result を記載する。プロジェクト全体の失敗を表す result は、rule を $\mathit{KERNEL}$ にし、file を theorem_names の外の値にする | $\mathrm{rej}(r)$ |
| A-3 | H5 は、Lean4Lean と nanoda_lib の結果を、C++ のカーネルと別の SARIF のファイルに記載する | 行ごとの $S(r)$ |
| A-4 | rocq.py と isabelle.py は、関数 build(project) と、モジュールかセッションを返す関数を有する | Rocq と Isabelle の文の出力 |
| A-5 | アダプターは、実行ファイルを環境変数、PATH、data/tools.json の roots の順に探す。lake は PATH で探す | 文の出力 |
| A-6 | SOS の証明書の JSON は vars、f、g を有する（software/languages-sos.md） | SOS の文の出力 |

### API とビュー「定理の文」

API の URL と、API を呼び出す人（人間）は変えない。[guard.md](../../society/guard.md) の形 B の集合 $\mathcal{A}_h$（人間だけが実行できる操作の API の集合）も変えない。

| API | 変更 |
|---|---|
| GET /api/waiso-for-math/statements?record= | 1 個の要素は、THM の 1 個の行か、行のない 1 個の定理を表す。要素は次の欄を有する。<br>・label、document<br>・branch、name<br>・stmt、sha256<br>・approved_sha256、status<br>・error<br>関数 stmt が MissingData を送出した行は、欄 stmt を空にし、欄 error に MissingData のメッセージを記載する。行のない定理の要素は、branch と name を空にする |
| POST /api/waiso-for-math/statements/approve | 本文は {record, label, branch, sha256}。branch を省くと lean にする。sha256 は、人間が画面で参照した文の $H$ である |

要素の順は documents の定理の順で、同じ定理の中では BRANCHES の順である。

ビューの表は次の列を有する。

- 定理、ドキュメント
- ブランチ、宣言
- 形式の文、状態
- ボタン「承認する」

形式の文の列は、error があるとき error を表示する。ボタンを置く行は、name を有し、error を有しない行である。

画面の文と承認する文は、sha256 の照合で一致させる。画面を開いた後に文が変わると、サーバーは承認を拒否し、ビューは拒否のメッセージを表示する。

## Composition viewpoint

### モジュールの変更

| パス | 変更 |
|---|---|
| branches.py | 新規。定数 BRANCHES（10 個の branch と系統の対応）と、関数 rows。関数 rows は、記録の各行を節「既存の行の解釈」の規則で解釈し、同じ節の条件に該当する行では例外 MissingData を送出する |
| statements.py | 関数 stmt(project, name, branch="lean") は系統の関数を呼び出す。関数 approve(record, label, approver, branch="lean", expected=None) は、行を (label, branch) で選択する。expected があり今の $H$ と違うとき、例外 ValueError を送出し、記録を書き換えない。digest と split は変えない |
| printers/ | 新規。\_\_init\_\_.py（系統から関数への対応）、lean.py（既存の関数 stmt を移す。処理は変えない。）、rocq.py、isabelle.py、smt.py、sos.py、README.md |
| checks/theorems.py | 関数 kind_of を行ごとにし、関数 rejected を $\mathrm{rej}(r)$ の式にする。関数 check は rows の行ごとに判定し、節「計算できない値」の行を返す |
| plugin.py | 関数 statement_rows は行ごとに返す。関数 api_post は、branch と sha256 を approve の引数にする |
| gui/math/statements.js | ブランチと宣言の列を追加する。承認の POST に branch と sha256 を追加する |

テスト設計と 65 個のテストケースは [design-branches-tests.md](design-branches-tests.md) にある。

## Change history

| 日付 | 変更 |
|---|---|
| 2026-12-01 | 最初のバージョン |
| 2026-12-01 | テスト設計を design-branches-tests.md に、4 系統の文の出力を design-branches-printers.md に移した。語彙と文を修正した |
| 2026-12-01 | テスト math-theorems の呼び方を統一した。design.md、checks.md、formalization.md に実装を反映した。design.md のテスト設計を design-tests.md に移した。次の節を実装に合わせた。<br>・ブランチの種類<br>・ブランチごとの文の出力<br>・H1〜H5 のアダプターに求める条件<br>・モジュールの変更<br>節「実装で確認する点」を除いた。Isabelle の文を出力する方法の決定は design.md「Design rationale」にある |
| 2026-12-02 | 設計の節の見出しを IEEE 1016 の設計ビューポイントの名前にした。証明系の系統の呼び方を「ブランチ」にし、テストの呼び方を統一した。節「設計を反映したファイル」の内容を節「範囲」に移した。ブランチの種類の数を、BRANCHES の要素の数 10 に合わせた |
| 2026-12-03 | 見出しを、ISO/IEC/IEEE 15289:2019 の 7.2 にある項目名にした。範囲は Scope に、参照するドキュメントは References に、記号と略語は Glossary と Notation for description に、変更の履歴は Change history にした |
