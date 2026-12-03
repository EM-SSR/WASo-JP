# ハーネスの変更 H6 の設計記述：形式の文を出力する方法

## Scope

このドキュメントは、[design-branches.md](design-branches.md)「ブランチごとの文の出力」のうち、次の 4 系統で文を出力する方法を規定する。

- Rocq
- Isabelle
- SMT
- SOS

読み手はコードを書くメインエージェントと設計を承認する人間である。次の定義は design-branches.md のものを使用する。

- 記号
- 正規化
- $H$

Lean の系統は既存の関数 stmt の処理のままで、その方法は design-branches.md の表にある。

ツールの動作について確認していない主張には、文の後に「（仮説）」を付ける。

## References

| ドキュメント | 内容 |
|---|---|
| [design-branches.md](design-branches.md) | H6 の設計、記号、正規化、$H$ の定義 |
| [software/languages-sos.md](../software/languages-sos.md) | SOS の証明書の JSON |
| [TMB-SDP](../../../../common_lang_works/docs/math/process/plans/sdp.qmd) | ハーネスの変更 H1〜H6 の一覧 |
| IEEE 1016-2009 | 見出しの出典。設計の節の見出しには、箇条 5 の設計ビューポイントの名前を英語の原文で使用する |
| ISO/IEC/IEEE 15289:2019 | 見出し Scope、References、Glossary、Change history の出典（7.2） |

## Glossary

| 略語 | 元の用語 |
|---|---|
| SMT | Satisfiability Modulo Theories。理論付きの充足可能性 |
| SOS | 二乗和（sum of squares） |
| JSON | JavaScript Object Notation。証明書の形式 |
| UUID | Universally Unique Identifier。一時セッションの名前に使用する識別子 |
| AFP | Isabelle の Archive of Formal Proofs |
| H1、H2、H6 | TMB-SDP「ハーネスの変更が必要な点」の 1 番目、2 番目、6 番目の変更。H1 は Rocq のアダプターを、H2 は Isabelle のアダプターを追加する。H6 は、形式の文の承認を全てのブランチに拡張する |
| TMB-SDP | ツイ数幾何と Common を改訂する開発の計画（Software Development Plan） |

## Algorithm viewpoint

### Rocq

printers/rocq.py は最初に H1 のアダプターの関数 build でプロジェクトをビルドする。ビルドが失敗したら例外 MissingData を送出する。

次に、一時ディレクトリーに Rocq のファイル Statement.v を作成する。Statement.v は次の 3 種類のコマンドをこの順に有する。

1. `Require Import` の行。_CoqProject にある .v ファイルごとに 1 行を置く。モジュールの論理名は _CoqProject の `-R` と `-Q` から決定する。
2. `Set Printing Width 4000.`。長い文が幅で改行されないようにする（仮説）。
3. `Check @λ.`

printers/rocq.py はプロジェクトのルートで `rocq compile` に次の引数を付けて実行する。

- _CoqProject の `-R` と `-Q`
- `-output-directory` と一時ディレクトリー
- Statement.v のパス

文は `rocq compile` の標準出力である。終了コードが 0 以外のときは例外 MissingData を送出する。

`@` を付けると、暗黙の引数も文に含まれる。Lean の `#check @` も同じ目的で `@` を使用する。

文の出力に `Check` を選択した理由は、次のとおりである。`About` は、文のほかに、ライブラリーのパスと引数の情報を出力する（仮説）。この情報は、定理の文と関係のない変更でも変わる（仮説）。

### Isabelle

記号 $s$、$\theta$、$c$ を次のとおりに定義する。$s$ はプロジェクトのセッションの名前で、comparator.json の欄 session の値である。$\theta$ は理論の名前で、$\lambda$ の最初の「.」より前の部分である。$c$ は一時セッションの名前である。$c$ は `WAISO_Statement_` の後に 12 文字をつないだ文字列である。12 文字は UUID を 16 進で記載した文字列の先頭から取る。

printers/isabelle.py は一時ディレクトリーに次の 2 個のファイルを作成する。

ROOT：

```
session c = s +
  theories
    Statement
```

Statement.thy：

```
theory Statement
  imports "s.θ"
begin
declare [[show_types, show_sorts]]
thm λ
end
```

セッション $c$ のビルドには、H2 のアダプター isabelle.py にあるクラス Isabelle の関数 build を使用する。関数 build は、`isabelle build -o quick_and_dirty=false` に、プロジェクトと一時ディレクトリーをそれぞれ `-d` で付けて実行する。AFP があれば、関数 build は AFP も `-A` で付ける。その後、関数 build は `isabelle build_log -v c` でビルドの記録を読み込む。printers/isabelle.py は、ビルドの記録のうち、パスが Statement.thy を指す「Output」の項目を探す。その項目の本文が文である。

$c$ は実行ごとに変える。前の回の文を今の回の文として出力する誤りを防ぐためである。`isabelle build_log` は、指定した名前のセッションについて、最後に完了したビルドの記録を返す（仮説）。そのため $c$ が前の回と同じ名前で今の回のビルドが失敗すると、`isabelle build_log` は前の回の記録を返す（仮説）。

次のとき、printers/isabelle.py は例外 MissingData を送出する。

- Isabelle がない
- ビルドの終了コードが 0 以外である
- ビルドの記録に Statement の「Output」がない

show_types を有効にすると、Isabelle は項の変数と定数に型を付けて出力する（仮説）。show_sorts を有効にすると、型変数にソートを付けて出力する（仮説）。ソートは Isabelle の型クラスの集合で、型変数が属する型クラスを表す。この設定の目的は、人間が承認する文に型を含めることである。

