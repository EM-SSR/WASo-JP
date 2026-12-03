---
name: waiso-for-math
description: 数式、定理、数値計算の成果物を作成し、認証官に提出する前に規格に沿って審査する。定式化のドキュメントを qmd で作成し、数式を LaTeX で、定理を Quarto の定理の div で記載するときに使用する。定理の形式の証明を Lean で記述し、定理と証明の対応の記録を作成するときにも使用する。定理の形式の文 stmt の承認を、管理 GUI で人間に依頼するときにも使用する。数式の記号の定義と、対数の底をテストするときにも使用する。不確かさの評価の有効数字、推定値の丸め、合成標準不確かさをテストするときにも使用する。数値計算の記録の値を再計算してテストするときにも使用する。Z 仕様、EBNF の文法、MathML のファイルをテストするときにも使用する。Math の成果物の美しさの規則を、人間とエディターが評定するときにも使用する。Math の工程の表で、工程のレビュー（システム要求レビュー SRR から運用準備レビュー ORR まで）に提出する成果物を準備するときにも使用する。Lean の証明のテスト sw-proof と言語のアダプターは、スキル waiso-for-software にある。ドキュメントの共通の規則はスキル waiso-for-docs に、審査の共通の手順はスキル waiso-auth にある。規格のデータは、スキル waiso にある。
---

# waiso-for-math で数式と定理の成果物を審査する手順

waiso-for-math は、数式、定理、数値計算の成果物のプロファイルである。分野の名前は Math である。親の分野は SW である（決定 54）。Math の祖先は SW と Docs で、Math の成果物には、SW と Docs の規則とテストも適用される。waiso-for-math は、waiso-auth に次のものを追加する。

- Math の成果物の型
- Math のテスト
- Math の工程の表
- 定理の形式の文を承認する API（Application Programming Interface）と、管理 GUI（ブラウザーで開く管理システムの Graphical User Interface）のビュー「定理の文」

形式の証明を記載した .lean のファイルは、Software の型「ソースコード」を有する。Math のプロファイルで審査すると、このファイルの分野は Math になる。SW は Math の祖先なので、Software のテスト sw-proof と規則 WF-17 が、このファイルに適用される。Math は、証明のテストを新しく作成しない。

スキル waiso-auth には、次の手順がある。

- 成果物の型の決定の方法
- 判定の値
- 所見の分類と扱い
- 提出の条件
- レビューを通る条件

規格の一覧、和訳、用語集、規則の表を参照する手順は、スキル waiso にある。

パスは全て、WASo-JP のリポジトリーのルートからの相対パスである。設計の理由は、次のファイルにある。

- docs/waiso-auth/math/formalization.md：Math のプロファイルの規格、Software との関係、成果物の型、正しさと美しさ、定理と形式の証明、しきい値、工程
- docs/waiso-auth/math/checks.md：8 個のテストの入力、指摘の種類 kind、判定の式、規則の候補
- docs/waiso-auth/math/design.md：パッケージの設計、定理の文の承認の GUI
- docs/waiso-auth/math/process.md：Math の工程と成果物の表
- docs/waiso-auth/decisions/docs-management-math.md の決定 51、54、58、59：規格、親の分野、美しさの評定、形式の証明
- docs/waiso-auth/decisions/rule-tables-and-vocabulary.md の決定 75：判定者

実装は src/WAISO-harness/waiso_for_math にある。モジュールの一覧は、src/WAISO-harness/waiso_for_math/README.md にある。サブエージェントは、src/WAISO-harness のファイルを変更しない。

## 略語

| 略語 | 元の用語 |
|---|---|
| qmd | Quarto が読み込む Markdown のファイルの形式（Quarto Markdown） |
| YAML | qmd のヘッダーに使用するデータの形式（YAML Ain't Markup Language） |
| EBNF | 拡張バッカス・ナウア記法（Extended Backus-Naur Form）。ISO/IEC 14977 |
| MathML | 数式のマークアップ言語（Mathematical Markup Language）。版は 3.0 |
| NFC | Unicode の正規化形式 C（Normalization Form C） |
| SARIF | 静的解析の結果の交換の形式（Static Analysis Results Interchange Format）。版は 2.1.0 |
| JCGM | 計量学のガイドの合同委員会（Joint Committee for Guides in Metrology） |
| Directives | ISO/IEC 専門業務用指針 第 2 部（ISO/IEC Directives, Part 2） |
| SW、Docs | ソフトウェア、ドキュメントのプロファイル |
| SRR | システム要求レビュー（System Requirements Review） |
| PDR | 基本設計レビュー（Preliminary Design Review） |
| CDR | 詳細設計レビュー（Critical Design Review） |
| QR | 適格性確認レビュー（Qualification Review） |
| AR | 受入れレビュー（Acceptance Review） |
| ORR | 運用準備レビュー（Operational Readiness Review） |
| ECSS | 欧州宇宙標準化協力機構（European Cooperation for Space Standardization） |
| TS、DDF、DJF | ECSS の技術仕様（Technical Specification）、設計定義のファイル（Design Definition File）、設計正当化のファイル（Design Justification File） |
| API | アプリケーションプログラミングインターフェース（Application Programming Interface）。管理システムが HTTP で受け付ける要求の仕様 |
| GUI | グラフィカルユーザーインターフェース（Graphical User Interface） |
| JSON | データの交換の形式（JavaScript Object Notation） |

