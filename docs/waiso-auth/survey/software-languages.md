# waiso-for-software の言語ごとのテストの調査：ツール、共通の形式、重要度の分類の単位

## 範囲

このトピックは、WAISO-Auth の要件のうち、次の二つの項目に関わる。

- **作成するもの**：waiso-for-software は、ソースコードを審査する。審査する言語は、ユーザーの決定 46 で決定された。ほかの言語も後から足せる形にする。明示して対応する言語は、次の 5 個である。
  - Python
  - C と C++
  - Rust
  - Haskell
  - Lean
- **一般化**：分野 Software の検査 $K'_{\text{SW}}$ と、しきい値の既定の値 $\Theta^{0}_{\text{SW}}$ を記載する。しきい値は重要度の分類で変わる。分類はコンポーネントごとに付ける（決定 45）。

出典の記録は [software-languages-evidence.md](evidence/software-languages-evidence.md) にある。重なる WAISO の調査はない。WAISO-Auth の調査では、[software-standards.md](software-standards.md) が重なる。そのファイルには、次の三つがある。

- 網羅率のしきい値
- 循環的複雑度の式
- ECSS のレビューの列

ツールの版とライセンスは、全て 2026-11-24 に公式のページか公式のパッケージの登録簿（PyPI、crates.io、Hackage、GitHub のリリース）で確認した。

結論を先に記載する。調査した 5 個の言語のうち、Lean を除く 4 個の言語では、ツールの出力を、量の種類ごとに一つの共通の形式に統一できる。言語を追加するときは、ツールの呼出しと出力の変換を記載し、判定の部分は変えない（仮説）。重要度の分類は、規格に従ってコンポーネントごとに付ける。分離を示せないコンポーネントは、高い分類を引き継ぐ。詳細は次の節「一般化した問題と結論」にある。

このドキュメントで使用する略語は、次のとおりである。

| 略語 | 元の用語 |
|---|---|
| SARIF | Static Analysis Results Interchange Format。OASIS が規定した、静的解析の結果の形式 |
| OASIS | Organization for the Advancement of Structured Information Standards（標準化団体） |
| LCOV | lcov の tracefile の形式。網羅率のデータをテキストで有する |
| LSP | Language Server Protocol。エディターと言語のサーバーの間のプロトコル |
| MC/DC | Modified Condition/Decision Coverage（改良条件判定網羅）。判定の中の各条件が、判定の結果に独立に影響することを、試験で示す網羅である |
| IEC | International Electrotechnical Commission（国際電気標準会議） |
| CHF | スイスフラン。IEC と ISO（国際標準化機構）の規格の価格の単位 |
| XML、JSON | Extensible Markup Language、JavaScript Object Notation。どちらもデータをテキストで記載する形式 |
| SIL | Safety Integrity Level（安全度水準）。IEC 61508 が安全機能に求める安全度の水準で、1〜4 の 4 段である |
| ECSS | European Cooperation for Space Standardization（欧州で宇宙分野の規格を規定する団体） |
| DTD | Document Type Definition。XML のファイルが有する要素と属性の構成を規定する |
| SRR、PDR | ECSS のレビュー。System Requirements Review（システム要求レビュー）、Preliminary Design Review（基本設計レビュー） |
| FAA、EASA | Federal Aviation Administration（米国連邦航空局）、European Union Aviation Safety Agency（欧州航空安全機関） |
| RTCA | 米国航空無線技術委員会。DO-178C を発行する。元は Radio Technical Commission for Aeronautics の略で、今はこの略称を団体の名前にしている |
| CASS、TOE | CASS は、61508 Association が運営する、IEC 61508 の適合性評価の制度である。TOE は、その評価の指針の項目である |

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [requirements.md](../requirements.md) | WAISO-Auth の要件 |
| [evidence/software-languages-evidence.md](evidence/software-languages-evidence.md) | この調査の出典の記録 |
| [method.md](method.md) | 先行研究を調査するサブエージェントへの指示 |
| [abbreviations.md](abbreviations.md) | 調査で使用する略語 |

## 一般化した問題と結論

一般化した問題は、言語の集合 $L$ が増えても、検査の判定の部分を変えずに済む構成を決定することである。結論は次の四つである。

