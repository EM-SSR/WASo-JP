# waiso_for_math の設計記述

## Scope

このドキュメントは、プロファイル Math を提供する Python のパッケージ waiso_for_math の設計を規定する。読み手はコードを書くメインエージェントと設計を承認する人間である。このドキュメントは、SW（ソフトウェア）のプロジェクトの成果物 SDD（Software Design Document）の一部である。

テストの式は [checks.md](checks.md) に、型と定理の受理の条件は [formalization.md](formalization.md) にある。このドキュメントは、その式を計算するモジュールと関数を決定する。Docs、Management、Math のプロファイルを提供する 3 個のパッケージの外の変更は、共通の部分の設計 [profiles/bootstrap-docs-management-math-design.md](../profiles/bootstrap-docs-management-math-design.md) にある。

定理の形式の文と承認を全てのブランチに拡張した変更 H6 の設計は、[design-branches.md](design-branches.md) にある。節「math-theorems」と節「定理の文を承認する画面」は、H6 を実装した後の状態を記載する。

ツールの動作について確認していない主張には、文の後に「（仮説）」を付ける。

## References

| ドキュメント | 内容 |
|---|---|
| [formalization.md](formalization.md) | $\Pi_{\text{Math}}$、型、$\mathrm{accept}(t)$、しきい値 |
| [checks.md](checks.md) | 8 個のテストの入力、kind、式 |
| [software/languages.md](../software/languages.md) | Lean の証明のテストと comparator.json |
| [design-branches.md](design-branches.md) | 変更 H6 の設計 |
| [design-branches-printers.md](design-branches-printers.md) | Rocq、Isabelle、SMT、SOS の文の出力 |
| [design-branches-tests.md](design-branches-tests.md) | 変更 H6 のテスト |
| [design-tests.md](design-tests.md) | このドキュメントのテスト設計 |
| [software/languages-lean.md](../software/languages-lean.md) | Lean4Lean と nanoda_lib のアダプター |
| [software/languages-sos.md](../software/languages-sos.md) | SOS の証明書 |
| [documentation/design.md](../documentation/design.md) | ブロックの列 blocks.py |
| [profiles/bootstrap-docs-management-math-design.md](../profiles/bootstrap-docs-management-math-design.md) | 共通の部分の設計 |
| [formalization/tree.md](../formalization/tree.md) | 依存の木 |
| [formalization/review.md](../formalization/review.md) | 判定の値としきい値 |
| [software/process.md](../software/process.md) | Software の工程と成果物の表 |
| [docs/society/guard.md](../../society/guard.md) | 形 B のアクセス制御 |
| [waiso_for_software/README.md](../../../src/WAISO-harness/waiso_for_software/README.md) | Software の構成 |
| IEEE 1016-2009 | 見出しの出典。設計の節の見出しには、箇条 5 の設計ビューポイントと 4.8 の Design rationale の名前を英語の原文で使用する |
| ISO/IEC/IEEE 15289:2019 | 見出し Scope、References、Glossary、Change history の出典（7.2） |

## Glossary

略語の元の用語は [formalization.md](formalization.md)「Glossary」と [checks.md](checks.md)「Glossary」にある。このドキュメントで追加する略語は次のとおりである。

| 略語 | 元の用語 |
|---|---|
| SDD | ソフトウェア設計ドキュメント（Software Design Document） |
| API、GUI | Application Programming Interface、グラフィカルユーザーインターフェース |
| UTF-8 | Unicode の文字の符号化方式（8-bit Unicode Transformation Format） |
| THM | 成果物「定理と証明の対応の記録」の記号 |
| SMT | Satisfiability Modulo Theories。理論付きの充足可能性 |
| SOS | 二乗和（sum of squares） |

## Composition viewpoint

```
waiso_for_math/
├── README.md
├── __init__.py
├── formulas.py
├── digits.py
├── grammar.py
├── branches.py
├── statements.py
├── runner.py
├── plugin.py
├── printers/
│   ├── README.md
│   ├── __init__.py
│   ├── lean.py
│   ├── rocq.py
│   ├── isabelle.py
│   ├── smt.py
│   └── sos.py
├── jobs/
│   ├── README.md
│   ├── uncertainty.py
│   ├── recompute.py
│   └── mathml.py
└── checks/
    ├── README.md
    ├── __init__.py
    ├── symbols.py
    ├── numbers.py
    ├── formal.py
    └── theorems.py
```