## 成果物の型

Math の成果物の型と、型の決定の方法は、次のとおりである（src/WAISO-harness/waiso_for_math/\_\_init\_\_.py の TYPES、NUMERIC、Z_SPEC、GRAMMAR、MATHML と、checks/\_\_init\_\_.py）。

| 型 | 形式 | 決定の方法 | 15289 の型 |
|---|---|---|---|
| 定式化のドキュメント | qmd。数式は LaTeX で、定理は Quarto の定理の div で記載する | YAML の type | 記述 |
| 記号表 | qmd。YAML の欄 symbols に、記号 → 意味の対を有する | YAML の type | 記述 |
| 定理と証明の対応の記録 | qmd。YAML の欄 theorems を有する | YAML の type | 記録 |
| 不確かさの評価 | qmd。YAML の欄 uncertainty を有する | YAML の type | 報告 |
| 数値計算の記録 | JSON | 拡張子が .json で、最上位にキー computations を有し、キー recorded、target、tool、tool_version のどれかを有しない | 記録 |
| Z 仕様 | ISO/IEC 13568 の Z | 拡張子が .zed | 仕様 |
| 文法 | EBNF | 拡張子が .ebnf | 仕様 |
| 数式の MathML | MathML 3.0 の XML | 拡張子が .mml | 記述 |

qmd の成果物の type には、Math の型と 15289 の型の両方を記載する（決定 53）。例えば、定式化のドキュメントの type の値は「定式化のドキュメント、記述」である。Neuralware の評価の記録は、4 個のキー recorded、target、tool、tool_version を全て有する。数値計算の記録は、このどれかを有しない。この条件で、二つの型は重ならない。

### YAML と JSON の欄

テストは、次の欄を読み込む（docs/waiso-auth/math/checks.md）。

| 型 | 欄 |
|---|---|
| 定式化のドキュメント | symbols（記号 → 意味）、symbol_tables（記号表のパスの列。ドキュメントのディレクトリーからの相対パス） |
| 記号表 | symbols |
| 不確かさの評価 | uncertainty の各行：id、quantity、unit、y、uc、U、k、model（SymPy の式）、inputs（各入力の name、x、u）、correlated。数は全て 10 進の文字列で記載する。U と k はなくてもよい |
| 数値計算の記録 | computations の各行：id、expr（mpmath の式）、inputs、value、datatype（binary32 か binary64）、op（1 個の演算の計算だけが有する演算の名前） |
| 定理と証明の対応の記録 | documents、project、proof、theorems（節「定理と形式の証明」） |

## 定理と形式の証明

決定 59 は、全ての定理に、形式の証明と、人間の承認した文を求める。定理 $t$ の受理の条件は、次のとおりである（formalization.md「定理と形式の証明」）。

```math
\mathrm{accept}(t) \iff \nu_{\text{proof}}\bigl(\lambda(t)\bigr) = \text{合格} \ \land\ \sigma_{\mathrm{stmt}}(t) = \text{承認} \ \land\ H\bigl(\mathrm{stmt}(t)\bigr) = h^{*}(t)
```

- $\lambda(t)$ は、定理 $t$ の Lean の名前である。
- $\nu_{\text{proof}}(n) = \text{合格}$ は、次の三つが全て成り立つことを表す。
  - 名前 $n$ が、プロジェクトの comparator.json の theorem_names にある。
  - sw-proof の SARIF に、$n$ の result がない。
  - Lean のビルドが成功した。
- $\mathrm{stmt}(t)$ は、Lean が出力する、定理の形式の文である。管理システムは、次の手順で $\mathrm{stmt}(t)$ を作成する（src/WAISO-harness/waiso_for_math/statements.py）。
  1. プロジェクトで `lake build` を実行する。
  2. `#check @λ(t)` を 1 行に記載した Lean のファイルを作成し、`lake env lean` で実行する。
  3. 出力の空白の連なりを、空白 1 個にする。
