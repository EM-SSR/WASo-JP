# WAISO-Auth で有限和の公式を審査した例

このファイルは、WAISO-Auth で Math の成果物を審査する例を説明する。WAISO-Auth は、成果物を承認済みの規則で審査する仕組みである（.claude/skills/waiso-auth/SKILL.md）。この審査は、認証官への提出の前に行う。この例の題材は、自然数の有限和についての 3 個の命題である。エージェントは、命題を定式化のドキュメントに定理として記載し、定理ごとに Lean 4 の形式の証明を記述した。そして、工程をシステム要求レビュー（SRR）から詳細設計レビュー（CDR）まで進めた。結論として、全ての証明は Lean のビルドで受理された。3 回のレビューは、人間の承認を待つ状態である。

## パスと略語

このファイルのパスのうち、次の文字列を先頭に有するものは、WASo-JP のリポジトリーのルートからの相対パスである。ほかのパスは、examples/waiso-auth/math/ からの相対パスである。

- docs/waiso/
- docs/waiso-auth/
- .claude/
- .work/
- src/

このファイルで使用する略語は、次のとおりである。

| 略語 | 元の用語 |
|---|---|
| SRR、PDR、CDR | システム要求レビュー（System Requirements Review）、基本設計レビュー（Preliminary Design Review）、詳細設計レビュー（Critical Design Review） |
| QR | 適格性確認レビュー（Qualification Review） |
| ISO、IEC | 国際標準化機構（International Organization for Standardization）、国際電気標準会議（International Electrotechnical Commission） |
| EBNF | 拡張バッカス・ナウア記法（Extended Backus-Naur Form） |
| JCGM | 計量学のガイドの合同委員会（Joint Committee for Guides in Metrology） |
| qmd | Quarto で描画する Markdown のファイル（Quarto Markdown） |
| SARIF | 静的解析の結果を交換する形式（Static Analysis Results Interchange Format） |
| SHA-256 | ファイルや文字列から 256 ビットの値を計算する関数の名前（Secure Hash Algorithm 256-bit） |
| GUI | グラフィカルユーザーインターフェース（Graphical User Interface） |
| MathML | 数式のマークアップ言語（Mathematical Markup Language） |
| YAML | データを記載する形式の名前（YAML Ain't Markup Language） |
| 成果物の記号 | docs/waiso-auth/math/process.md と docs/waiso-auth/software/process.md の成果物の表で決定した記号。各記号の成果物は、「成果物の一覧」と「除外した成果物」の表にある |

## 例の目的

この例の目的は、Math のハーネス（.work/waiso-auth/skills/waiso-for-math/SKILL.md）を、初めから終わりまで動かせるかを確認することである。確認には、次のものを使用した。

- Lean のビルドと、Lean の言語のアダプターが出力する SARIF
- 定理と証明の対応の記録と、形式の文から計算した SHA-256
- `waiso_check(path, target, domain="Math")` の所見
- 工程の表への登録と、成果物の状態

## 結果の概要

CDR までに成熟度を求める 19 行のうち、15 行の成果物を作成した。ARCH、ZSP、GRM、UNC の 4 行は作成せず、除外の理由を工程の表に記載した。除外は、人間が管理 GUI の「工程」で決定する。

Lean のビルドは成功した。3 個の定理の形式の証明は、sw-proof のテストに合格した。`waiso_check` は、定理と証明の対応の記録 docs/records/thm.qmd に、差戻しの所見を 3 件出力した。3 件は全て、規則 WT-26 の not-approved の所見である。この所見は、人間が定理の文を承認するまで残る。ほかの成果物に、差戻しの所見はない。

15 行の成果物の状態は「レビュー中」である。人間は、まだどの成果物も承認していない。そのため、$\mathrm{pass}_{\text{Math}}(\mathrm{CDR})$ は偽である。

## 定理

定理は、docs/frm.qmd に記載した。Lean の証明は、lean/Sums.lean にある。証明は、Lean の標準のライブラリーだけを使用し、sorry と、許可にない公理を使用しない。3 個の定理が依存する公理は、propext と Quot.sound である。

