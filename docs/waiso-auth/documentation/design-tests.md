# waiso_for_docs の試験の設計

## 範囲

このファイルは、[design.md](design.md) の節「試験の設計」の内容である。design.md の字数が、構造の規則 F-1 の最大値（14,000 字）を超えたので、この節を design-tests.md に分割した。

## 試験の設計

試験は src/WAISO-harness/tests/test_docs.py に記載する。入力のファイルは、src/WAISO-harness/tests/fixtures/docs/ の下に、検査ごとのディレクトリーで置く。各ディレクトリーは、違反を追加した例 bad.qmd と違反のない例 ok.qmd を有する。試験は、`registry()[名前](ファイル, パラメーター)` の行を調査する。行が 1 行以上なら判定の値は違反、0 行なら合格である。

| 検査 | 違反を追加した例（bad.qmd） | 期待する行 | 違反のない例（ok.qmd） |
|---|---|---|---|
| docs-items | type が「計画」で、「日程」の節がない。「範囲」の見出しの下が空である | missing-section の日程と、empty-section の範囲 | 計画の 5 個の節と、全ての型の節を有する |
| docs-status | document_status が Baseline で、成果物の表の行は Preliminary で承認した | status-mismatch | document_status と承認した成熟度が Preliminary で一致する |
| docs-placeholder | 地の文に TBD が 1 個ある。コードのブロックにも TBD がある | 地の文の tbd の 1 行 | コードのブロックに TBD がある |
| docs-numbering | 次の 3 点<br>・6 段の見出し<br>・子が 1 個の見出し<br>・子の前の段落 | depth、single-child、hanging の 3 行 | 段が 5 段で、子が 0 個か 2 個以上 |
| docs-sentence | 6 個の文<br>・101 字の和文<br>・読点 4 個の文<br>・漢字が 7 字続く文<br>・名詞が 4 個続く文<br>・26 語の英文<br>・セミコロンの文 | 6 個の kind が 1 行ずつ | 全ての量がしきい値の中にある |
| docs-paragraph | 7 文の段落 | sentences の 1 行 | 6 文の段落 |
| docs-link | ない見出しのアンカーへのリンクと、ないファイルへのリンク | broken の 2 行 | ok.qmd の見出しへのリンクと、bad.qmd へのリンク |
| docs-terms | 用語集の 1 個の語を、英語と和訳の二つで記載する | inconsistent の 1 行 | 用語を英語の一つで記載する |
| docs-language | language_code が ja で、英文の行が 1 行ある | line の 1 行 | 全ての行が和文 |
| docs-readability | 次の表の 3 個の例 | 次の表 | 次の表の ok.qmd |

docs-readability の試験では、review.md「しきい値と記録による判定」の 4 値を、それぞれの条件の例でテストする。試験の形は、test_review.py の「成果物が書くしきい値」の試験と同じである。試験は、WI-38 の行を有する規則の表を一時のディレクトリーに記載し、WI-38 を承認してから `waiso_auth.verify.run` を呼ぶ。

| 例 | 条件 | 期待する判定の値 |
|---|---|---|
| readability/ok.qmd | thresholds.WI-38 が 3.0、記録から計算した $X$ が 3.5、results の値が 3.5 | 合格 |
| readability/low.qmd | 記録から計算した $X$ が 2.5 | 違反 |
| readability/lack.qmd | results.WI-38.records がない | 情報不足 |
| readability/other.svg | 型が Docs の型の外 | 対象外。規則が適用されない |

docs-sentence と docs-language の試験は、kuromoji と lid.176 がある端末で実行する。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-30 | 最初の版。[design.md](design.md) の節「試験の設計」を移した |