- $H$ は SHA-256 で、$h^{*}(t)$ は人間が承認したときの $H(\mathrm{stmt}(t))$ である。

### 定理と証明の対応の記録

記録の YAML のヘッダーは、次の欄を有する。パスは、記録のディレクトリーからの相対パスである。

| 欄 | 値 |
|---|---|
| type | 定理と証明の対応の記録、記録 |
| documents | 定理を有する定式化のドキュメントのパスの列 |
| project | Lean のプロジェクトのディレクトリー |
| proof | sw-proof の SARIF のファイル |
| theorems | 定理ごとの行の列 |

theorems の各行は、次の欄を有する。

| 欄 | 値 |
|---|---|
| label | Quarto の定理の div のラベル。thm-、lem-、cor-、prp- のどれかを先頭に有する |
| document | ラベルを有する qmd のパス |
| lean | Lean の定理の名前 $\lambda(t)$ |
| statement_sha256 | 承認した $h^{*}(t)$。管理システムが記載する |
| status | 案か承認。承認は管理システムが記載する |
| approved_by、approved | 承認した人と日付。管理システムが記載する |

### 手順

1. ライターは、定理を定式化のドキュメントに記載し、ラベルを付ける。
2. ライターは、Lean で定理の文と証明を記述する。対応の記録に行を追加し、status を案にする。
3. ライターは、Software の言語のアダプターで、証明の SARIF を出力する（スキル waiso-for-software の「共通の形式のファイルを作る」）。

   ```
   set PYTHONPATH=src/WAISO-harness;src/WASo-JP-harness;src/WASo-organize-harness
   py -3.12 -m waiso_for_software.adapters lean プロジェクト 出力のディレクトリー proof
   ```

4. ライターは、`waiso_check(記録のパス, domain="Math")` で、math-theorems のテストを受ける。
5. 人間は、管理 GUI のビュー「定理の文」で、自然言語の定理と $\mathrm{stmt}(t)$ を比較する。合うと判断したら、承認する。管理システムは、記録の YAML のヘッダーに、statement_sha256、status、approved_by、approved を記載する。本文は変更しない。
6. 記録が変わると、成果物の表の THM の行は「要更新」になる。THM は、定理と証明の対応の記録の記号である。根拠は、プロジェクトの構造の規則 P-4（docs/organize/rules.md）である。人間は、記録の新しい版を承認する。
7. 後の審査で、テストは $H(\mathrm{stmt}(t))$ を $h^{*}(t)$ と比べる。Lean の文が変わると、二つの値は一致しなくなる。そのときは、ライターと人間が手順 5 から繰り返す。

定理の文の API は、次の 2 個である。人間が管理 GUI のビュー「定理の文」を操作すると、管理 GUI がこの API を呼び出す。エージェントは、この API を呼び出さない。

| API | 動作 |
|---|---|
| GET /api/waiso-for-math/statements?record= | 記録の各定理の、ラベル、ドキュメント、Lean の名前、$\mathrm{stmt}(t)$、$H(\mathrm{stmt}(t))$、承認した値、status |
| POST /api/waiso-for-math/statements/approve | 本文 {record, label}。記録の label の行に、その時点の $H(\mathrm{stmt}(t))$ と承認を記載する |

## テスト

1. `waiso_check(path, target, domain="Math")` を呼ぶ。path は、リポジトリーのルートからの相対パスである。
2. 結果の所見を、スキル waiso-auth の「審査」の手順で参照し、成果物を修正する。
3. 手順 1 から繰り返す。

### テストの一覧

Math のテストは、次の表のとおりである（src/WAISO-harness/waiso_for_math/checks/\_\_init\_\_.py）。規則の表の「テスト」の列が、この名前を指す。パラメーターの列は、テストの関数が規則のパラメーターから読み込むキーである。

