# JavaScript の言語のアダプターの定義

## 範囲

このファイルは、JavaScript の言語のアダプター $A_{\text{JavaScript}} = (\mathrm{run},\ \mathrm{conv},\ \mathrm{map})$ の注意を規定する。JavaScript のアダプターは、決定 74 で追加した。管理 GUI（Graphical User Interface）を記載した JavaScript のファイルについて、試験の結果と網羅率を測定するためである。ツール、版、ライセンス、$\mathrm{cap}$、$U$ と $\mathrm{map}$ の値は、[languages.md](languages.md)「アダプターの内容」の表の JavaScript の行にある。languages.md の字数が F-1 の最大値を超えないよう、このファイルに分割した。

JavaScript のアダプターの実装は、src/WAISO-harness/waiso_for_software/adapters/javascript.py にある。2026-11-29 に、ライターが、このファイルに記載した版と動作を測定した。ライターは、試験用の小さなプロジェクトで Node.js と lizard を実行した。測定した事実と決定のどちらにもない主張は、文の後に「（仮説）」を付ける。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [languages.md](languages.md) | 言語のアダプターの表、ほかの言語の注意、ツールがないときの判定の値、言語を追加するときに記載するもの |
| [formalization.md](formalization.md) | アダプター $A_\ell$ と判定 $\mathrm{judge}_\omega$ の定義 |
| [決定 74](../decisions/bootstrap-docs-management-math.md) | JavaScript のアダプターを追加する決定 |

## 略語

| 略語 | 元の用語 |
|---|---|
| LCOV | lcov の tracefile の形式。網羅率をテキストの記録で有する |
| JUnit XML | 試験の結果を XML（Extensible Markup Language）で記載する形式 |
| CSV | Comma-Separated Values |
| SARIF | Static Analysis Results Interchange Format。静的解析の結果の形式 |
| V8 | Node.js が使用する JavaScript の処理系 |
| DOM | Document Object Model。ブラウザーがページを表すオブジェクトの構造 |

## 測定の環境

2026-11-29 の測定は、Windows 11 の Node.js 22.18.0 と、uvx で実行した lizard 1.26.1 で行った。Node.js は、PATH の C:\Program Files\nodejs\node.exe である。Node.js のライセンスは、software-languages の調査で確認していない。

## test と coverage

アダプターは、test と coverage を、1 回の `node --test` で測定する（`run_node`）。$S$ はプロジェクトのディレクトリーで、コマンドの作業のディレクトリーである。$T$ は試験のファイルの glob で、値は `tests/**/*.test.{js,mjs,cjs}` である。$O$ は出力のディレクトリーである。コマンドは、次のとおりである。

```
node --test --experimental-test-coverage
  --test-coverage-include=**/*.js --test-coverage-include=**/*.mjs --test-coverage-include=**/*.cjs
  --test-coverage-exclude=T
  --test-reporter=junit --test-reporter-destination=O/test.xml
  --test-reporter=lcov --test-reporter-destination=O/node-lcov.info
  T
```

- node --test にディレクトリーのパスを指定すると、Node.js 22.18.0 は、そのパスを 1 個のファイルとして参照し、失敗した 1 件の試験として報告した。そのため、アダプターは、ディレクトリーのパスの代わりに glob を指定する。
- 試験が 1 件でも失敗すると、終了コードは 1 である。junit の報告は、試験ごとに 1 個の testcase を有し、失敗した試験の testcase に failure の要素を有する。testcase の classname は、全て test である。
- `--test-coverage-include` を付けないと、LCOV は試験のファイルも含む。そのため、アダプターは、include と exclude の 2 個の引数を付ける。
- Node.js 22.18.0 は、package.json がないディレクトリーでも、import と export の構文で記載した試験のファイルを実行した。

### 試験が読み込む npm のパッケージ

ファイル $S$/tests/npm-packages.txt があるとき、アダプターは、node の環境変数 NODE_PATH を次の式の値にする（`node_env`）。ファイルがなければ、環境変数を変えない。

```math
\mathrm{NODE\_PATH} = \mathrm{join}_{\mathrm{pathsep}}\bigl(\mathrm{dir}(p_1), \dots, \mathrm{dir}(p_k)\bigr)
```

- $p_1, \dots, p_k$ は、npm-packages.txt の行のうち、空の行と # を先頭に有する行を除いた「名前@版」である。
- $\mathrm{dir}(p)$ は、`waiso_auth.jobs.npm_package_directory` の値である。この関数は、`npm exec --yes --package=`$p$ で node を実行し、その node の PATH を参照する。PATH の要素のうち、.bin で終わり、親のディレクトリーに「名前/package.json」があるものを探し、その親のディレクトリー（node_modules）を返す。見付からなければ、例外 MissingData を発生させる。
- `npm exec` は、パッケージを npm の既定のキャッシュに追加する。そのため、パッケージはプロジェクトのディレクトリーに置かれない。
- NODE_PATH は、require の解決にだけ使われる（仮説）。そのため、試験のファイルは、パッケージを `createRequire` で読み込む。

## 網羅率の記録

- LCOV は、ファイルごとに、次の記録と集計を有する。Windows では、SF のパスの区切りが \ である。アダプターは、\ を / に替え、SF を $S$ からの絶対パスにして、$O$/coverage.info に記載する（`run_coverage`、`fix_lcov`）。