### SMT

SMT のブランチの証明は、主張の否定を最後の assert にした .smt2 のファイルである。ソルバーが unsat を返せば主張は成り立つ。printers/smt.py はプロジェクトのファイル t.smt2 を開き、ソルバーを呼び出さずに次の手順で文を作成する。

1. SMT-LIB のコメントを除く。コメントは `;` から行の終わりまでの文字列である。文字列 `"…"` と記号 `|…|` はそれぞれ 1 個の字句として扱い、その中の `;` をコメントの開始にしない。
2. S 式の列に構文解析する。括弧の数が合わないとき、又は `"` か `|` が閉じていないときは、例外 MissingData を送出する。
3. 属性の付いた項 `(! t :属性 値 …)` を、属性を除いた項 `t` に置き換える。入れ子の項にも同じ置き換えを適用する。
4. push か pop があれば例外 MissingData を送出する。push と pop があると、有効な assert がコマンドの順で変わるからである。
5. 次のコマンドを保持し、ほかのコマンドを除く。
   - set-logic
   - declare-sort、define-sort
   - declare-const、declare-fun
   - define-fun、define-fun-rec
   - assert
6. 保持した最後のコマンドが `(assert (not φ))` の形であることを確認する。この形と違えば例外 MissingData を送出する。

文は、保持したコマンドから最後の assert を除いた列 $D$ と $\varphi$ を、`|-` でつないだ文字列である。S 式は、括弧の内側に空白を置かず、要素の間に空白を 1 個置いて記載する。$D$ のコマンドの間にも空白を 1 個置く。

```math
\mathrm{stmt}_{\text{SMT}}(P, \lambda) = D \ \texttt{|-}\ \varphi
```

t.smt2 がないとき、printers/smt.py は例外 MissingData を送出する。

### SOS

printers/sos.py はプロジェクトのファイル t.sos を開く。t.sos は [software/languages-sos.md](../software/languages-sos.md) の証明書の JSON である。printers/sos.py は t.sos の次の 3 個のキーを参照する。

- vars：変数の名前の列 $x_1, \dots, x_n$
- f：主張の多項式 $f$。$f \ge 0$ を主張する
- g：仮定の多項式 $g_1, \dots, g_m$ の列。各 $g_j \ge 0$ を仮定する。g を省いたとき、仮定の数 $m$ は 0 である

多項式は項の列で、項は指数のベクトルと有理数の文字列（例えば `"-3/4"`）の組である。キー sigma はアダプター sos が恒等式のテストに使用する。printers/sos.py は sigma を参照しない。

printers/sos.py は、Python の Fraction で、各多項式を次のとおりに $\mathbb{Q}[x_1, \dots, x_n]$ の正規形にする。

1. 指数のベクトルが同じ項を、係数の和を係数とする 1 個の項にまとめる。
2. 係数が 0 の項を除く。全ての項を除いたとき、多項式は `0` である。
3. 単項式を次数逆辞書式順序（grevlex）で配置する。次数の大きい単項式が先である。次数が等しければ最後の変数の指数を比べ、指数の小さい単項式を先にする。最後の変数の指数も同じなら、その前の変数の指数で比べる。
4. 単項式は、指数が 0 でない変数を vars の順に `*` でつないで記載する。指数が 2 以上の変数は `x^e` と記載する。
5. 係数は既約分数で記載する。項は次のとおりに記載する。
   - 単項式が 1 のとき：係数
   - 係数が 1 で、単項式が 1 以外のとき：単項式
   - そのほかのとき：`係数*単項式`
6. 項を ` + ` でつなぐ。負の係数の項も ` + ` でつなぐ（例えば `x^2 + -1*y`）。

文は次の文字列である。

```math
\mathrm{stmt}_{\text{SOS}}(P, \lambda) = \texttt{forall}\ x_1 \dots x_n\texttt{.}\ g_1 \texttt{ >= 0 /\textbackslash } \cdots \texttt{ /\textbackslash } g_m \texttt{ >= 0 -> } f \texttt{ >= 0}
```

仮定がないとき（$m = 0$）、文は `forall` $x_1 \dots x_n$`.` $f$ ` >= 0` である。多項式を正規形にするので、項の順や重複が違っても、同じ多項式からは同じ文ができる。

次のとき、printers/sos.py は例外 MissingData を送出する。

- t.sos がない
- t.sos を JSON として読み込めない
- vars か f がない、又は値の型が違う

## Change history

| 日付 | 変更 |
|---|---|
| 2026-12-01 | 最初のバージョン。design-branches.md から 4 系統の節を移した |
| 2026-12-02 | 次の節の処理を、printers/ のモジュールに合わせた。<br>・Rocq：rocq.py<br>・Isabelle：isabelle.py<br>・SMT：smt.py<br>・SOS：sos.py<br>SOS の証明書のキーを vars、f、g にした。Isabelle の文を、一時セッションのビルドで出力する方法にした。略語の表に UUID、AFP、H1、H2、H6、TMB-SDP を追加した。節「範囲」の系統の並びを箇条書にした |
| 2026-12-02 | 設計の節の見出しを IEEE 1016 の設計ビューポイントの名前にし、節「参照するドキュメント」を追加した。証明系の系統の呼び方を「ブランチ」にした |
| 2026-12-03 | 見出しを、ISO/IEC/IEEE 15289:2019 の 7.2 にある項目名にした。範囲は Scope に、参照するドキュメントは References に、略語は Glossary に、変更の履歴は Change history にした |
