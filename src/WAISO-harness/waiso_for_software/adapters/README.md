# adapters

言語のアダプター $A_\ell = (\mathrm{run}_\ell,\ \mathrm{conv}_\ell,\ \mathrm{map}_\ell)$ である。表の版とライセンスは docs/waiso-auth/software/languages.md「アダプターの内容」にある。

| モジュール | 言語 | 書かない量（⊥） | 別に導入が必要なツール |
|---|---|---|---|
| python.py | Python | proof | なし。uv の一時の環境で、版を固定して実行する。試験と型の検査の環境には、プロジェクトの requirements.txt か pyproject.toml のライブラリーも入れる |
| c.py | C、C++ | proof | なし。GCC、CMake、CTest。gcovr と lizard は uv で実行する |
| rust.py | Rust | なし | cargo-llvm-cov（coverage）、Kani（proof） |
| haskell.py | Haskell | complexity | hlint（lint）、LiquidHaskell（proof）。hpc は GHC に付く |
| lean.py | Lean 4 | coverage、complexity | なし。lake |
| lean_kernels.py | Lean 4 の独立なカーネル nanoda と lean4lean（proof だけ） | test、coverage、lint、type、complexity | nanoda_bin（ツールチェーンに付属）。lean4lean はソースからビルドしたもの（roots の下の lean4lean-src） |
| rocq.py | Rocq（GeoCoq と mathcomp の量化子消去を含む） | test、coverage、complexity | Rocq Platform（rocq、rocqchk）。GeoCoq は roots の下の GeoCoq-*-src/theories |
| isabelle.py | Isabelle | test、coverage、complexity | Isabelle（付属の Cygwin の bash で実行する）。AFP は roots の下の afp-*/thys |
| smt.py | SMT のソルバー z3 と cvc5（proof だけ） | test、coverage、lint、type、complexity | Z3、cvc5、Ethos と cvc5 の CPC の定義（Cpc.eo） |
| sos.py | SOS（二乗和）の証明書（proof だけ） | test、coverage、lint、type、complexity | なし。Fraction の正確な計算 |
| lizard.py | C、C++、Rust の complexity | なし | なし。uv で実行する |

## 言語を追加する

1. このディレクトリーにモジュールを 1 個書く。モジュールは、量ごとに Step(run, conv) を持つ Adapter を register() する。
   - run(プロジェクト, 出力のディレクトリー) は、ツールの出力のファイルを返す。
   - conv(ツールの出力, 共通の形式のパス) は、共通の形式のファイルを書いて返す。ツールが共通の形式を直接書くときは、conv を省く。
   - 測定するツールがない量は、Step の代わりに None を置く。
   - cap は、測定できる網羅の種類（stmt、dec、mcdc）の集合である。
2. \_\_init\_\_.py の最後の import の行に、モジュールの名前を追加する。
3. languages.md の「アダプターの内容」の表に、行を追加する。

checks/ と、しきい値の表は変えない。

## 落とし穴

- PATH にない外部のツールは、locate() が、環境変数、PATH、data/tools.json の roots の順に探す。
- Isabelle の build_log は、セッションの名前で最後のビルドの記録を読む。検査のセッションの名前は実行ごとに変える。同じ名前だと、ビルドに失敗した回に前の回の記録を読む。
- Rocq の Redirect は、Print Assumptions が失敗しても空の出力のファイルを作る。定理ごとのコンパイルの終了コードで判定する。
- z3 の nlqsat は、自由な定数（declare-const）を持つ文に unknown を返す。主張の否定は、量化子付きの閉じた文で書く。
- cvc5 の証明の出力は、外側の括弧の一覧である。Ethos に入力する前に外側の括弧を除き、Cpc.eo の include の行を付ける。
- leanexport は、存在しない名前を -- の後に指定しても、meta の 1 行を出力して終了コード 0 で終了する。宣言の有無で判定する。
- lean4lean の --fresh は 1 個のモジュールにしか使えない。名前 W は W と W.A の一覧に展開されるので、他のモジュールの接頭辞の名前は指定しない。

- ツールの実行ファイルがないとき、call() は ToolMissing を送る。produce() は、その量を「ツールがない」として報告し、ほかの量を続ける。
- 試験が失敗しても、ツールの終了コードは見ない。失敗の数は、共通の形式のファイルから checks が計数する。
- Lean の証明の検査は、comparator.json の theorem_names の定理ごとに #print axioms を実行する。lake の版が上がって出力の文が変わると、lean.py の AXIOMS の正規表現が当たらなくなり、全ての定理が「カーネルの検査の失敗」になる。
