# Software の言語のアダプターの定義

## 範囲

このファイルは、[formalization.md](formalization.md)「言語のアダプター」の $A_\ell = (\mathrm{run}_\ell,\ \mathrm{conv}_\ell,\ \mathrm{map}_\ell)$ の内容を、言語ごとに規定する。明示して対応する言語は、次の 6 個である（決定 46、74）。

- Python
- C と C++
- Rust
- Haskell
- Lean
- JavaScript

JavaScript は、決定 74 で追加した。管理 GUI を記載した JavaScript のファイルについて、試験の結果と網羅率を測定するためである。ほかの言語も、同じ形のアダプターを追加して扱う。実装は src/WAISO-harness/waiso_for_software/adapters にある。JavaScript のアダプターは、2026-11-29 の時点で実装していない。2026-11-25 に、メインエージェントは、言語ごとの試験用のプロジェクトでアダプターを実行した。「アダプターの内容」の表に記載したツールの版は、そのときに測定した版である。JavaScript の行の版は、[languages-javascript.md](languages-javascript.md) の測定の版である。ライセンスは、[software-languages](../survey/software-languages.md)「言語ごとの検査のツール」で、2026-11-24 に確認した値である。調査と決定と測定した事実のどれにもない主張は、文の後に「（仮説）」を付ける。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [formalization.md](formalization.md) | アダプター $A_\ell$ と判定 $\mathrm{judge}_\omega$ の定義、検査の式 |
| [software-languages](../survey/software-languages.md) | ツール、共通の形式、重要度の分類の単位の調査 |
| [generalization.md](../generalization.md) | 所見の分類と扱い |
| [decisions.md](../decisions.md) | 決定 46（明示して対応する言語）と、ほかの決定 |

## 略語

| 略語 | 元の用語 |
|---|---|
| SARIF | Static Analysis Results Interchange Format。OASIS（Organization for the Advancement of Structured Information Standards）が規定した、静的解析の結果の形式 |
| LCOV | lcov の tracefile の形式。網羅率をテキストの記録で有する |
| MC/DC | Modified Condition/Decision Coverage（改良条件判定網羅） |
| CBMC | C と C++ のプログラムを有界モデル検査で検証するツール（C Bounded Model Checker） |
| JUnit XML | 試験の結果を XML で記載する形式。元の形式はツールごとに違う |
| GCC | C と C++ などの処理系（GNU Compiler Collection） |
| GHC | Haskell の処理系（Glasgow Haskell Compiler） |
| MSVC | Microsoft の C と C++ の処理系（Microsoft Visual C++）。Rust の Windows の既定のツールチェーンは、MSVC のリンカーを使用する |
| WSL | Windows で Linux を実行する機能（Windows Subsystem for Linux） |
| ECSS | 欧州宇宙標準化協力機構（European Cooperation for Space Standardization） |

## アダプターの内容

各欄のツールの後の括弧は、版とライセンスである。処理系に含まれるツールには、処理系の版を記載した。「→」は、$\mathrm{conv}_\ell$ で共通の形式に変えることを表す。「⊥」は、$\mathrm{run}_\ell(\omega) = \bot$ である。