| ラベル | 内容 | Lean の宣言 |
|---|---|---|
| thm-sum-odd | 最初の $n$ 個の奇数の和は $n^2$ である | Sums.sum_odd |
| thm-sum-succ | 1 から $n$ までの整数の和の 2 倍は $n(n+1)$ である | Sums.two_mul_sum_succ |
| cor-mul-succ | 積 $n(n+1)$ は偶数である | Sums.mul_succ_mod_two |

## 成果物の一覧

エージェントは、このプロジェクトを、`waso_organize_plan(root="examples/waiso-auth/math", model="waiso-math")` で、管理システムの工程の表に登録した。次の表は、作成した 15 行の成果物について、パス、基になるファイル、CDR で求める成熟度、状態を示す。基になるファイルは、`waso_organize_deliverable` の traces に指定したファイルである。人間が成果物を承認すると、管理システムは、パスのファイルと基になるファイルの内容から SHA-256 を計算し、記録する。

| 記号 | 成果物 | パス | 基になるファイル | CDR で求める成熟度 | 状態 |
|---|---|---|---|---|---|
| SYRS | 要求仕様 | docs/syrs.qmd | なし | Updated | レビュー中 |
| SDP | 開発の計画 | docs/sdp.qmd | docs/syrs.qmd | Updated | レビュー中 |
| REVP | レビューの計画 | docs/revp.qmd | docs/sdp.qmd | Updated（PDR で求めた値） | レビュー中 |
| VERP | 検証の計画 | docs/verp.qmd | docs/syrs.qmd | Updated | レビュー中 |
| VERR | 検証の報告 | docs/verr.qmd | docs/verp.qmd、docs/records/thm.qmd、docs/records/san-cdr.qmd、num/sums-cdr.json、mml/sums.mml | Preliminary | レビュー中 |
| DOCL | ドキュメントの一覧 | docs/docl.qmd | なし | Baseline | レビュー中 |
| HDR | 各ドキュメントのヘッダー | docs/hdr.qmd | docs/docl.qmd | Baseline | レビュー中 |
| FRM | 定式化のドキュメント | docs/frm.qmd | docs/syrs.qmd、docs/sym.qmd | Baseline | レビュー中 |
| SYM | 記号表 | docs/sym.qmd | なし | Baseline | レビュー中 |
| THM | 定理と証明の対応の記録 | docs/records/thm.qmd | docs/frm.qmd、lean/Sums.lean、lean/comparator.json、out/proof.sarif | Baseline | レビュー中 |
| SRC | ソースコード（形式の証明） | lean/Sums.lean | lean/lakefile.toml、lean/lean-toolchain、lean/comparator.json | Baseline | レビュー中 |
| SAN | 静的解析、型の検査、複雑度、証明の結果 | docs/records/san-cdr.qmd | out/lint.sarif、out/type.sarif、out/proof.sarif | Baseline | レビュー中 |
| USRD | 取扱説明書 | docs/usrd.qmd | docs/frm.qmd、docs/records/thm.qmd | Preliminary | レビュー中 |
| MML | 数式の MathML | mml/sums.mml | docs/frm.qmd | Baseline | レビュー中 |
| NUM | 数値計算の記録 | num/sums-cdr.json | docs/frm.qmd | Baseline | レビュー中 |

この例は、SRR と PDR の版を作成せず、CDR に提出する版を最初の版として作成した。そのため、全ての成果物の改訂の記号は A である。

### 除外した成果物

| 記号 | 成果物 | 除外の理由 |
|---|---|---|
| ARCH | システムの構造と参照指定の表 | この例は、ハードウェアを有しない。参照指定（IEC 81346）を付ける物理的な構成要素がない。Lean の宣言の構成は、docs/usrd.qmd の「宣言の一覧」に記載した |
| ZSP | Z 仕様 | ISO/IEC 13568 の Z は、システムの状態と操作を記述する言語である。この例の対象は自然数の 3 個の命題で、状態と操作がない |
| GRM | 文法 | この例は、形式言語の構文を定義しない。ISO/IEC 14977 の EBNF で記述する構文がない |
| UNC | 不確かさの評価 | JCGM 100 は、測定の結果の不確かさを評価する方法である。この例は、測定した量を有しない。num/sums-cdr.json の入力と値は、全て正確な自然数である |