1. **ツール**：5 個の言語の全てに、次の量を出力するツールがある。
   - 試験の結果
   - 静的解析
   - 型の検査

   Lean については、網羅率と循環的複雑度を測定するツールを確認できなかった。Haskell の複雑度のツールについては、GHC 9.14.1 での動作を確認できなかった。
2. **共通の形式**：Lean を除く 4 個の言語では、ツールの出力を、量ごとに次の共通の形式に統一できる。
   - 試験の結果：JUnit XML
   - 網羅率：LCOV
   - 診断：SARIF 2.1.0

   LCOV は MC/DC の記録を有する。Cobertura XML は MC/DC の要素を有しない。Lean の証明の検査の結果は、`lake check --json` の独自の JSON である。この JSON は、変換のツールを書けば SARIF に統一できる（仮説）。
3. **重要度の分類の単位**：次の 3 本の規格は、どれも、分離を示したソフトウェアのコンポーネントに個別の分類を認める。
   - ECSS-Q-ST-80C
   - IEC 61508-3
   - DO-178C

   分離を示せないコンポーネントは、影響を受ける側の最も高い分類を引き継ぐ。決定 45 の単位は、この 3 本の単位と同じである。
4. **言語を追加するときに記載するもの**：言語を 1 個追加するときは、次の 3 種類を記載する。
   - ツールの呼出し
   - ツールの出力から共通の形式への変換
   - コンポーネントとソースファイルの対応

   判定の関数は、量の種類ごとに一度だけ書く（仮説）。

## 言語ごとの検査のツール

量の種類ごとに、確認したツールを表にする。括弧の中は、確認できた版とライセンスである。ツールが言語の処理系に含まれるときは、処理系の版を記載した。「なし」は、ツールを確認できなかった欄である。

| 言語 | 試験の結果 | 網羅率 | 静的解析、型 | 循環的複雑度 | 証明 |
|---|---|---|---|---|---|
| Python | pytest（9.2.0、MIT） | coverage.py（7.17.5、Apache-2.0）：命令、分岐 | ruff（0.17.6、MIT）、mypy（2.4.1、MIT） | radon（6.0.1、MIT）、lizard（1.26.1、MIT） | なし |
| C、C++ | CTest（CMake 4.5.1、BSD-3-Clause）、GoogleTest（1.18.0、BSD-3-Clause） | gcov（GCC 16.2）、llvm-cov（LLVM 23.1.6）、gcovr（8.8、BSD-3-Clause）：行、分岐、MC/DC | clang-tidy（LLVM 23.1）、GCC の診断 | lizard | なし |
| Rust | cargo test（Rust 1.100.0）、cargo-nextest（0.9.152、Apache-2.0 OR MIT） | cargo-llvm-cov（0.9.2、Apache-2.0 OR MIT）：行。分岐と MC/DC は、どちらも不安定版の機能 | clippy（Apache-2.0 OR MIT）、rustc | lizard | Kani（0.68.0、MIT OR Apache-2.0） |
| Haskell | cabal test（cabal-install 3.18.2.0、BSD-3-Clause） | hpc（GHC 9.14.1）：式、選択肢、宣言、真偽 | hlint（3.10、BSD-3-Clause）、GHC 9.14.1 | argon（0.4.2.0、ISC）、homplexity（0.4.8.1、BSD-3-Clause） | LiquidHaskell（0.9.14.1.1、BSD-3-Clause） |
| Lean | lake test（Lean 4.36.0、Apache-2.0） | なし | lake lint、Lean のエラボレーター | なし | `#print axioms`、`lake check`、`lake comparator` |

各言語のツールの性質は、次のとおりである。

- **Python**：coverage.py の XML は Cobertura と互換である。coverage.py は LCOV も出力する。MC/DC を測定するツールは、[software-standards.md](software-standards.md) と同じく確認できなかった。
- **C と C++**：GCC は `-fcondition-coverage` で条件を計測し、`gcov --conditions` で表示する。clang は `-fcoverage-mcdc` で MC/DC を計測し、`llvm-cov show -show-mcdc` で表示する。lcov 2.6 は、GCC 14.2 以降と LLVM 18.1 以降の MC/DC を取り込む。clang-tidy の `readability-function-cognitive-complexity` は認知的複雑度を測定する。認知的複雑度は、循環的複雑度 $v(G)$ と別の量である。
- **Rust**：rustc の `-Z coverage-options` は block、branch、condition の 3 個の値を取る。値の一覧に mcdc はない。clippy の `cognitive_complexity` は restriction の群にあり、既定では無効である。しきい値の既定は 25 である。clippy のドキュメントは、この lint を測定の道具として使用しないよう求める。Kani は、証明のハーネスごとに性質を検査する。証明のハーネスは、検査する入力の範囲と性質を記載した関数である。Kani が検査する性質は、次の 4 種類である。
  - 未定義動作
  - パニック
  - 算術のオーバーフロー
  - 表明と関数の契約