| 言語 | 拡張子 | test（JUnit XML） | coverage（LCOV）と $\mathrm{cap}_\ell$ | lint と type（SARIF） | complexity（SARIF） | proof（SARIF） | $U_\ell$ と $\mathrm{map}_\ell$ |
|---|---|---|---|---|---|---|---|
| Python | py、pyi | pytest（9.2.0、MIT）が直接出す | coverage.py（7.17.5、Apache-2.0）の `--branch` が直接出す。$\{\text{stmt},\ \text{dec}\}$ | ruff（0.17.6、MIT）が直接出す。mypy（2.4.1、MIT）の `--output json` の行 → SARIF | radon（6.0.1、MIT）の `cc -j` の JSON → SARIF | ⊥ | パッケージ。ディレクトリーの下の py と pyi のファイル |
| C、C++ | c、h、cc、cpp、cxx、hh、hpp | CTest（CMake 4.3、BSD-3-Clause）の `--output-junit` が直接出す | GCC 16.1 の `-fcondition-coverage` と、`gcov -b -g --json-format --stdout` の JSON → LCOV。$\{\text{stmt},\ \text{dec},\ \text{mcdc}\}$ | GCC 16.1 の `-fdiagnostics-format=sarif-file` が、翻訳単位ごとに直接出す | lizard（1.26.1、MIT）の CSV → SARIF | ⊥ | CMake のターゲット。ターゲットのソースファイル |
| Rust | rs | cargo test（rustc 1.95）の試験ごとの行 → JUnit XML | cargo-llvm-cov（0.9.2、Apache-2.0 OR MIT）が直接出す。$\{\text{stmt}\}$ | `cargo clippy --message-format=json`（rustc 1.95）の compiler-message → SARIF | lizard の CSV → SARIF | Kani（0.68.0、MIT OR Apache-2.0）の要約の行 → SARIF | クレート。Cargo.toml のターゲットのソースファイル |
| Haskell | hs、lhs | cabal test（cabal-install 3.16.1、BSD-3-Clause）のスイートごとの行 → JUnit XML | hpc（0.7.0.2、GHC 9.10.3）の `hpc report --per-module --xml-output` → LCOV。$\{\text{stmt},\ \text{dec}\}$ | hlint（3.10、BSD-3-Clause）の `--sarif` が直接出す。GHC 9.10.3 の `-fdiagnostics-as-json` → SARIF | ⊥ | LiquidHaskell（0.9.10.1.2、BSD-3-Clause）の診断 → SARIF | cabal のコンポーネント。hs-source-dirs の下のモジュール |
| Lean | lean | lake test（Lean 4.36.0、Lake 5.0.0、Apache-2.0）の終了コード → JUnit XML | ⊥。$\emptyset$ | `lake build` の診断 → SARIF | ⊥ | `lake env lean` で実行した `#print axioms` の出力 → SARIF | lakefile の lean_lib。ライブラリーのモジュール |
| JavaScript | js、mjs、cjs | `node --test`（Node.js 22.18.0、MIT（仮説））の junit の報告が直接出す | `node --test --experimental-test-coverage`（Node.js 22.18.0）の lcov の報告が直接出す。$\{\text{stmt},\ \text{dec}\}$（仮説） | ⊥ | lizard（1.26.1、MIT）の CSV → SARIF | ⊥ | ディレクトリー。ディレクトリーの下の js、mjs、cjs のファイルのうち、試験のファイルを除いたもの |

lint と type の欄に 1 個のツールだけを記載した言語では、type の SARIF は、同じ診断のうち level が error のものである。

各言語の注意は、次のとおりである。

### Python

- ツールは、uv の一時の環境で、表の版に固定して実行する。プロジェクトのディレクトリーに環境を作成しない。
- test の段は、pytest を coverage.py の `--branch` の下で実行する。coverage の段は、そのときのデータから LCOV を記載する。
- mypy の JSON の行は、次の項目を有する。
  - file
  - line
  - severity
  - code
  - message
- mypy の severity が error の行は、SARIF の level を error にする。
- radon の関数とメソッドごとの循環的複雑度は、SARIF の result の properties.complexity に追加する。
- MC/DC を測定するツールは、確認できなかった。

### C と C++

- 2026-11-25 の測定は、MSYS2 の GCC 16.1 と CMake 4.3 で行った。
- gcovr 8.8 の LCOV は、MC/DC の記録（MCF、MCH）を記載しない。そのため、アダプターは gcovr を使用しない。
- アダプターは、gcov の JSON の行ごとの値から、ソースファイルごとに LCOV の集計を記載する。式の記号は、次のとおりである。
  - $l$：ソースファイル $s$ の行
  - $\mathit{br}(l)$：行 $l$ の分岐のうち、throw でないもの
  - $\mathit{cd}(l)$：行 $l$ の条件

```math
\mathrm{LF}(s) = \#\{l\}, \quad \mathrm{LH}(s) = \#\{l : \mathrm{count}(l) > 0\}, \quad
\mathrm{BRF}(s) = \sum_l \lvert \mathit{br}(l) \rvert, \quad \mathrm{BRH}(s) = \sum_l \#\{b \in \mathit{br}(l) : \mathrm{count}(b) > 0\}
```

```math
\mathrm{MCF}(s) = \sum_l \sum_{k \in \mathit{cd}(l)} \mathrm{count}(k), \qquad \mathrm{MCH}(s) = \sum_l \sum_{k \in \mathit{cd}(l)} \mathrm{covered}(k)
```