| テスト | 対象の型 | 違反の条件と kind | パラメーター |
|---|---|---|---|
| math-symbols | 定式化のドキュメント、記号表 | 数式の記号に定義がない（undefined-symbol）、1 個の記号に意味が 2 個以上ある（duplicate-symbol） | functions：既定の 26 個の関数の名前（Directives の附属書の表）に追加する名前の列 |
| math-log | 定式化のドキュメント | \log に底の添え字がない（log-base）、底が 10、e、2 の \log を lg、ln、lb で記載していない（log-name） | なし |
| math-uncertainty | 不確かさの評価 | uc か U の有効数字が max_digits（既定 2）桁を超える（digits）、推定値の最後の位が不確かさの最後の位と違う（rounding）、uc が JCGM 100 の式 (10) の値と合わない（combined）。correlated が真の行の combined は情報不足 | max_digits：有効数字の最大値 |
| math-recompute | 数値計算の記録 | op を有する行の値と真の値の差が、許容幅を超える（mismatch-op）。datatype が binary32 と binary64 のどちらでもない行と、op が KAPPA にない行は、許容幅を決定できないので、判定の値は情報不足になる。records を受けたときは、op を有しない行の相対誤差の最大値を 1 行で返す（mismatch-composite） | kappa：規則が受け持つ演算 → κ_op。規則は、kappa にある演算の行だけを判定する。records：記録のファイルの列。管理システムが YAML の results から追加する |
| math-z | Z 仕様 | Z の型チェッカー fuzz が、マークアップ、字句、構文、型の誤りを出力する（mark-up-error、lexical-error、syntax-error、type-error）、NFC で変わる文字がある（not-nfc） | なし |
| math-ebnf | 文法 | ISO/IEC 14977 の構文に合わない（syntax-error）、除外の因子を、メタ識別子のない因子に置き換えられない（exception）、文字の列「(\*)」が終端の文字列と特殊な列の外にある（invalid-sequence） | なし |
| math-mathml | 数式の MathML | 整形式の XML でない（not-well-formed）、根の要素の名前空間が MathML でない（namespace）、MathML 3 の RelaxNG のスキーマに合わない（schema）、merror の要素がある（merror）。スキーマがないときの schema は情報不足 | なし |
| math-theorems | 定理と証明の対応の記録 | 受理されない定理がある。定理ごとに、次の順に判定し、最初に成り立った kind を返す。<br>1. 記録に行がない（no-record）<br>2. Lean の名前が theorem_names にない（no-formal-proof）<br>3. SARIF に result がある（proof-rejected）<br>4. status が承認でない（not-approved）<br>5. 文の SHA-256 が承認した値と違う（statement-changed） | なし |

math-symbols は、LaTeXML が出力した MathML の mi の文字列と、msub の底と添え字の対「底_添え字」を記号にする。記号の定義は、ドキュメントと、symbol_tables が挙げる記号表の欄 symbols から集める。

math-z が使用する型チェッカー fuzz は、LaTeX のマークアップで記載した Z を読み込む。Unicode の文字で直接記載した Z（ISO/IEC 13568 の 5.2.2）は、fuzz が読み込まない。そのファイルでは、マークアップ、字句、構文、型の 4 個の段の判定の値は、情報不足になる。NFC の判定は、どちらのファイルでも行う。

math-recompute の 1 個の演算の許容幅は、$\kappa_{\mathrm{op}} \cdot u_F(f_c) + \tfrac{1}{2} \cdot 10^{\mathrm{pos}(v_c)}$ である。$\kappa_{\mathrm{op}}$ は、src/WAISO-harness/waiso_for_math/checks/numbers.py の KAPPA の値である（ISO/IEC 10967-1 の A.6、10967-2 の A.1、10967-3 の附属書 A）。

### 判定者

判定者は、決定 75 に従う。規則の判定者は、原則としてエディター（L）である。判定者を人間（H）にする規則は、エディターでは判定できない理由がある規則である。

- テストを有する規則の判定者は、プログラムのテスト（P）である。
- テストを有しない正しさの規則の判定者は L である。エディターは、ライターが `waso_review` を受けるときに、これらの規則を判定する。
- 美しさの規則の判定者は LH である（決定 58）。途中の成果物では、エディターと人間の両方が評定できる。工程は、人間の評定を待たない。最終成果物では、人間が管理 GUI の「評定」のビューで判定する。人間が違反と判定すると、規則の水準が無料以上のとき差戻しになる。

正しさの判定 $\mathrm{corr}(\delta)$ は、判定者が P と L の規則の判定の値で決定される。$\mathrm{corr}(\delta)$ は、美しさの評定を使用しない。

2026-11-30 の規則の表（docs/waiso/rules/math/）では、Math の規則は 28 個で、判定者は P が 19 個、L が 7 個、LH が 2 個（WT-27、WT-28）である。

## しきい値

しきい値の既定の値は、次のとおりである（formalization.md「しきい値」）。人間が規則を承認した後に、テストがこの値を使用する。