| パス | 役割 |
|---|---|
| \_\_init\_\_.py | DOMAIN = Math、PARENT = SW、PROCESS_MD、MODEL、Neuralware の評価の記録が有する 4 個のキー RECORD_KEYS |
| formulas.py | qmd の数式の LaTeX と行の番号の列。Docs の blocks.py の math のブロックと、行の中の数式を使用する |
| digits.py | 10 進の文字列の $\mathrm{sig}(a)$ と $\mathrm{pos}(a)$。decimal.Decimal で計算する |
| grammar.py | ISO/IEC 14977 の 8.1 の構文規則に従う、EBNF の再帰下降パーサー。メタ識別子の依存のグラフも作成する |
| branches.py | 定数 BRANCHES（10 個のブランチの種類から文の出力の系統への対応）と関数 rows。rows は記録の行をブランチごとの行にする |
| statements.py | 関数 stmt(project, name, branch="lean") は、ブランチの系統の関数で $\mathrm{stmt}(t)$ を出力する。$H(\mathrm{stmt}(t))$ の計算と、承認の書き込みも行う |
| printers/\_\_init\_\_.py | 系統から関数への対応 FAMILIES と、空白の正規化 |
| printers/lean.py、rocq.py、isabelle.py | ツールを実行して、Lean、Rocq、Isabelle の系統の文を出力する |
| printers/smt.py、sos.py | .smt2 のファイルと SOS の証明書を Python で読み込み、SMT と SOS の系統の文を作成する |
| runner.py | jobs/ のバージョンを固定する PINS と関数 run。Z の型チェッカー fuzz を実行する関数 fuzz |
| jobs/uncertainty.py | SymPy で偏微分を計算し、$\hat u_c$ を返す |
| jobs/recompute.py | mpmath で $f_c$ と $u_F(f_c)$ を返す |
| jobs/mathml.py | lxml で整形式、名前空間、RelaxNG、merror を調査する |
| checks/\_\_init\_\_.py | 8 個のテスト、拡張子と型の登録 |
| checks/symbols.py | math-symbols、math-log |
| checks/numbers.py | math-uncertainty、math-recompute |
| checks/formal.py | math-z、math-ebnf、math-mathml |
| checks/theorems.py | math-theorems |
| plugin.py | 管理システムへの接続。工程の表の登録、定理の文を承認する API と GUI のビュー |

モジュールは 22 個ある。checks/ の 8 個のテストは、入力の種類ごとに次の 4 本のファイルにまとめた。

- symbols.py：数式の記号
- numbers.py：数値
- formal.py：形式言語
- theorems.py：定理

printers/ の 5 本のファイルは、文を出力する 5 個の系統に対応する。

## Dependency viewpoint

### 登録

plugin.py の init(store) は次の順に呼び出す。

1. `import waiso_for_math.checks`。8 個のテストを `waiso_auth.checks.register` で登録する。`artifact.register` で次の 3 個の拡張子の型を登録する。
   - .zed：{Z 仕様}
   - .ebnf：{文法}
   - .mml：{数式の MathML}

   .json には、数値計算の記録の型を返す関数を登録する。qmd の 4 個の型は `artifact.register_types` で登録する。
2. `artifact.depends(DOMAIN, PARENT)` で、辺 (Math, SW) を登録する。
3. `waiso_auth.process.register(MODEL, PROCESS_MD, domain=DOMAIN)`。

.json の関数が {数値計算の記録} を返すのは、次の二つを満たす JSON のファイルである。

- 最上位にキー computations を有する
- RECORD_KEYS のキーのうち、少なくとも一つを有しない

Math は Neuralware を読み込まない（tree.md「依存の木と部分の場所」）。そこで RECORD_KEYS は waiso_for_neuralware.records.COMMON と同じ値の定数にした。二つの定数が等しいことはテストで確認する。

PROCESS_MD は docs/waiso-auth/math/process.md である。process.md は、formalization.md「工程と成果物」の表を、ほかのプロファイルの process.md と同じ形で改訂したファイルである。表の 21 行のうち 13 行は software/process.md の行を使用し、8 行は Math の成果物である。

### Software のテストの再利用

形式の証明を記載した .lean のファイルは、Software の型「ソースコード」を有する。Math のプロファイルで審査すると $d(\delta) = \text{Math}$ になる。そのため .lean のファイルには、$\mathrm{anc}(\text{Math}) = \{\text{SW},\ \text{Docs}\}$ のテストと規則も適用される。Math は証明のテストを作成しない。ほかのブランチの証明も、Software のアダプターでテストする。math-theorems は次の既存の関数を使用する。

| 値 | 使用する関数 |
|---|---|
| 各ブランチの SARIF にある result | waiso_for_software.formats.sarif |
| comparator.json の theorem_names | json の読み込み（Software のアダプターと同じキー） |
| Lean、Rocq、Isabelle の系統の文 | adapters.call、adapters/rocq.py の build、adapters/isabelle.py の Isabelle |

