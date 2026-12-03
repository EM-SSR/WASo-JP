# ハーネスの変更 H6 のテスト設計

## Scope

このドキュメントは [design-branches.md](design-branches.md) の設計に対するテストを規定する。読み手はテストを書くメインエージェントと設計を承認する人間である。記号と kind は design-branches.md のものを使用する。

## References

| ドキュメント | 内容 |
|---|---|
| [design-branches.md](design-branches.md) | H6 の設計、記号、kind |
| ISO/IEC/IEEE 29119-3:2021 | 見出しの出典。29119-3 の見出しの Test data requirements（8.5）と Test cases（8.3.3）を、英語の原文のまま使用する |
| ISO/IEC/IEEE 15289:2019 | 見出し Scope、References、Glossary、Change history の出典（7.2） |

## Glossary

| 略語 | 元の用語 |
|---|---|
| SARIF | 静的解析の結果の交換の形式（Static Analysis Results Interchange Format） |
| SMT | Satisfiability Modulo Theories。理論付きの充足可能性 |
| SOS | 二乗和（sum of squares） |

## Test data requirements

テストは src/WAISO-harness/tests/test_theorem_branches.py にある。Lean の入力は既存の tests/fixtures/software/lean である。ほかの系統の入力は、tests/fixtures/math/branches/ の次のディレクトリーに置く。

- rocq：geocoq、rocq-qe、rocq が共有する
- isabelle
- smt
- sos

各ディレクトリーは、comparator.json と、定理 1 個の証明を有する。ツールがない端末では、その系統のテストをスキップする。

## Test cases

### ブランチの種類ごとのテストケース

10 個のブランチの種類のそれぞれで、次の 5 個のケースを subTest で実行する。ケースの数は 50 である。

| ケース | 入力 | 操作 | 期待する行 |
|---|---|---|---|
| 承認済み | SARIF に result がない | statements.approve で承認する | なし |
| 未承認 | SARIF に result がない | なし | not-approved |
| 文の変更 | 承認済みのケースの記録 | 宣言の文を変える（Lean と Rocq と Isabelle はソース、SMT は仮定、SOS は証明書の f） | statement-changed |
| 証明なし | name を theorem_names の外の値にする | なし | no-formal-proof |
| 証明の却下 | SARIF に、file が name である result がある | なし | proof-rejected |

### 共通のテストケース

| 番号 | ケース | 期待する結果 |
|---|---|---|
| C-1 | 既存のテスト test_statement_changed_after_approval | 変更なしで合格する |
| C-2 | 1 個の定理に、受理される lean の行と、未承認の geocoq の行がある | geocoq の not-approved の行 |
| C-3 | 行のない定理 | no-record |
| C-4 | Rocq の実行ファイル rocq が、環境変数、PATH、data/tools.json の roots のどれにもない | geocoq の行は statement-changed で、z = 情報不足。lean の行は判定される |
| C-5〜C-7 | 同じラベルと branch の行が 2 個ある。branch が $\mathfrak{B}$ の外にある。行が branch と lean の両方を有する | 3 個とも MissingData |
| C-8 | コメント、空白、set-option のコマンド、属性 `:named` が違い、ほかのコマンドが同じ 2 個の .smt2 | 同じ stmt |
| C-9 | 最後の assert が否定以外の .smt2 | MissingData |
| C-10 | f が $x^2 + 2x + 1$ を表し、項の順と重複が違う 2 個の証明書 | 同じ stmt |
| C-11 | GET の要素 | branch、name、error の欄を有する |
| C-12 | POST の sha256 が今の $H$ と違う | ValueError。記録は変わらない |
| C-13 | 既存の形の記録に、branch を省いて POST する | lean の行が承認される |
| C-14 | 承認の後の記録 | 本文と、ほかの行の欄が変わらない |
| C-15 | lean の SARIF に、file が lakefile で、ruleId が定数 KERNEL の値である result がある | lean の行は全て proof-rejected。geocoq の行の判定は変わらない |

テストケースの数は、50 と 15 を合わせて 65 である。

## Change history

| 日付 | 変更 |
|---|---|
| 2026-12-01 | 最初のバージョン。design-branches.md からテスト設計の節を移した |
| 2026-12-02 | テストの節の見出しを ISO/IEC/IEEE 29119-3 の見出しにし、節「参照するドキュメント」を追加した。証明系の系統の呼び方を「ブランチ」にした。テストのファイルを test_theorem_branches.py に、ブランチの種類の数を BRANCHES の要素の数 10 に、ケースの数を 65 に合わせた |
| 2026-12-03 | 見出しを、ISO/IEC/IEEE 15289:2019 の 7.2 にある項目名にした。範囲は Scope に、参照するドキュメントは References に、略語は Glossary に、変更の履歴は Change history にした |