- **Haskell**：hpc が計数する網羅は、次の 4 種類である。
  - 式
  - 選択肢
  - 宣言
  - ガードと条件の真偽

  argon の試験の範囲は、GHC 9 より前の版である。Hackage の記録では、2024-10-28 の argon のビルドは全て失敗した。homplexity の最後の登録は 2022-10-09 で、試験した GHC は 9.4 までである。
- **Lean**：Lean のエラボレーターは、ソースの構文を、カーネルが検査する項に変換する。この変換をエラボレートと呼ぶ。`sorry` と未完の証明は、公理 `sorryAx` にエラボレートされる。`#print axioms` が `sorryAx` を示したら、その定理か依存する宣言に未完の証明がある。標準の公理でも `sorryAx` でもない公理が示されたら、その定理か依存する宣言は、独自に宣言した公理を使用している。
  - `lake check` は、まず既定のターゲットをビルドして出力する。次に、出力した宣言と証明を、Lean のカーネルにもう一度検査させる。使用する公理が標準の公理だけなら、終了コードは 0 になる。
  - `lake comparator` は、comparator.json の `theorem_names` と `permitted_axioms` で判定する。終了コードの値は、次の 3 個である。
    - 0：受理
    - 1：却下
    - 2：実行の失敗

まとめると、次の量は、5 個の言語の全てについてプログラムが判定できる。

- 試験の結果
- 静的解析
- 型の検査

MC/DC を安定版のツールで測定できる言語は、C と C++ だけである。Lean の網羅率と複雑度は、測定するツールを確認できなかった。

出典は次のとおりである。

- 本文の一部を参照したもの：coverage.py、mypy、ruff、CTest、GoogleTest、gcovr、llvm-cov、GCC、clang-tidy、cargo-llvm-cov、cargo-nextest、clippy、rustc、Kani、GHC、Lean 言語リファレンスの各公式ドキュメント（リンクは出典の記録にある）
- 書誌と要旨を参照したもの：PyPI、crates.io、Hackage、GitHub のリリースの各ページ

## 共通の形式

形式ごとに、版と、5 個の言語のツールが出力できるかを表にする。「変換」は、別のツールで共通の形式に変える欄である。

| 形式 | 版 | Python | C、C++ | Rust | Haskell | Lean |
|---|---|---|---|---|---|---|
| JUnit XML | 一つの仕様を確認できなかった | pytest、mypy、ruff | CTest、GoogleTest | cargo-nextest | 変換：tasty-ant-xml、hspec-junit-formatter | なし |
| LCOV | lcov 2.6 の geninfo(1) | coverage.py | llvm-cov、gcovr | cargo-llvm-cov | 変換：hpc-codecov、hpc-lcov | なし |
| Cobertura XML | coverage-04.dtd | coverage.py | gcovr | cargo-llvm-cov | 変換：hpc-codecov | なし |
| SARIF | 2.1.0 Plus Errata 01 | ruff | GCC。変換：clang-tidy-sarif | 変換：clippy-sarif | hlint | なし |
| LSP の診断 | 3.18 | pyright | clangd | rust-analyzer | haskell-language-server | Lean 4 の言語サーバー |

各形式の性質は、次のとおりである。

