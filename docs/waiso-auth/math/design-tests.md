# waiso_for_math のテスト設計

## Scope

このドキュメントは [design.md](design.md) の設計に対するテストを規定する。読み手はテストを書くメインエージェントと設計を承認する人間である。記号と kind は design.md と [checks.md](checks.md) のものを使用する。定理の形式の文と承認を全てのブランチに拡張した変更 H6 のテストは、[design-branches-tests.md](design-branches-tests.md) にある。

## References

| ドキュメント | 内容 |
|---|---|
| [design.md](design.md) | waiso_for_math の設計 |
| [checks.md](checks.md) | 8 個のテストの入力、kind、式 |
| [design-branches-tests.md](design-branches-tests.md) | 変更 H6 のテスト |
| ISO/IEC/IEEE 29119-3:2021 | 見出しの出典。29119-3 の見出しの Test data requirements（8.5）と Test cases（8.3.3）を、英語の原文のまま使用する |
| ISO/IEC/IEEE 15289:2019 | 見出し Scope、References、Glossary、Change history の出典（7.2） |

## Glossary

| 略語 | 元の用語 |
|---|---|
| ulp | unit in the last place。浮動小数点の値の最後の桁の 1 単位 |
| NFC | Unicode の正規化形式 C |
| XML | Extensible Markup Language |
| MathML | Mathematical Markup Language |
| JSON | JavaScript Object Notation |

## Test data requirements

テストは src/WAISO-harness/tests/test_math.py と test_math_branches.py にある。各テストは、入力のファイルを一時ディレクトリーに作成する。math-theorems の Lean のプロジェクトには、既存の tests/fixtures/software/lean を一時ディレクトリーにコピーして使用する。このプロジェクトの Calc.em' は標準の公理を使用し、Calc.add_comm' は sorry を使用する。

## Test cases

### テストごとのテストケース

| テスト | 違反を追加した入力 | 期待する行 | 違反のない入力 |
|---|---|---|---|
| math-symbols | 記号表にない $x$ と、二つの意味を有する $y$ | undefined-symbol、duplicate-symbol | 全ての記号に意味が 1 個ある |
| math-log | `\log x` と `\log_{10} x` | log-base、log-name | `\lg x` |
| math-uncertainty | 次の 3 点を有する評価。<br>・$u_c$ の値 0.0123 の有効数字が 3 桁ある（WT-11 は 2 桁以下とする。）<br>・推定値の位が違う<br>・$u_c$ が式（10）と合わない | digits、rounding、combined | $y$ = 6.000、$u_c$ = 0.036 |
| math-recompute | add の値が、正しく丸めた値から 1 ulp 離れる | mismatch-op | 正しく丸めた値 |
| math-z | NFC 以外の文字 | not-nfc | NFC の文字 |
| math-ebnf | 次の 2 個の文法。<br>・閉路を有する除外<br>・末尾の「;」がない規則 | exception、syntax-error | 閉路と構文の誤りがない文法 |
| math-mathml | 名前空間が違い、merror を有する | namespace、merror | MathML の名前空間を使用する整形式の XML |
| math-theorems | Calc.add_comm' の行と、未承認の Calc.em' の行 | proof-rejected、not-approved | なし |

$\mathrm{stmt}(t)$ が変わると $\mathrm{accept}(t)$ が偽になることは、test_math.py の test_statement_changed_after_approval で確認する。まず Calc.em' の行を statements.approve で承認すると、Calc.em' の行は返らなくなる。次に、コピーしたプロジェクトの Calc.em' の文を変えると、テストは statement-changed の行を返す。このテストは lake がある端末で実行する（unittest の skipUnless）。H6 のテストケース C-1 もこのテストである。

### WT-17 と型のテストケース

test_math_branches.py の test_composite_error_judged_with_artifact_threshold は、WT-17 を thresholds.judge で判定する。成果物の $\epsilon_{\mathrm{rel}}$ は $10^{-12}$ で、成果物が記載した相対誤差は 0 である。

| 記録の値と日時 | 期待する判定 |
|---|---|
| 値が再計算した値と一致し、しきい値を記載した日時（written）が評価の開始の日時（evaluated）より前 | 合格 |
| 値が再計算した値から離れる | 違反 |
| しきい値を記載した日時が、評価の開始の日時より後 | 違反 |

記録の行が expr か value を有しないとき、テストは MissingData を送出する。

型のテストは test_math.py の test_types である。数値計算の記録の型と Neuralware の評価の記録の型が、同じ JSON で重ならないことを確認する。RECORD_KEYS と records.COMMON が等しいことも確認する。

## Change history

| 日付 | 変更 |
|---|---|
| 2026-12-01 | 最初のバージョン。design.md からテスト設計の節を移し、テストの入力と WT-17 の例を test_math.py と test_math_branches.py の内容に合わせた |
| 2026-12-02 | テストの節の見出しを ISO/IEC/IEEE 29119-3 の見出しにし、節「参照するドキュメント」を追加した。証明系の系統の呼び方を「ブランチ」にした |
| 2026-12-03 | 見出しを、ISO/IEC/IEEE 15289:2019 の 7.2 にある項目名にした。範囲は Scope に、参照するドキュメントは References に、略語は Glossary に、変更の履歴は Change history にした |