| LCOV の項目 | 内容 |
|---|---|
| SF | ソースファイルのパス |
| FN、FNDA | 関数の名前と最初の行、関数を呼んだ回数 |
| BRDA | 分岐ごとの、分岐の位置と実行の回数 |
| DA | 行ごとの実行の回数 |
| LF、LH | 記録した行の数（lines found）と、実行した行の数（lines hit） |
| BRF、BRH | 記録した分岐の数（branches found）と、実行した分岐の数（branches hit） |

- LF は、ファイルの行の数である。注釈の行と空の行も計数する。8 行のファイルで、LF は 8 であった。そのため、stmt の網羅率は、注釈と空の行を含む行の網羅率である。この値を命令の網羅に対応させる（仮説）。
- BRDA は、V8 のブロックの網羅の範囲である。if の分岐のほかに、モジュールの全体と関数の本体の範囲も含む。if を 1 個持つ関数のファイルで、BRF は 3 であった。BRDA の網羅を判定の網羅に対応させる（仮説）。
- どの試験も読み込まなかったファイルは、`--test-coverage-include` に該当しても、LCOV に入らない。そのため、網羅率が高く出る。アダプターは、$U_{\text{JavaScript}}$ のファイルのうち、LCOV が有しないファイルの記録を追加する。記録は、行ごとの `DA:`$i$`,0`、LF = ファイルの行の数、LH = 0 で、BRF と BRH を有しない。$U_{\text{JavaScript}}$ は、$S$ の下の js、mjs、cjs のファイルのうち、$S$/tests、$O$、node_modules の下にないファイルである（`sources`）。
- LCOV を参照する関数 `formats.lcov` は、記録のない集計を 0 にする。そのため、追加した記録は、stmt の網羅率の分母に行の数を加え、dec の網羅率の分子と分母には何も加えない。

### 網羅率の検査が判定する言語

網羅率の検査（sw-cov-stmt、sw-cov-dec、sw-cov-mcdc）は、言語ごとに別の LCOV を参照する。1 個の LCOV で判定するコンポーネントは、次の集合 $X$ である（`coverage_rate.languages_of`）。

```math
\mathrm{langs}(F) = \{\, \ell :\ \mathrm{suf}(A_\ell) \cap \{\mathrm{suffix}(s) : s \in \mathrm{SF}(F)\} \ne \emptyset \,\}, \qquad X = \{\, x :\ \mathrm{lang}(x) \in \mathrm{langs}(F) \,\}
```

$F$ は LCOV のファイル、$\mathrm{SF}(F)$ はその SF の値の集合、$\mathrm{suffix}(s)$ は小文字にした拡張子、$\mathrm{suf}(A_\ell)$ は言語 $\ell$ のアダプターの拡張子の集合である。ほかの言語のコンポーネントは、この LCOV では判定しない。$X$ のコンポーネント $x$ について、検査は次の順に判定する。

1. 網羅の種類 $m$ が $\mathrm{cap}(A_{\mathrm{lang}(x)})$ にないとき、例外 MissingData を発生させる。JavaScript では、$m$ = mcdc のときである。
2. $x$ のファイルが LCOV にあり、全体の数が 0 のとき、比べない。
3. $x$ のファイルが LCOV に 1 個もなく、しきい値が正のとき、網羅率を 0 とする所見を出力する。
4. ほかのとき、網羅率をしきい値と比べる。

## ブラウザーのモジュール

Node.js には、ブラウザーの document と window がない。管理 GUI の試験は、DOM の実装に jsdom 29.1.1（MIT）を使用する。jsdom は、npm-packages.txt に記載し、上の NODE_PATH で読み込む。ユーザーは、2026-11-29 に jsdom 29.1.1 を承認した（npm-packages.txt の注釈）。試験の環境のファイル gui/tests/window.mjs は、jsdom で index.html を開き、ブラウザーの大域の名前を置く。document と window を使用するモジュールは、この環境で試験のファイルから import する。

## ほかの量

- complexity は、lizard の `--csv` の行から、関数ごとの循環的複雑度を参照する。if を 1 個持つ関数で、複雑度は 2 であった。アダプターは、CSV の file の列を絶対パスにしてから変換する（`run_complexity`）。SARIF への変換は、C、C++ のアダプターと同じである。
- lint と type のツールは、まだ決定していない。そのため、$\mathrm{run}_{\text{JavaScript}}(\text{lint}) = \mathrm{run}_{\text{JavaScript}}(\text{type}) = \bot$ である。
- 証明のツールはない。$\mathrm{Thm}(\delta) = \emptyset$ なので、proof の規則の判定の値は対象外である。

## 確認する点

- JavaScript の lint と type のツール
- Node.js の行の網羅とブロックの網羅を、命令と判定の網羅に対応させること

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-29 | 最初の版。決定 74 に従い、JavaScript のアダプターの注意を記載した。レビューの指摘に従い、LCOV の項目の表を追加し、測定の文の主語と述語を修正した |
| 2026-11-29 | アダプターの実装（javascript.py）に合わせ、コマンド、NODE_PATH の作成の方法、LCOV の修正の手順、$U_{\text{JavaScript}}$ を記載した。網羅率の検査が LCOV の SF の拡張子で判定する言語を決め、ほかの言語のコンポーネントを判定しないこと（coverage_rate.py の `languages_of`）を記載した。LCOV にないファイルの判定の網羅の扱いを、コードに合わせて修正した。DOM の実装を jsdom 29.1.1 にし、確認する点から除いた。`npm_package_directory` が返すディレクトリーを、コード（waiso_auth/jobs.py）に合わせて修正した |