- LCOV は、出力のディレクトリーの下のソースファイルを含まない。このファイルは、CMake が構成の段階で試験的にコンパイルするファイルである。
- GCC は、SARIF を翻訳単位ごとに 1 個書く。アダプターは、全ての SARIF の run を 1 個のファイルにまとめる。

### Rust

- 2026-11-25 の測定は、rustc 1.95 と cargo-llvm-cov 0.9.2 で行った。
- アダプターは、cargo test の出力の「test 名前 ... ok」と「test 名前 ... FAILED」の行から、試験ごとに 1 個の testcase を作成する。ignored の試験は入れない。cargo-nextest は使用しない。
- 診断は、cargo clippy の JSON の行のうち、reason が compiler-message で、主の span を有するものである。主の span は、診断の主な位置を示すソースの範囲で、is_primary が真の span である。clippy-sarif は使用しない。
- cargo は lib と test のターゲットで同じファイルを 2 回コンパイルするので、同じ診断が 2 回出る。アダプターは、次の 4 項目が全て同じ診断を 1 回にする。
  - 規則
  - ファイル
  - 行
  - メッセージ
- 型の誤りは、診断のうち、level が error で、clippy の lint（規則の名前が clippy:: を先頭に有する）でないものである。
- Windows の MSVC のツールチェーンでは、試験が 1 件でも失敗すると、試験のプロセスが profraw を記載しない。そのため、cargo llvm-cov は報告を書けない。アダプターは、test の段の JUnit XML で失敗した試験を、`--skip` で除いて網羅を測定する。つまり、Rust の網羅率は、通った試験だけで測定した値である。
- rustc の `-Z coverage-options` の branch と condition は、不安定版の機能である。アダプターは安定版のツールチェーンを使用するので、$\mathrm{cap}_{\text{Rust}} = \{\text{stmt}\}$ である（仮説）。
- clippy の `cognitive_complexity` は認知的複雑度で、$v(G)$ と別の量である。そのため、複雑度は lizard で測定する。

### Haskell

- 2026-11-25 の測定は、次の版で行った。
  - GHC 9.10.3
  - cabal-install 3.16.1
  - hpc 0.7.0.2
- アダプターは、cabal test の出力の「Test suite 名前: PASS」と「Test suite 名前: FAIL」の行から、スイートごとに 1 個の testcase を作成する。
- 網羅は、`hpc report --per-module --xml-output` で参照する。`--hpcdir` には、mix のディレクトリーを指定する。mix のディレクトリーは、パッケージ名のディレクトリーの親である。hpc のモジュールの名前は「パッケージ/モジュール」の形である。
- hpc の booleans の count は、評価された真偽の式の数である。true と false は、片方の値だけを取った式の数である。そのため、両方の値を取った式の数は $\mathrm{count} - \mathrm{true} - \mathrm{false}$ である。アダプターは、モジュールごとに次の LCOV の集計を記載する。

```math
\mathrm{LF} = \mathrm{boxes}(\mathrm{exprs}), \quad \mathrm{LH} = \mathrm{count}(\mathrm{exprs}), \quad
\mathrm{BRF} = 2\,\mathrm{boxes}(\mathrm{booleans}), \quad \mathrm{BRH} = 2\,(\mathrm{count} - \mathrm{true} - \mathrm{false}) + \mathrm{true} + \mathrm{false}
```

- この集計は、hpc の式の網羅を命令の網羅に、真偽の式の網羅を判定の網羅に対応させる（仮説）。MC/DC を測定するツールはない。
- 型の誤りは、GHC の `-fdiagnostics-as-json` の診断のうち、severity が Error で span を有するものである。
- hlint 3.10 は、cabal の導入先 D:\Haskell\cabal\bin にあり、PATH にないことがある。ハーネスは、データの tools.json の roots の下で hlint を探す。roots は D:/Haskell を含む。
- Haskell の複雑度を測定するツールには、argon（0.4.2.0）と homplexity（0.4.8.1）がある。2026-11-24 の調査では、この 2 個が GHC 9.14.1 で動くことを確認できなかった。アダプターは、この 2 個を使用しない。そのため、$\mathrm{run}_{\text{Haskell}}(\text{complexity}) = \bot$ で、complexity の規則の判定の値は情報不足である。この 2 個が GHC 9.10.3 で動くかは、「確認する点」に挙げた。

