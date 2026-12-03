# 言語ごとの検査：出典の記録

[software-languages.md](../software-languages.md) に書いた数値と主張の出典である。ツールの版とライセンスは、全て 2026-11-24 に確認した。

## ツールの版とライセンス

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| Python のツールの版とライセンス | [PyPI の JSON の API](https://pypi.org/pypi/pytest/json) の各パッケージ | info | pytest 9.2.0 MIT、coverage 7.17.5 Apache-2.0、ruff 0.17.6 MIT、mypy 2.4.1 MIT、radon 6.0.1 MIT、lizard 1.26.1 MIT、gcovr 8.8 BSD-3-Clause、pyright 1.1.414 MIT |
| Rust のツールの版とライセンス | [crates.io の API](https://crates.io/api/v1/crates/cargo-llvm-cov) の各クレート | crate、versions | cargo-llvm-cov 0.9.2、cargo-nextest 0.9.152、kani-verifier 0.68.0、clippy-sarif 0.8.0 MIT、clang-tidy-sarif 0.8.0 MIT |
| CMake の版とライセンス | [Kitware/CMake のリリース](https://github.com/Kitware/CMake/releases) | latest | v4.5.1、2026-11-19、BSD-3-Clause |
| GoogleTest の版 | [google/googletest のリリース](https://github.com/google/googletest/releases) | latest | v1.18.0、2026-08-10、BSD-3-Clause |
| LLVM の版とライセンス | [llvm/llvm-project のリリース](https://github.com/llvm/llvm-project/releases)、[LICENSE.TXT](https://github.com/llvm/llvm-project/blob/main/LICENSE.TXT) | latest、冒頭 | llvmorg-23.1.6、2026-11-17。「The LLVM Project is under the Apache License v2.0 with LLVM Exceptions」 |
| GCC の版 | [GCC のトップページ](https://gcc.gnu.org/) | Releases | 「GCC 16.2 released [2026-08-07]」 |
| Rust の版 | [rust-lang/rust のリリース](https://github.com/rust-lang/rust/releases) | latest | 1.100.0、2026-11-12 |
| clippy のライセンス | [rust-clippy の README](https://github.com/rust-lang/rust-clippy) | License | Apache License 2.0 か MIT を選べる |
| Kani のライセンス | [model-checking/kani](https://github.com/model-checking/kani) | README | 「Kani is distributed under the terms of both the MIT license and the Apache License (Version 2.0).」 |
| Haskell のツールの版とライセンス | [Hackage](https://hackage.haskell.org/) の各パッケージの .cabal | version、license | cabal-install 3.18.2.0 BSD-3-Clause、hpc 0.7.0.2 BSD-3-Clause、hlint 3.10 BSD-3-Clause、tasty-ant-xml 1.1.9 BSD3、hspec-junit-formatter 1.3.1.1 MIT、hpc-codecov 0.6.4.1 BSD-3-Clause、hpc-lcov 1.2.0 BSD3、liquidhaskell 0.9.14.1.1 BSD-3-Clause |
| GHC の版 | [GHC のユーザーガイド](https://downloads.haskell.org/ghc/latest/docs/users_guide/using.html) | 表題 | 「Glasgow Haskell Compiler 9.14.1 User's Guide」 |
| Lean の版とライセンス | [leanprover/lean4 のリリース](https://github.com/leanprover/lean4/releases) | latest | v4.36.0、2026-11-16、Apache-2.0 |

## 言語ごとのツールの機能

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| pytest の JUnit XML | [pytest の出力](https://docs.pytest.org/en/stable/how-to/output.html) | Creating JUnitXML format files | 「To create result files which can be read by Jenkins or other Continuous integration servers, use this invocation:」 |
| coverage.py の XML は Cobertura と互換 | [coverage xml](https://coverage.readthedocs.io/en/latest/commands/cmd_xml.html) | 本文 | 「in a format compatible with Cobertura」 |
| coverage.py の報告の種類 | [coverage のコマンド](https://coverage.readthedocs.io/en/latest/commands/index.html) | 一覧 | report、html、xml、json、lcov、annotate |
| ruff の出力の形式 | [ruff の設定](https://docs.astral.sh/ruff/configuration/) | ruff check の --output-format | concise、full、json、json-lines、junit、grouped、github、gitlab、pylint、rdjson、azure、sarif |
| mypy の JUnit XML と JSON | [mypy のコマンドライン](https://mypy.readthedocs.io/en/stable/command_line.html) | --junit-xml、--output | 「Causes mypy to generate a JUnit XML test result document with type checking results.」 |
| CTest の JUnit XML | [ctest(1)](https://cmake.org/cmake/help/latest/manual/ctest.1.html) | --output-junit | CMake 3.21 で追加。JUnit XML の形式で書く |
| GoogleTest の XML の元の形式 | [GoogleTest Advanced](https://google.github.io/googletest/advanced.html) | Generating an XML Report | 「The report is based on the junitreport Ant task.」 |
| gcovr の出力の形式 | [gcovr の出力](https://gcovr.com/en/stable/output/index.html) | 一覧 | Text、HTML、CSV、JSON、Markdown、Clover、Cobertura、Coveralls、SonarQube、JaCoCo、LCOV |
| GCC の条件の網羅 | [GCC の計測の選択肢](https://gcc.gnu.org/onlinedocs/gcc/Instrumentation-Options.html) | -fcondition-coverage | 「Add code so that program conditions are instrumented.」。表示は `gcov --conditions` |
| llvm-cov の出力と MC/DC | [llvm-cov](https://llvm.org/docs/CommandGuide/llvm-cov.html) | export、show | export の形式は text（JSON）と lcov。show の `-show-mcdc` は MC/DC を示す |
| lcov が取り込む MC/DC | [geninfo(1)](https://man.archlinux.org/man/geninfo.1.en) | --mcdc-coverage | 「MC/DC coverage capture is supported for GCC versions 14.2 and higher, or LLVM versions 18.1 and higher.」 |
| clang-tidy の出力 | [clang-tidy 23.1.0](https://releases.llvm.org/23.1.0/tools/clang/tools/extra/docs/clang-tidy/index.html) | --help | `--export-fixes` は YAML。SARIF の選択肢はない |
| clang-tidy の開発版の SARIF | [clang-tidy の開発版](https://clang.llvm.org/extra/clang-tidy/) | --help | 24.0.0git の `--experimental-sarif-export`。「File in which to store diagnostics in SARIF format.」 |
| clang-tidy の認知的複雑度 | 同上 | 検査の一覧 | readability-function-cognitive-complexity |
| cargo-llvm-cov の出力と不安定版の機能 | [cargo-llvm-cov](https://github.com/taiki-e/cargo-llvm-cov) | --help | --json、--lcov、--cobertura、--codecov、--text、--html。`--branch` と `--mcdc` は「(unstable)」 |
| rustc の網羅の水準 | [coverage-options](https://doc.rust-lang.org/beta/unstable-book/compiler-flags/coverage-options.html) | 本文 | 値は block、branch、condition。mcdc は一覧にない |
| cargo-nextest の JUnit XML | [nextest の JUnit](https://nexte.st/docs/machine-readable/junit/) | 本文 | 「Nextest adheres to the Jenkins XML format.」 |
| cargo の JSON の出力 | [Cargo の外部ツール](https://doc.rust-lang.org/cargo/reference/external-tools.html) | JSON messages | 「The "compiler-message" message includes output from the compiler, such as warnings and errors.」 |
| clippy の cognitive_complexity | [clippy の lint の一覧](https://clippy.rust-lang.org/master/index.html) | cognitive_complexity | 群は restriction、既定は allow、cognitive-complexity-threshold の既定は 25 |
| clippy の出力を SARIF に変換する | [sarif-rs の README](https://github.com/psastras/sarif-rs) | 本文 | `cargo clippy --message-format=json \| clippy-sarif \| sarif-fmt` |
| Kani が検査する性質 | [Kani のドキュメント](https://model-checking.github.io/kani/) | 本文 | 未定義動作、パニック、算術のオーバーフロー、表明と関数の契約 |
| lizard の対応する言語と出力 | [lizard の README](https://github.com/terryyin/lizard) | 対応する言語 | C/C++、Python、Rust などを含む。Haskell と Lean は含まない。出力は CSV、HTML、XML |
| hpc が計数する網羅 | [GHC のユーザーガイド、hpc](https://downloads.haskell.org/ghc/latest/docs/users_guide/profiling.html) | Observing Code Coverage | 宣言、選択肢、式の網羅と、真偽の網羅 |
| GHC の診断の JSON | [GHC のユーザーガイド](https://downloads.haskell.org/ghc/latest/docs/users_guide/using.html) | -fdiagnostics-as-json | 「The format follows the JSON Lines convention」。スキーマは diagnostics-as-json-schema-1_1.json |
| hlint の機械で読める出力 | [hlint の CmdLine.hs](https://github.com/ndmitchell/hlint/blob/master/src/CmdLine.hs)、[CHANGES.txt](https://github.com/ndmitchell/hlint/blob/master/CHANGES.txt) | cmdJson、cmdCC、cmdSARIF、3.6 | `--json`、`--cc`、`--sarif`。3.6 の「#1482, support SARIF output」 |
| hpc-codecov の出力 | [hpc-codecov](https://hackage.haskell.org/package/hpc-codecov) | README | 「Codecov JSON coverage report, LCOV tracefile report, or Cobertura XML report」 |
| tasty-ant-xml の形式 | [tasty-ant-xml](https://hackage.haskell.org/package/tasty-ant-xml) | 説明 | 「A tasty ingredient to output test results in XML, using the Ant schema.」 |
| cabal test の説明 | [cabal のコマンド](https://cabal.readthedocs.io/en/stable/cabal-commands.html) | cabal test | JUnit と XML の出力に触れていない |
| argon の状態 | [argon](https://hackage.haskell.org/package/argon) | README、ビルドの状態 | GHC 8.0.2 以上 9 未満で試験。2024-10-28 のビルドは全て失敗 |
| homplexity の状態 | [homplexity](https://hackage.haskell.org/package/homplexity) | 版、登録日 | 0.4.8.1、2022-10-09、試験した GHC は 9.4 まで |
| LiquidHaskell の説明 | [liquidhaskell](https://hackage.haskell.org/package/liquidhaskell) | synopsis | 「Liquid Types for Haskell」 |
| Lean の sorryAx と #print axioms | [Lean の証明の検証](https://lean-lang.org/doc/reference/latest/ValidatingProofs/) | 本文 | 「If sorryAx is reported, then this theorem or one of its dependencies uses sorry or is otherwise incomplete.」 |
| lean4checker の動作 | 同上 | lean4checker | 構築時に保存された宣言と証明を読み、カーネルにもう一度検査させる |
| lake test の判定 | [Lake](https://lean-lang.org/doc/reference/latest/Build-Tools-and-Distribution/Lake/) | Test and Lint Drivers | 実行ファイルとスクリプトは 0 でない終了コードを試験の失敗とする。ライブラリーはエラボレートの誤りを失敗とする |
| lake check の手順と JSON | 同上 | lake check | 「lake check builds the root package's default targets, exports them, and replays the result through Lean's kernel.」 |
| lake comparator の設定と終了コード | 同上 | lake comparator | comparator.json の theorem_names と permitted_axioms。終了コードは 0、1、2 |

## 共通の形式

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| SARIF の版と状態 | [SARIF 2.1.0 Plus Errata 01](https://docs.oasis-open.org/sarif/sarif/v2.1.0/sarif-v2.1.0.html) | 表紙 | 「OASIS Standard incorporating Approved Errata」、2023-08-28。2020-03-27 の OASIS 標準に Errata を取り込んだ |
| GCC が書く SARIF の版 | [GCC の診断の書式](https://gcc.gnu.org/onlinedocs/gcc/Diagnostic-Message-Formatting-Options.html) | -fdiagnostics-format | sarif-stderr と sarif-file は 2.1.0。`version=2.2-prerelease` は試験用の非公式の草案 |
| LCOV の記録の種類 | [geninfo(1)](https://man.archlinux.org/man/geninfo.1.en) | Tracefile format | SF、FNL、FNA、BRDA、MCDC、DA、BRF/BRH、MCF/MCH、LF/LH、end_of_record。Arch Linux の lcov 2.6-1 の版 |
| Cobertura の DTD の要素 | [coverage-04.dtd](https://raw.githubusercontent.com/cobertura/cobertura/master/cobertura/src/site/htdocs/xml/coverage-04.dtd) | ELEMENT | coverage、sources、packages、package、classes、class、methods、method、lines、line、conditions、condition |
| LSP の現行の版 | [LSP 3.18](https://microsoft.github.io/language-server-protocol/specifications/lsp/3.18/specification/) | 冒頭 | 「This document describes the current 3.18.x version of the language server protocol.」。3.19 は Upcoming |
| LSP の診断の重大度 | 同上 | DiagnosticSeverity | Error 1、Warning 2、Information 3、Hint 4 |
| 5 個の言語の言語サーバー | [LSP の実装の一覧](https://microsoft.github.io/language-server-protocol/implementors/servers/) | 表 | Pyright、clangd、Rust Analyzer、Haskell Language Server、Lean4 の Language Server |

## 重要度の分類の単位

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| 製品の分類はシステムの解析で決定する | [ECSS-Q-ST-80C Rev.2](https://ecss.nl/wp-content/uploads/2025/05/ECSS-Q-ST-80C-Rev.2(30April2025).pdf) | 6.2.2.1 | 「Criticality classification of software products [PAF, -; SRR, PDR]」 |
| コンポーネントの分類は供給者の解析で決定する | 同上 | 6.2.2.2 | 「in order to determine the criticality of the individual software components」 |
| 各マイルストーンで分類を確認する | 同上 | 6.2.2.6 | 「to confirm the criticality category of software components」 |
| 解析の方法は供給者と顧客の合意で決定する | 同上 | 6.2.2.3b | 「Methods and techniques for software dependability and safety analysis shall be agreed between the supplier and customer.」 |
| 分離していないコンポーネントの扱い | 同上 | 6.2.2.10 | 「then all the involved components shall be classified at the highest criticality category among them.」 |
| 防ぐ手段の例 | 同上 | 6.2.2.10 の注記 | 別のハードウェア、プロセスの隔離、共有メモリーの禁止（segregation and partitioning） |
| 製品の分類 A〜D の決定の方法 | 同上 | 附属書 D.1、表 D-1 | 機能の重大度 I〜IV と、補償の手段の有無で決定する |
| ECSS-E-ST-40C も Q-ST-80 の分類を使う | [ECSS-E-ST-40C Rev.1](../../../sources/standards/process/ecss-2025-e-st-40c-rev1-software.pdf) | 3.2.7、附属書 R | 「software of criticality category A, B or C」 |
| IEC 61508-3 の要素の系統的能力 | [IEC 61508-3:2010 の試し読み](https://www.vde-verlag.de/iec-normen/preview-pdf/info_iec61508-3%7Bed2.0%7Db.pdf) | 序論 | 「introduces systematic capability which applies to an element」 |
| IEC 61508-3 の附属書 F | 同上 | 目次 | 「Annex F (informative) Techniques for achieving non-interference between software elements on a single computer」 |
| 異なる SIL の機能を持つソフトウェアの扱い | [CASS の指針 v3.3](https://61508.org/wp-content/uploads/2023/12/CASS-GUIDE-508-SW-IEC61508-3-Software-TOES-v3.3.pdf) | TOE 15、42 ページ | 「all of the software shall be treated as belonging to the highest SIL, unless adequate independence」。条項は 7.4.2.5〜7.4.2.10 |
| DO-178C の節の構成 | [FAA の DO-178B/C の差分の表](https://www.faa.gov/sites/faa.gov/files/aircraft/air_cert/design_approvals/air_software/differences_tool.pdf) | 目次、2.4.1 | 2.3 は安全性の評価とソフトウェアの水準、2.4.1 は Partitioning |
| DO-178C の分離していないときの水準 | [AbsInt の DO-178 のページ](https://www.absint.com/qualification/do-178b.htm) | 本文 | DO-178C の 2.4 の引用。「all components are assigned the software level associated with the most severe failure condition」 |

## 経緯

- 2026-11-24：method.md、requirements.md、decisions.md の決定 45 と 46、formalization/tree.md、同じ調査の software-standards.md と出典の記録を読んだ。
- ECSS-Q-ST-80C Rev.2 は、ECSS の規格のページにある PDF を curl でスクラッチパッドの新しいディレクトリーに置き、スクラッチパッドの venv の PyMuPDF を `-I` 付きで実行してテキストにした。6.2.2 と附属書 D.1 を読んだ。
- IEC 61508-3 は、IEC の販売サイトの試し読みが HTML を返したので、VDE Verlag が置く IEC の試し読みの PDF を読んだ。試し読みは箇条 6 までで、7.4.2 の本文を含まない。7.4.2 の内容は、61508 Association の CASS の指針から取った。
- DO-178C の本文は入手していない。FAA の差分の表で節の番号を、AbsInt のページで 2.4 の引用を確認した。FAA の TC-17/67 の報告書も読んだが、該当する文はなかった。
- ツールの版とライセンスは、PyPI、crates.io、Hackage の API と、GitHub のリリースの API で取った。GitHub の API は途中で回数の制限に達したので、lizard、cppcheck の GitHub の情報は取れなかった。cppcheck は表に入れていない。
- ツールの機能と出力の形式は、各公式ドキュメントを WebFetch で読んだ。ruff の設定のページの一覧には sarif がなく、コマンドラインのヘルプの一覧には sarif があった。ドキュメントには、コマンドラインのヘルプの一覧を書いた。
- lcov の geninfo(1) は、GitHub のリポジトリーに man のファイルがなかったので、Arch Linux の man のページ（lcov 2.6-1）を読んだ。
- Lean の `--json` の選択肢は、公式ドキュメントで確認できなかった。`lake check --json` と `lake comparator --json` は Lake のリファレンスで確認した。