受入れの計画（ACCP）と保守の計画（MNTP）は、QR から成熟度を求める。この例の範囲は CDR までなので、2 行は「未着手」のままである。

## 実行の方法

全てのコマンドは、リポジトリーのルートで実行する。Lean 4.36.0 と lake 5.0.0 が PATH にあることを前提にする。

1. Lean の証明をビルドする。最後の行が「Build completed successfully」であれば、証明は Lean のカーネルに受理された。

   ```
   lake -d examples/waiso-auth/math/lean build
   ```

2. Lean の言語のアダプターで、SARIF を out/ に出力する。

   ```
   set PYTHONPATH=src/WAISO-harness;src/WASo-JP-harness;src/WASo-organize-harness
   py -3.12 -m waiso_for_software.adapters lean examples/waiso-auth/math/lean examples/waiso-auth/math/out
   ```

3. 定理の形式の文と SHA-256 を計算する。出力の値は、「人間に依頼する承認」の表の値と一致する。

   ```
   py -3.12 -c "from pathlib import Path; from waiso_for_math import statements as s; p = Path('examples/waiso-auth/math/lean').resolve(); [print(s.digest(s.stmt(p, n)), s.stmt(p, n)) for n in ['Sums.sum_odd', 'Sums.two_mul_sum_succ', 'Sums.mul_succ_mod_two']]"
   ```

4. エージェントは、各成果物のパスを引数にして、管理システムのツール `waiso_check(path, target, domain="Math")` を呼び出す。

## waiso_check の結果

次の表は、2026-11-30 に実行した `waiso_check` の結果である。注意の所見は、主に次の 4 個の規則の所見である。

- WI-17：続く名詞の数の違反
- WI-19：文の長さの違反
- WI-33：英語と訳語の両方の使用の違反
- WI-38：情報不足

WI-33 の多くは、略語の表で、訳語と英語の元の用語を列挙した行の所見である。WI-38 は、読みやすさのテストに jReadability の記録を求める。この例は、jReadability の記録を作成していない。

| パス | 差戻し | 注意 | 提出できるか |
|---|---|---|---|
| docs/syrs.qmd | 0 | 17 | 提出できる |
| docs/sdp.qmd | 0 | 16 | 提出できる |
| docs/revp.qmd | 0 | 18 | 提出できる |
| docs/verp.qmd | 0 | 14 | 提出できる |
| docs/verr.qmd | 0 | 13 | 提出できる |
| docs/docl.qmd | 0 | 22 | 提出できる |
| docs/hdr.qmd | 0 | 7 | 提出できる |
| docs/frm.qmd | 0 | 15 | 提出できる |
| docs/sym.qmd | 0 | 9 | 提出できる |
| docs/usrd.qmd | 0 | 9 | 提出できる |
| docs/records/san-cdr.qmd | 0 | 16 | 提出できる |
| docs/records/thm.qmd | 3 | 21 | 提出できない（WT-26 の not-approved） |
| mml/sums.mml | 0 | 0 | 提出できる |
| num/sums-cdr.json | 0 | 0 | 提出できる |
| lean/Sums.lean | なし | なし | 型「ソースコード」に、承認した規則がない |

docs/frm.qmd で、規則 WT-26 の判定の値は、情報不足である。テスト math-theorems は、記録 THM の欄 documents、project、proof を読み込む。docs/frm.qmd は、これらの欄を有しない。docs/frm.qmd の定理を判定したテストは、docs/records/thm.qmd に実行した math-theorems である。

エージェントは、docs/frm.qmd に、規則 WT-17 のしきい値を記載した。数値計算の記録の行 c6 は、3 個の演算を合成した計算である。WT-17 の許容幅は $3.4 \times 10^{-16}$ である。テスト math-recompute が計算した相対誤差の最大値は 0 である。

## 各レビューの状態