adapters.locate は Rocq と Isabelle の実行ファイルを次の順に探す。

1. 環境変数
2. PATH
3. data/tools.json の roots

lake は PATH で探す。

行 $r$ の宣言は、SARIF に次のどちらかの result があるとき不合格である（design-branches.md の $\mathrm{rej}(r)$）。

- file が宣言の名前である result
- rule が定数 KERNEL の値で、file が theorem_names の外にある result。この result はプロジェクト全体の失敗を表す。例えば、Lean の SARIF で file が lakefile である result は $e_{\mathrm{build}} \ne 0$ を表す

Lean4Lean と nanoda_lib のアダプターは、定理ごとに依存の閉包をエクスポートする。nanoda のカーネルの失敗は定理ごとの result になるので、不合格になるのはその定理の行である。

### WT-17 のしきい値の判定

規則 WT-17 は $Q^{\varnothing}$ の規則で、math-recompute の op のない行を判定する。thresholds.judge は params に records を追加してテストを呼び出す。params が records を有するとき、テストは、op を有しない記録の行から $\hat v_q(\delta)$ を計算し、1 行で返す。records を有しないときは、1 個の演算の行を判定する。

### 一部の値を計算できない行の判定の値

規則のパラメーター kinds は、1 個のテストの行を複数の規則に分割する（WT-11〜WT-13、WT-18 と WT-19）。waiso_auth.verify はテストを呼び出す前に kinds を取り除くので、テストはどの規則から呼び出されたかを知らない。そこで、一部の値を計算できないとき、テストは計算できない kind の行を返し、その行の判定の値 z を情報不足にする。verify は行の z をそのまま所見の判定の値にする。

## Algorithm viewpoint

### テストごとの設計

| テスト | 入力の型 | 計算 | kind | 外部のツール |
|---|---|---|---|---|
| math-symbols | 定式化のドキュメント、記号表 | formulas.py の数式を LaTeXML で MathML にし、mi と msub から $S(\delta)$ を取得する。$n_{\mathrm{undef}}$ と $n_{\mathrm{dup}}$ の記号ごとに 1 行 | undefined-symbol、duplicate-symbol | LaTeXML 0.8.8 の latexmlmath（`--quiet --pmml=- 式` で MathML を出力する。Strawberry Perl の perl.exe で直接呼び出す。） |
| math-log | 定式化のドキュメント | 正規表現で、`\log` の後に `_` がない箇所と、添え字が 10、e、2 の箇所 | log-base、log-name | なし |
| math-uncertainty | 不確かさの評価 | digits.py で $\psi_{\mathrm{digits}}$ と $\psi_{\mathrm{round}}$。jobs/uncertainty.py の $\hat u_c$ で $\psi_{\mathrm{comb}}$。correlated が真の行では、combined の行を z = 情報不足で返す | digits、rounding、combined | SymPy 1.14.0 |
| math-recompute | 数値計算の記録、$Q^{\varnothing}$ の qmd | 1 個の演算の行は $\psi_{\mathrm{op}}(c)$。op のない行は $\hat v_q(\delta)$ | mismatch-op、mismatch-composite | mpmath 1.3.0 |
| math-z | Z 仕様 | NFC は unicodedata.normalize で比べる。4 個の段は fuzz の出力で決定する。fuzz がないときと、fuzz が読み込めない形のファイルでは、4 個の段の kind の行を z = 情報不足で返す（節「math-z」） | 4 個の段の kind、not-nfc | fuzz |
| math-ebnf | 文法 | grammar.py で構文解析し、構文の誤り、除外の $R(e)$ の閉路と定義の欠け、$T_4$ の文字の列を調査する | syntax-error、exception、invalid-sequence | なし |
| math-mathml | 数式の MathML | jobs/mathml.py。スキーマのファイルがないとき、schema の行を z = 情報不足で返す | not-well-formed、namespace、schema、merror | lxml 6.2.0 |
| math-theorems | 定理と証明の対応の記録 | 節「math-theorems」 | no-record、no-formal-proof、proof-rejected、not-approved、statement-changed | Lean 4 と lake、Rocq Platform、Isabelle。ブランチの文の出力に使用する |

### math-recompute