### Lean

- 2026-11-25 の測定は、Lean 4.36.0 と Lake 5.0.0 で行った。
- アダプターは、試験の前に `lake check-test` を実行する。`lake check-test` が失敗したときは、lakefile にテストのドライバーがない。このとき、$\mathrm{run}_{\text{Lean}}(\text{test}) = \bot$ である。判定の値は情報不足になる。ドライバーがあるとき、`lake test` の終了コードから、1 個の testcase を作成する。
- lint は、`lake build` の出力の診断（warning と error）である。type は、そのうち level が error の診断である。lake lint は使用しない。
- 網羅率と複雑度を測定するツールは、確認できなかった。

### JavaScript

JavaScript のアダプターの測定の環境、コマンド、各量の注意は、[languages-javascript.md](languages-javascript.md) にある。

## ツールがないときの判定の値

量 $\omega$ の規則 $q$ について、言語 $\ell(\delta)$ のアダプターが値を出せないときの判定の値を、次のように決定する。

```math
z_q(\delta) = \begin{cases}
\text{情報不足} & \mathrm{run}_{\ell(\delta)}(\omega) = \bot,\ \omega \in \{\text{test},\ \text{coverage},\ \text{lint},\ \text{type},\ \text{complexity}\} \\
\text{情報不足} & \omega = \text{coverage},\ m(q) \notin \mathrm{cap}_{\ell(\delta)} \\
\text{対象外} & \omega = \text{proof},\ \mathrm{Thm}(\delta) = \emptyset \\
\text{情報不足} & \omega = \text{proof},\ \mathrm{Thm}(\delta) \ne \emptyset,\ \mathrm{run}_{\ell(\delta)}(\text{proof}) = \bot \\
\text{情報不足} & \omega = \text{proof},\ \mathrm{Thm}(\delta) \text{ を読めない}
\end{cases}
```

$m(q)$ は、規則 $q$ が測定する網羅の種類である。$\mathrm{Thm}(\delta)$ は、成果物が証明すると宣言した定理と証明のハーネスの集合である。情報不足の所見は懸念事項になり、扱いは注意である（[generalization.md](../generalization.md)「所見の分類と扱い」）。ECSS-E-ST-40C の 5.8.3.5d は、試験で網羅できない箇所に、次のどれかを適用することを要求する。

- 分析
- 検査
- 設計のレビュー

網羅率を測定できない言語でも、成果物は、網羅できない箇所に適用したこれらの手段を記録できる。記録は、検査 sw-cov-just が判定する（仮説）。

明示して対応する 6 個の言語で、ツールがない組は次のとおりである。

| 言語 | ⊥ の量 | 網羅の種類の欠け |
|---|---|---|
| Python | proof | mcdc |
| C、C++ | proof | なし |
| Rust | なし | dec、mcdc |
| Haskell | complexity | mcdc |
| Lean | coverage、complexity | stmt、dec、mcdc |
| JavaScript | lint、type、proof | mcdc |

アダプターが量 $\omega$ のツールの呼出しを持っていても、ツールの実行ファイルが端末にないときは、$\mathrm{run}_\ell(\omega) = \bot$ と同じに扱う。例えば、WSL に cargo kani がない端末では、Rust の proof は ⊥ である。

## Lean の証明の検査

この節の内容は、[languages-lean.md](languages-lean.md) にある。

## Rust と Haskell の証明の検査

Rust の Kani と Haskell の LiquidHaskell も、「Lean の証明の検査」と同じ形で記載する。

### Rust の Kani

Kani は、証明のハーネスごとに、次の性質を検証する。

- 未定義動作
- パニック
- 算術のオーバーフロー
- 表明と関数の契約

Kani 0.68.0（CBMC 6.11.0）には、Windows の版がない。ユーザーの決定で、Kani は WSL の既定のディストリビューション（Ubuntu 24.04）に追加した。Windows では、アダプターは wsl から cargo kani を呼ぶ。ビルドの生成物は、出力のディレクトリーの kani-target に置く。WSL のビルドの生成物を、Windows の target と区別するためである。