- **SARIF**：OASIS の標準である。2.1.0 の最初の版は、2020-03-27 付けで標準として承認された。2023-08-28 の版は Errata 01 を取り込んだ。GCC は `-fdiagnostics-format=sarif-file` で 2.1.0 を記載する。GCC は、2.2 の非公式の草案も試験用に記載できる。hlint は 3.6 で SARIF の出力を追加した。
- **LCOV**：テキストの記録の列である。1 個のソースファイルの区間は `SF:` で始まり、末尾は `end_of_record` である。網羅の記録と集計の記録は、網羅の種類ごとに次のとおりである。
  - 行：`DA:`。集計は `LF`/`LH`
  - 関数：`FNL:`、`FNA:`
  - 分岐：`BRDA:`。集計は `BRF`/`BRH`
  - MC/DC：`MCDC:`。集計は `MCF`/`MCH`
- **Cobertura XML**：DTD の要素は coverage、package、class、line、condition などで、MC/DC の要素はない。
- **JUnit XML**：ツールのドキュメントは、別々の元の形式を挙げる。元の形式は、次のとおりである。
  - GoogleTest：Ant の junitreport
  - tasty-ant-xml：Ant のスキーマ
  - cargo-nextest：Jenkins の形式
- **LSP**：3.18 が現行の版で、3.19 が次の版である。診断は、次の項目を有する。
  - 範囲
  - 重大度（1 Error、2 Warning、3 Information、4 Hint）
  - コード
  - ソース
  - メッセージ

まとめると、Lean を除く 4 個の言語では、次の 3 個の量を、そのままか 1 個の変換のツールで共通の形式にできる。

- 試験の結果
- 網羅率
- 診断

Lean が出力する形式は、LSP の診断と `lake check --json` の JSON である。

出典は次のとおりである。