jobs/recompute.py は行 $c$ ごとに mpmath の精度を $4 p_F$ ビットにして expr を評価する。返す値は、$f_c$ と $u_F(f_c)$ の 10 進の文字列（有効数字 40 桁）である。$e_F$ と $u_F$ は checks.md の 10967-1 の式で計算する。テストは $\kappa_{\mathrm{op}}$ の表を定数 KAPPA に有し、$\rho_c = \tfrac{1}{2} \cdot 10^{\mathrm{pos}(v_c)}$ と $\psi_{\mathrm{op}}(c)$ を Decimal で計算する。datatype が binary32 と binary64 のどちらでもない行では、mismatch-op の行を z = 情報不足で返す。mpmath のバージョンは、uv が Python Package Index から取得できる 1.3.0 にした。

### math-z

Z の型チェッカーは fuzz である。fuzz は LaTeX のマークアップで記載した Z を読み込む。13568 の 5.2.2 が規定する、Unicode の文字で直接記載した Z は読み込めない。そのためテストは、ファイルが `\begin{` を有するときに fuzz を実行する。`\begin{` を有しないファイルでは、4 個の段の行の判定の値を情報不足にする。NFC の判定は、どちらのファイルでも行う。

fuzz は長い行を字下げして折り返す。runner.fuzz は、改行の後に空白が続く箇所を空白 1 個に置き換え、折り返した行をつなげて返す。テストは、つなげた出力から `"ファイル", line 番号: メッセージ` の形の箇所を抽出する。抽出した 1 か所を 1 行にし、メッセージから 4 個の段のどれかを決定する。

### math-ebnf

grammar.py は、14977 の 8.1 の構文規則を、関数 1 個に規則 1 個を対応させた再帰下降で構文解析する。字句は次の 6 種類である。

- メタ識別子
- 終端の文字列
- 特殊な列
- 注釈
- 整数
- 記号（=、;、.、|、/、!、,、-、*、括弧）

除外のテストは、除外の因子 $e$ からメタ識別子の定義をたどる有向グラフで行う。閉路があるか、定義のないメタ識別子に到達するとき、exception の行を返す。$T_4$ は定数で、2026-11-28 の時点では「(\*)」を有する。ほかの要素は、formalization.md「確認する点」で決定した後に追加する。

### math-theorems

対応の記録の YAML は checks.md「math-theorems」の欄に加えて次の 3 個の欄を有する。欄の名前はこの設計で決定した。

| 欄 | 値 |
|---|---|
| documents | 定理を述べる qmd のパスの列。$\mathrm{Thm}_{\mathrm{doc}}$ を決定する |
| project | 証明を有するプロジェクトのディレクトリー。comparator.json を有する。欄 project のない行に使用する |
| proof | 証明の SARIF のパス。欄 proof のない行に使用する |

パスは、記録のディレクトリーからの相対パスである。$\mathrm{Thm}_{\mathrm{doc}}$ は documents の qmd の div の集合である。対象の div は、Docs の blocks.py が返す div のうち、id の先頭が次の接頭辞のどれかである div である。

- thm-
- lem-
- cor-
- prp-

記録の 1 個の行は 1 本のブランチである。次の 3 点は [design-branches.md](design-branches.md) の設計のとおりに実装した。

- 行の欄と既存の行の解釈（節「THM の行の欄」と節「既存の行の解釈」）
- 行ごとの kind と行のメッセージ（節「math-theorems の判定」）
- 計算できない値の行（節「計算できない値」）

checks/theorems.py のクラス Judge は、1 回の審査の中で次の値を 1 回計算し、再利用する。

- プロジェクトごとの theorem_names
- SARIF のファイルごとの result
- 文の $H$

Lean の 3 本のブランチは同じ文を共有するので、lake の実行は 1 回である。

statements.stmt(project, name, branch="lean") は、BRANCHES でブランチの系統を決定し、printers/ の系統の関数を呼び出す。$\mathrm{stmt}(t)$ は、関数の出力の空白の連なりを空白 1 個にし、両端の空白を除いた文字列である。$H(\mathrm{stmt}(t))$ は、$\mathrm{stmt}(t)$ を UTF-8 で符号化して計算した SHA-256 を、16 進で記載した文字列である。

| 系統 | name の値 | 文の出力 |
|---|---|---|
| Lean | Lean の宣言の名前 | `lake build` の後、`import` の行と `#check @λ` を有するファイルを `lake env lean` で実行する |
| Rocq | Rocq の定数の修飾名 | adapters/rocq.py の build の後、`Require Import` の行、`Set Printing Width 4000.`、`Check @λ.` を有するファイルを `rocq compile` でコンパイルする |
| Isabelle | 理論の名前.定理の名前 | 理論 Statement（`declare [[show_types, show_sorts]]` と `thm λ`）を、プロジェクトのセッションの上のセッションとしてビルドする。ビルドの記録から Statement の出力を読み込む |
| SMT | 定理の名前 $t$。ファイルは t.smt2 | design-branches-printers.md「SMT」の手順で、宣言の列と $\varphi$ を `\|-` でつなぐ |
| SOS | 定理の名前 $t$。ファイルは t.sos | 証明書の vars、f、g（software/languages-sos.md）の多項式を、Python の Fraction で展開する |