$\mathrm{conv}_{\text{Rust}}(\text{proof})$ は、Kani が最後に出力する要約のうち、「Verification failed for - 名前」の行から、失敗したハーネスを参照し、ハーネスごとに 1 個の SARIF の result を作成する。出力に「Complete - N successfully verified harnesses」の行がないとき、Kani はハーネスの検査を終えなかった。そのときは、1 個の result を追加する。

### Haskell の LiquidHaskell

LiquidHaskell 0.9.10.1.2 は、GHC のプラグインである。LiquidHaskell を使用するプロジェクトでは、cabal のファイルの build-depends に liquidhaskell を記載し、ghc-options に `-fplugin=LiquidHaskell` を記載する。cabal のファイルが liquidhaskell を使用しないプロジェクトは、$\mathrm{Thm}(\delta) = \emptyset$ である。

LiquidHaskell は、ソルバーの z3 を PATH から呼ぶ。z3 5.3.3 は D:\Programs\z3 にある。ハーネスは、z3 のディレクトリーを PATH の先頭に追加する。$\mathrm{conv}_{\text{Haskell}}(\text{proof})$ は、`cabal build` の出力の「パス:行:列: error:」の診断ごとに、1 個の SARIF の result を作成する。

## 言語を追加するときに記載するもの

言語 $\ell$ を 1 個追加するときは、次のものを記載する。$\mathrm{judge}_\omega$ と、しきい値の表 $\Theta^{0}_{\text{SW}}$ は変えない（仮説）。

| 記載するもの | 数 | 例 |
|---|---|---|
| 拡張子の集合 | 1 個 | Python の py と pyi |
| $\mathrm{run}_\ell(\omega)$ | 量の種類ごとに 1 個。最大 6 個 | `cargo llvm-cov --lcov`、`hlint --sarif` |
| $\mathrm{conv}_\ell(\omega)$ | ツールの出力が共通の形式と違う量ごとに 1 個 | hpc の XML の報告から LCOV、`#print axioms` の出力から SARIF |
| $\mathrm{cap}_\ell$ | 1 個 | Python の $\{\text{stmt},\ \text{dec}\}$ |
| $U_\ell$ と $\mathrm{map}_\ell$ | 1 個 | ビルドの単位と、そのソースファイル |
| PATH にないツールの探し方 | PATH にないツールごとに 1 個 | hlint の cabal/bin/hlint.exe を、tools.json の roots の下で探す |
| ツールの版とライセンス | ツールごとに 1 行 | このファイルの「アダプターの内容」の表の行 |

ツールがない量は、$\mathrm{run}_\ell(\omega) = \bot$ と記載する。その量の規則は、「ツールがないときの判定の値」の式で決定される。

## 確認する点

- Python と Rust の安定版で MC/DC を測定するツール
- Lean の網羅率と複雑度を測定するツール
- Haskell の hpc の式と真偽の式を、命令と判定の網羅に対応させること
- argon と homplexity が GHC 9.10.3 で動くか
- $F_{\text{test}}$ にする JUnit XML の要素の集合（元の形式は、Ant、Jenkins、GoogleTest のようにツールごとに違う）
- C と C++ の証明のツール（CBMC など）を追加するか
- JavaScript の確認する点（languages-javascript.md「確認する点」）

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-24 | 最初の版 |
| 2026-11-25 | メインエージェントが測定した事実に合わせて、次の節を修正した。<br>・アダプターの内容<br>・各言語の注意<br>・Lean の証明の検査<br>・Rust と Haskell の証明の検査<br>測定した版を記載し、測定して確認した箇所の「（仮説）」を外した |
| 2026-11-29 | 決定 74 に従い、次の節と表に JavaScript を追加した。<br>・範囲<br>・アダプターの内容<br>・各言語の注意<br>・ツールがない組<br>・確認する点<br>JavaScript の注意の本文は、字数が F-1 の最大値を超えないよう、languages-javascript.md に記載した。禁止の語の表に従い、2 個の節の名前とほかの語を修正した。レビューの指摘に従い、言語の数を 6 個にし、略語の表に ECSS を追加した |
| 2026-11-30 | 構造の規則 F-1 の字数の最大値を超えたので、節「Lean の証明の検査」を [languages-lean.md](languages-lean.md) に分割した。語彙を分野の標準の用語に修正した |