レビューを通る条件は、docs/waiso-auth/formalization/review.md「レビューを通る条件」の式 $\mathrm{pass}_d(k)$ である。Math の成果物は解析の報告書を含まないので、式の $\nu(\delta, k)$ は全て 0 である。そのため、レビュー $k$ を通る条件は、次のとおりである。レビュー $k$ が成熟度を求める全ての成果物で、次の 2 個のどちらかが成り立つ。

- 次の 3 個が全て成り立つ。
  - 成果物の状態が承認である。
  - 達した成熟度が、求める成熟度以上である。
  - 最新の審査で、差戻しの所見がない。
- 成果物の状態が除外である。

| レビュー | 成熟度を求める成果物 | 状態 | 通らない理由 |
|---|---|---|---|
| SRR | SYRS、SDP、REVP、VERP、VERR、DOCL、HDR | 未通過 | 7 行が「レビュー中」で、承認されていない |
| PDR | SRR の 7 行、ARCH、FRM、SYM、ZSP、GRM、THM | 未通過 | 作成した 10 行が承認されていない。ARCH、ZSP、GRM の除外が決定されていない。THM は、最新の審査で差戻しの所見を有する |
| CDR | PDR の 13 行、SRC、SAN、USRD、MML、NUM、UNC | 未通過 | PDR の理由に加え、SRC、SAN、USRD、MML、NUM が承認されていない。UNC の除外が決定されていない |

3 回のレビューの条件は、次の 3 個が全て成り立つと真になる。

- 人間が、節「人間に依頼する承認」の 3 種類の操作を全て行った。
- エージェントが、承認の後に docs/records/thm.qmd に `waiso_check` を再び実行した。
- その結果の差戻しの所見が 0 件である。

## 人間に依頼する承認

次の承認は、人間が管理 GUI で行う。メインエージェントが、まとめて依頼する。

### 定理の文の承認

人間は、管理 GUI のビュー「定理の文」で、自然言語の定理と Lean の文を比較する。3 個の文は、関数 Sums.sumTo を参照する。Sums.sumTo の定義は、lean/Sums.lean の 9〜11 行にある。

| ラベル | 記録のパス | Lean の文 | SHA-256 |
|---|---|---|---|
| thm-sum-odd | docs/records/thm.qmd | `Sums.sum_odd : ∀ (n : Nat), Sums.sumTo (fun i => 2 * i + 1) n = n * n` | 1d84bede8c1e7cca4591c68f8a5832ae858c4ff283a8cb4c882d41a348ccb90c |
| thm-sum-succ | docs/records/thm.qmd | `Sums.two_mul_sum_succ : ∀ (n : Nat), 2 * Sums.sumTo (fun i => i + 1) n = n * (n + 1)` | 780c91ed1e2d22fa75d7620dc0c15bd1dda7c3f506a59aa138d29e335c25eb09 |
| cor-mul-succ | docs/records/thm.qmd | `Sums.mul_succ_mod_two : ∀ (n : Nat), n * (n + 1) % 2 = 0` | e60d0c67f4a1cbd9afb67435c283a197a49119469fa83476dd6c40fd80398a05 |

人間が文を承認すると、管理システムは、docs/records/thm.qmd の YAML のヘッダーを改訂する。そのため、人間は、3 個の文を全て承認してから、成果物 THM を承認する。

### 除外の決定

人間は、管理 GUI の「工程」で、ARCH、ZSP、GRM、UNC の除外を決定する。除外の理由は、「除外した成果物」の表にある。

### 成果物の承認

人間は、「成果物の一覧」の 15 行を、「CDR で求める成熟度」の列の値で承認する。

## ディレクトリーの内容

| パス | 内容 |
|---|---|
| README.md | このファイル |
| docs/ | qmd で記載した成果物（docs/README.md） |
| lean/ | Lean のプロジェクト。Sums.lean、lakefile.toml、lean-toolchain、comparator.json、lake-manifest.json |
| out/ | Lean の言語のアダプターが出力したファイル。lint.sarif、type.sarif、proof.sarif と、ビルドと公理の記録 |
| mml/ | 3 個の定理を表す数式の MathML（sums.mml） |
| num/ | 数値計算の記録（sums-cdr.json） |