| しきい値 | 値 | 出典 |
|---|---|---|
| 定義のない記号の数、意味が 2 個以上の記号の数、底のない対数の数 | 0 | Directives の 27.5 と附属書の表 |
| 不確かさの有効数字の桁数 | 2 以下 | JCGM 100 の 7.2.6 |
| 1 個の演算の $\kappa_{\mathrm{op}}$ | checks.md「math-recompute」の表 | ISO/IEC 10967-1 の A.6、10967-2 の A.1、10967-3 の附属書 A |
| Z、EBNF、MathML の誤りの数、受理されない定理の数 | 0 | 13568 の 5.2.1、14977 の 4、40314 の 2.3.1、決定 59 |

$\kappa_{\mathrm{op}}$ は、計算が 10967 の 1 個の演算で、型が ISO/IEC 60559 の binary32 か binary64 のときに適用する。

### 成果物が記載するしきい値

複数の演算を合成した計算の相対の許容幅 $\epsilon_{\mathrm{rel}}$ には、出典のしきい値がない。そのため、規則 WT-17 のパラメーターの threshold は artifact である。成果物は、評価の前にしきい値を記載する（決定 42、57）。比べ方は小なりイコール（<=）である。記載した値と計算した値の差の許容幅は 0 である。ライターは、YAML のヘッダーに、次の 2 個の欄を記載する。

| 欄 | 値 |
|---|---|
| thresholds の WT-17 | value（$\epsilon_{\mathrm{rel}}$）、written（記載した日時） |
| results の WT-17 | value（成果物が記載した相対誤差の最大値）、records（数値計算の記録の相対パスの列）、evaluated（評価を開始した日時） |

テストは、記録の op を有しない行から、次の値を計算する。$f_c$ は再計算した真の値、$v_c$ は記載した値、$\rho_c = \tfrac{1}{2} \cdot 10^{\mathrm{pos}(v_c)}$ である。$f_c = 0$ の行では、$\lvert v_c \rvert > \rho_c$ のとき値を無限大にする。

```math
\hat v = \max_c \frac{\max\bigl(0,\ \lvert v_c - f_c \rvert - \rho_c\bigr)}{\lvert f_c \rvert}
```

written が evaluated より前でないとき、判定の値は違反になる。同じ日付で、どちらかが日付だけのとき、管理システムは written を前でないとみなす。同じ日に記載するときは、時刻まで記載する。

## 工程

1. `waso_organize_plan(root, model="waiso-math")` で、プロジェクトを Math の工程の表に登録する。
2. docs/waiso-auth/math/process.md の「成果物の表」と、docs/waiso-auth/software/process.md の「成果物の表」で、各成果物を提出するレビューと、求める成熟度を参照する。
3. 成果物の状態を、スキル waiso-auth の「工程とレビュー」の手順で進める。

レビューは、Software と同じ次の 6 個である。

- SRR
- PDR
- CDR
- QR
- AR
- ORR

各レビューで承認するファイルも、Software と同じである（スキル waiso-for-software の「工程」）。Math の成果物は、CAD の解析の報告書を含まない。そのため、解析の報告書に求める段階 $\nu(\delta, k)$ は、全ての行で 0 である。

成果物の表は 21 行である。13 行は、Software の表の行で、値と根拠は docs/waiso-auth/software/process.md の同じ記号の行のとおりである（src/WAISO-harness/waiso_for_math/plugin.py の SHARED）。

- 共通の 11 行：SYRS、SDP、REVP、VERP、ARCH、VERR、ACCP、USRD、MNTP、DOCL、HDR
- Software の 2 行：SRC（形式の証明の .lean のファイル）、SAN（証明の結果の SARIF）

8 行は、Math の成果物である。

| 記号 | 成果物 | 15289 の型 | 承認するファイル |
|---|---|---|---|
| FRM | 定式化のドキュメント | 記述 | DDF |
| SYM | 記号表 | 記述 | DDF |
| ZSP | Z 仕様 | 仕様 | TS |
| GRM | 文法 | 仕様 | TS |
| MML | 数式の MathML | 記述 | DDF |
| THM | 定理と証明の対応の記録 | 記録 | DJF |
| NUM | 数値計算の記録 | 記録 | DJF |
| UNC | 不確かさの評価 | 報告 | DJF |

NUM は記録なので、作成した後に内容を変更しない。THM も記録である。ただし、人間が定理の文を承認すると、管理システムが YAML のヘッダーを改訂する。THM と NUM は、各レビューで、新しい版の記録を別のファイルとして作成する。PDR の版の THM では、まだ形式の証明がない定理に、math-theorems が no-formal-proof の行を返す。