- 本文の一部を参照したもの：[SARIF 2.1.0 Plus Errata 01](https://docs.oasis-open.org/sarif/sarif/v2.1.0/sarif-v2.1.0.html)（表紙、要旨）、[geninfo(1)](https://man.archlinux.org/man/geninfo.1.en)（tracefile の形式）、[coverage-04.dtd](https://raw.githubusercontent.com/cobertura/cobertura/master/cobertura/src/site/htdocs/xml/coverage-04.dtd)、[LSP 3.18](https://microsoft.github.io/language-server-protocol/specifications/lsp/3.18/specification/)（Diagnostic）
- 書誌と要旨を参照したもの：[LSP の実装の一覧](https://microsoft.github.io/language-server-protocol/implementors/servers/)、hlint の CHANGES.txt、sarif-rs の README

## 重要度の分類の単位

3 本の規格は、分類を次の単位に付ける。

| 規格 | 分類 | 付ける単位と時期 | 分離していないときの扱い |
|---|---|---|---|
| ECSS-Q-ST-80C Rev.2 | A〜D | 製品の分類はシステムの解析で決定する（6.2.2.1、SRR、PDR）。コンポーネントの分類は、供給者が安全性と信頼性の解析で決定する（6.2.2.2、PDR）。各マイルストーンで確認する（6.2.2.6） | あるコンポーネントが、故障の伝搬か共有の資源を通じて、より高い分類のコンポーネントの故障を起こすことがある。これを防げないときは、関わる全てのコンポーネントを、その中で最も高い分類にする（6.2.2.10） |
| IEC 61508-3:2010 | SIL 1〜4 | 安全機能の SIL。要素は系統的能力を有する。系統的能力は、要素の系統的な安全度が、指定した SIL の要求を満たすことの確信の度合いである | 異なる安全度水準（SIL）の安全機能を有するソフトウェアは、独立を設計で示せなければ、全体を最も高い SIL として扱う（7.4.2.5〜7.4.2.10 の群） |
| DO-178C | A〜E | 分離したコンポーネントだけが、個別の水準を有することができる（2.3） | 分離と独立を示せなければ、全てのコンポーネントに、ソフトウェアが寄与する最も重い故障状態の水準を付ける（2.4） |

ECSS の附属書 D.1 は、製品の分類 A〜D を、機能の重大度 I〜IV と補償の手段の有無から決定する。ECSS 6.2.2.10 の注記は、防ぐ手段として次の三つを挙げる。

- 別のハードウェア
- プロセスの隔離
- 共有メモリーの禁止

IEC 61508-3 の附属書 F（参考）は、1 台の計算機の上でソフトウェアの要素が互いに干渉しない技法を挙げる。

コンポーネントの集合を $X$、各コンポーネントの解析で決定した分類を $c_0$ と置く。$I \subseteq X \times X$ は、$x$ が $y$ の故障を起こせて、それを防ぐ手段がない組の関係である。分類の順序を $A \succ B \succ C \succ D$ とすると、ECSS 6.2.2.10 の規則は次の式で記載できる（仮説）。

```math
c(x) = \max_{\succ} \{\, c_0(y) : (x, y) \in I^{*} \,\}
```

$I^{*}$ は $I$ の反射推移閉包である。分離を示した組は、$I$ に入らない。$I$ の組を一つも有しないコンポーネントの分類は、$c_0$ のままである。

まとめると、3 本の規格は、分類をコンポーネントに付け、分離していないコンポーネントには高い分類を引き継がせる。決定 45 の「最小のコンポーネントごと」の分類は、この単位と一致する。3 本の規格が追加するのは、干渉の関係 $I$ と、その関係による引継ぎの規則である。

出典は次のとおりである。

- 本文を参照したもの：[ECSS-Q-ST-80C Rev.2](https://ecss.nl/standard/ecss-q-st-80c-rev-2-software-product-assurance-30-april-2025/)（6.2.2、附属書 D.1）
- 本文の一部を参照したもの：IEC 61508-3:2010 の試し読み（目次、序論）、61508 Association が発行した CASS 評価指針 v3.3（TOE 15）、FAA の DO-178B/C の差分の表
- 書誌と要旨を参照したもの：AbsInt の DO-178 のページ（DO-178C の 2.3 と 2.4 の引用）

## 言語を引数にした検査の形

この節は、waiso-for-software のプロファイル $\Pi_{\text{SW}}$（[formalization/tree.md](../formalization/tree.md) の節「プロファイルが出すデータ」）のうち、検査 $K'_{\text{SW}}$ の形を記載する。

言語 $\ell \in L$ と量の種類 $\kappa \in \{\text{test},\ \text{coverage},\ \text{lint},\ \text{type},\ \text{complexity},\ \text{proof}\}$ について、検査を三つの関数の合成で記載する（仮説）。

```math
K'_{\text{SW}}(\ell, \kappa) = \nu_{\kappa} \circ \tau_{\ell,\kappa} \circ \mathrm{run}(\mathit{cmd}_{\ell,\kappa}), \qquad
\tau_{\ell,\kappa} : f_{\ell,\kappa} \to F_{\kappa}, \qquad
\nu_{\kappa} : (F_{\kappa},\ \theta) \to (\mathit{kind},\ \mathit{location},\ \mathit{value},\ \mathit{message})^{*}
```

$\mathit{cmd}_{\ell,\kappa}$ はツールの呼出し、$f_{\ell,\kappa}$ はツールの出力の形式、$F_{\kappa}$ は共通の形式である。ツールが共通の形式を直接出力するときは、$\tau_{\ell,\kappa}$ は恒等写像である。判定の関数 $\nu_{\kappa}$ は言語によらない。

| $\kappa$ | $F_{\kappa}$ | $\nu_{\kappa}$ が返す所見 |
|---|---|---|
| test | JUnit XML | failure か error を有する testcase ごとに 1 件 |
| coverage | LCOV | 網羅率 $\mathrm{cov}_{\kappa}(x)$ がしきい値 $\theta_{\kappa}(c(x))$ を下回るコンポーネント $x$ ごとに 1 件 |
| lint、type | SARIF 2.1.0 | 重大度がしきい値以上の result ごとに 1 件 |
| complexity | SARIF 2.1.0 | $v(G) > \theta$ の関数ごとに 1 件 |
| proof | SARIF 2.1.0 | 未完の証明、許可にない公理、失敗した証明のハーネスごとに 1 件 |

コンポーネント $x$ の網羅率は、$x$ に属するソースファイルの集合 $\mathrm{files}(x)$ について、LCOV の、ファイルごとの集計の記録を加算して求める。

```math
\mathrm{cov}_{\text{stmt}}(x) = \frac{\sum_{s \in \mathrm{files}(x)} \mathrm{LH}_s}{\sum_{s \in \mathrm{files}(x)} \mathrm{LF}_s}, \qquad
\mathrm{cov}_{\text{dec}}(x) = \frac{\sum \mathrm{BRH}_s}{\sum \mathrm{BRF}_s}, \qquad
\mathrm{cov}_{\text{mcdc}}(x) = \frac{\sum \mathrm{MCH}_s}{\sum \mathrm{MCF}_s}
```

言語を追加するときに記載するものは、次のとおりである。

| 記載するもの | 量 | 例 |
|---|---|---|
| ツールの呼出し $\mathit{cmd}_{\ell,\kappa}$ | 量の種類ごとに 1 個 | `cargo llvm-cov --lcov`、`hlint --sarif` |
| 変換 $\tau_{\ell,\kappa}$ | 出力が共通の形式でない量ごとに 1 個 | hpc の .tix から LCOV、`lake check --json` から SARIF |
| コンポーネントとファイルの対応 $\mathrm{files}$ | 言語ごとに 1 個 | Python のパッケージ、Rust のクレート、Lean のモジュール |

まとめると、言語 1 個に記載するものの数は、次のとおりである。

- 呼出し：最大 6 個
- 変換：出力の形式が共通の形式と違う量の数
- ファイルの対応：1 個

言語を追加しても、判定の関数と、しきい値の表 $\Theta^{0}_{\text{SW}}$ は変えない（仮説）。

## 要件との対応

| 要件の項目 | 一般化した問題 | その問題を扱った研究の結果 |
|---|---|---|
| 作成するもの（言語に対応する検査、決定 46） | 言語ごとのツールの組を決定する | 5 個の言語の全てに、試験の結果、静的解析、型の検査のツールがある。Lean の網羅率と複雑度は確認できなかった |
| 作成するもの（後から足せる形、決定 46） | ツールの出力を共通の形式に統一する | Lean を除く 4 個の言語は、JUnit XML、LCOV、SARIF 2.1.0 に統一できる。LCOV と Cobertura XML のうち、MC/DC の記録を有するのは LCOV である。Lean は独自の JSON を出力する |
| 一般化（$\Theta^{0}_{\text{SW}}$ と分類の単位、決定 45） | 分類を付ける単位と、分離していないときの規則を決定する | ECSS、IEC 61508-3、DO-178C はコンポーネントに付け、分離を示せなければ高い分類を引き継ぐ |
| 一般化（$K'_{\text{SW}}$） | 判定の部分を言語によらずに記載する | 呼出し、変換、判定の合成で記載できる（仮説） |

## これから確認する点

| 確認する点 | 手掛かり | 今分かっている範囲 |
|---|---|---|
| DO-178C の 2.3 と 2.4 の原文 | RTCA の DO-178C、FAA の AC 20-115D、EASA の AMC 20-115D | ツールのベンダーのページの引用と、FAA の差分の表の節の番号だけを参照した |
| IEC 61508-3 の 7.4.2.8 と 7.4.2.9 の原文と、附属書 F の技法 | IEC 61508-3:2010 の本文（CHF 405） | CASS の指針が 7.4.2.5〜7.4.2.10 の目的を記載する |
| 干渉の関係 $I$ を、ソースコードからどこまで作成できるか | 依存の解析、プロセスとメモリーの構成 | ECSS は解析の方法を供給者と顧客の合意で決定する（6.2.2.3） |
| Python と Rust の安定版で MC/DC を測定するツール | PyPI、rustc で不安定版として追跡中の機能 | cargo-llvm-cov の `--mcdc` は不安定版の機能である。rustc の値の一覧に mcdc はない |
| Lean の網羅率と複雑度を測定するツール | Lean の Zulip、Reservoir | 確認できなかった |
| Kani と Lean の結果の機械で参照できる形式 | `cargo kani --help`、`lake check --json` の項目 | `lake check --json` は 1 個の JSON の報告を出力する。項目の名前はドキュメントにない |
| JUnit XML の要素のうち、どの集合を $F_{\text{test}}$ にするか | Ant、Jenkins、GoogleTest、nextest の形式 | 元の形式はツールごとに違う |
| C と C++ の証明のツール（CBMC など）を追加するか | CBMC の公式ページ | Kani は Rust だけを扱う |
| DO-178C の水準 A〜E と IEC の SIL を、ECSS の A〜D に対応させるか（ユーザーが決定する。） | 3 本の分類の定義 | 対応を規定した出典は発見していない |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-30 | 規則 WD-13 が求める範囲、参照するドキュメント、変更の履歴の節を追加した。語彙を分野の標準の用語に修正した |