printers/isabelle.py は一時セッションの名前を実行ごとに変える。名前が前の回と同じで今の回のビルドが失敗したとき、`isabelle build_log` は前の回の記録を返すからである（仮説）。

## Interface viewpoint

### 定理の文を承認する画面

plugin.py は次の API と管理 GUI のビュー「定理の文」を有する。ビューのファイルは src/WAISO-harness/gui/math/statements.js である。

| API | 動作 |
|---|---|
| GET /api/waiso-for-math/statements?record= | 記録の行ごとの要素。要素は次の欄を有する。<br>・label、document<br>・branch、name<br>・stmt、sha256<br>・approved_sha256、status<br>・error<br>文を出力できない行では、stmt を空にし、error に理由を記載する。行のない定理は、branch と name を空にし、error を「記録に行がない」にした 1 個の要素である |
| POST /api/waiso-for-math/statements/approve | 本文 {record, label, branch, sha256}。branch を省くと lean にする。statements.approve(record, label, approver, branch, expected) が、ラベルとブランチで選択した行に次の欄を記載する。<br>・statement_sha256：その時点の $H(\mathrm{stmt}(t))$<br>・status：承認<br>・approved_by と approved：承認した人と日付 |

要素の順は documents の定理の順で、同じ定理の中では BRANCHES の順である。ビューの表は次の列を有する。

- 定理、ドキュメント
- ブランチ、宣言
- 形式の文、状態
- ボタン「承認する」

ボタンを置く行は、name を有し、error を有しない行である。

sha256 は人間が画面で参照した文の $H$ である。sha256 が今の $H$ と違うとき、approve は ValueError を送出し、記録を書き換えない。したがって画面を開いた後に文が変わると、承認は拒否される。

statements.approve は、記録の YAML のヘッダーを yaml.safe_dump（sort_keys は偽、allow_unicode は真）で書き換え、本文を変えない。書き換えるのは、選択した行の 4 個の欄である。そのため既存の行は、承認の後も欄 lean を保つ。記録が変わると、organize の P-4 で THM の行は「要更新」になり、人間が THM の新しいバージョンを承認する。

この 2 個の API を呼び出すのは人間である。POST の API は /api/pair の外の POST なので、guard.md の形 B の集合 $\mathcal{A}_h$ に含まれる（society/human_api.py の関数 needs_human）。

## Design rationale

設計のときに確認する 4 個の点の結果は、次のとおりである。この結果は、2026-11-28 の実装と決定 68 による。

- Z の型チェッカー：fuzz（節「math-z」）
- lxml のバージョン：6.2.0
- LaTeXML：Strawberry Perl に追加した。latexmlmath は perl.exe で直接呼び出す。latexmlmath.bat を cmd から呼び出すと、cmd が数式の ^ を削除するからである
- MathML 3 の RelaxNG のスキーマ：data/tools.json の roots の下の waiso-tools/mathml3-rng/mathml3.rng に置いた

H6 の実装で、2026-12-01 に次の点を決定した。

- SMT と SOS の行の name は、定理の名前 $t$ である
- SOS の文は、printers/sos.py が Python の Fraction で計算する
- Isabelle の文は、セッションのビルドで出力する

## Change history

| 日付 | 変更 |
|---|---|
| 2026-11-28 | 最初のバージョン |
| 2026-11-28 | フェーズ 3 の実装に合わせて、次の点を修正した。<br>・checks/ のファイルの構成<br>・mpmath と lxml のバージョン<br>・Z の型チェッカーと、確認する点の 4 項目<br>・latexmlmath の引数と runner.py の役割<br>節「math-z」を追加した |
| 2026-12-01 | 変更 H6 の実装に合わせて、branches.py と printers/ をモジュールの構成に追加し、math-theorems と承認の画面をブランチごとの行にした。テスト設計を design-tests.md に移した |
| 2026-12-02 | 設計の節の見出しを IEEE 1016 の設計ビューポイントの名前にした。証明系の系統の呼び方を「ブランチ」にした。ブランチの種類の数を BRANCHES の要素の数 10 に合わせた |
| 2026-12-03 | 見出しを、ISO/IEC/IEEE 15289:2019 の 7.2 にある項目名にした。略語の表から JSON と SHA-256 を除いた |
