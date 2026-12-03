---
name: waiso-for-software
description: ソフトウェアの成果物を作り、認証官に出す前に規格に沿って審査する。言語のアダプターで、Python などのソースから試験の結果と網羅率の記録を作るときに使う。ソースから診断の記録を作るときにも使う。試験の失敗と網羅率を検査するときにも使う。静的解析と型の検査の指摘を検査するときにも使う。循環的複雑度と ISO/IEC 5055 の弱点を検査するときにも使う。証明を検査するときにも使う。重要度の分類の記録とトレース行列を qmd で書き、検査するときにも使う。言語のアダプターを追加するときにも使う。Software の工程の表で、工程のレビュー（システム要求レビュー SRR から運用準備レビュー ORR まで）に出す成果物を準備するときにも使う。ニューラルウェアの成果物にある Python のソースを審査するときは、スキル waiso-for-neuralware も読む。審査の共通の手順はスキル waiso-auth に、規格のデータはスキル waiso にある。
---

# waiso-for-software でソフトウェアを審査する手順

waiso-for-software は、ソフトウェアのプロファイルである。分野の名前は SW である。waiso-for-software は、waiso-auth に次のものを追加する。

- 言語のアダプター
- Software の検査
- Software の成果物の型
- Software の工程の表

waiso-for-neuralware は、このプロファイルの上に作る（決定 38）。ニューラルウェアの成果物にも、Software の規則と検査が当たる。

スキル waiso-auth には、次の手順がある。

- 成果物の型の決定の方法
- 判定の値
- 所見の分類と扱い
- 提出の条件
- レビューを通る条件

規格の一覧、和訳、用語集、規則の表を読む手順は、スキル waiso にある。

パスは全て、WASo-JP のリポジトリーのルートからの相対パスである。設計の理由は、次のファイルにある。

- docs/waiso-auth/software/formalization.md：Software のプロファイルの規格、成果物の型、言語のアダプター、検査、しきい値、重要度の分類、工程
- docs/waiso-auth/software/languages.md：5 個の言語のアダプターの内容、ツールの版、ツールがないときの判定の値、言語を追加するときに書くもの
- docs/waiso-auth/software/criticality-record.md：重要度の分類の記録の欄と探し方、評価の日付
- docs/waiso-auth/software/process.md：Software の工程と成果物の表
- docs/waiso-auth/decisions.md の決定 14、34、38、42、45：工程、規格、Neuralware との関係、しきい値、重要度の分類

実装は src/WAISO-harness/waiso_for_software にある。モジュールの一覧は、src/WAISO-harness/waiso_for_software/README.md にある。サブエージェントは、src/WAISO-harness のファイルを変えない。

## 略語

| 略語 | 元の用語 |
|---|---|
| JUnit XML | 試験の結果の共通の形式 |
| LCOV | 網羅率の記録の共通の形式 |
| SARIF | 静的解析の結果の交換の形式（Static Analysis Results Interchange Format）。版は 2.1.0 |
| MC/DC | 改良条件判定網羅（Modified Condition/Decision Coverage） |
| CWE | ソフトウェアの弱点の一覧（Common Weakness Enumeration） |
| NIST | 米国国立標準技術研究所（National Institute of Standards and Technology） |
| ECSS | 欧州宇宙標準化協力機構（European Cooperation for Space Standardization） |
| PCB、CAD | プリント基板（Printed Circuit Board）、コンピューターによる設計（Computer-Aided Design） |
| SRR | システム要求レビュー（System Requirements Review） |
| PDR | 基本設計レビュー（Preliminary Design Review） |
| CDR | 詳細設計レビュー（Critical Design Review） |
| QR | 適格性確認レビュー（Qualification Review） |
| AR | 受入れレビュー（Acceptance Review） |
| ORR | 運用準備レビュー（Operational Readiness Review） |
| RB | ECSS の要求のベースライン（Requirements Baseline） |
| TS | ECSS の技術仕様（Technical Specification） |
| DDF | ECSS の設計定義のファイル（Design Definition File） |
| DJF | ECSS の設計正当化のファイル（Design Justification File） |
| MGT | ECSS の管理のファイル（Management File） |
| MF | ECSS の保守のファイル（Maintenance File） |
| OP | ECSS の運用のファイル（Operational） |
| PAF | ECSS-Q-ST-80C の品質保証のファイル（Product Assurance File） |
| qmd | Quarto が読む Markdown のファイルの形式（Quarto Markdown） |

## 成果物の型

Software の成果物の型は、次のとおりである（docs/waiso-auth/software/formalization.md の「成果物の形式と型」）。

| 型 | 形式 | 決定の方法 |
|---|---|---|
| ソースコード | 言語ごとの拡張子 | 拡張子。拡張子が言語も決定する |
| 試験の結果 | JUnit XML | 拡張子が .xml で、根の要素が testsuites か testsuite |
| 網羅率の記録 | LCOV | 拡張子が .info か .lcov |
| 診断の記録 | SARIF 2.1.0 | 拡張子が .sarif |
| トレース行列 | qmd | YAML の type |
| 重要度の分類の記録 | qmd | YAML の type |
| 設計ドキュメント、試験計画、試験報告、検証報告、ユーザーマニュアル、開発計画 | qmd | YAML の type |

ソースコードの拡張子は、次のとおりである。

| 言語 | 拡張子 |
|---|---|
| Python | .py、.pyi |
| C、C++ | .c、.h、.cc、.cpp、.cxx、.hh、.hpp |
| Rust | .rs |
| Haskell | .hs、.lhs |
| Lean | .lean |

## 共通の形式のファイルを作る

審査は、次の 2 段で進む。

1. 言語のアダプターが、言語のツールを呼び、量ごとの結果を共通の形式のファイルに書く。
2. プログラムの検査が、共通の形式のファイルを規則で判定する。プログラムの検査は、言語によらない。

量と共通の形式は、次のとおりである。

| 量 | 共通の形式 |
|---|---|
| test | JUnit XML |
| coverage | LCOV |
| lint、type、complexity、proof | SARIF 2.1.0 |

アダプターは、リポジトリーのルートで、次のコマンドで実行する。

```
set PYTHONPATH=src/WAISO-harness;src/WASo-JP-harness;src/WASo-organize-harness
py -3.12 -m waiso_for_software.adapters 言語 プロジェクト 出力のディレクトリー [量 ...]
```

- 言語は、python、c、rust、haskell、lean のどれかである。
- 量を省くと、全ての量を作る。
- 出力のディレクトリーは、プロジェクトのルートの下に置く。検査は、出力のファイルから親のディレクトリーへたどって、重要度の分類の記録を探すからである。

結果は、量ごとに、書いたファイルのパスか、書けなかった理由（⊥、ツールがない）を 1 行で示す。書けなかった量の規則は、判定の値が情報不足になる。

言語ごとに、測定できない量がある（docs/waiso-auth/software/languages.md の「ツールがないときの判定の値」）。

| 言語 | 測定できない量 | 測定できない網羅の種類 | 別に入れるツール |
|---|---|---|---|
| Python | proof | mcdc | なし。uv の一時的な環境で、版を固定して実行する |
| C、C++ | proof | なし | GCC、CMake、CTest |
| Rust | なし | dec、mcdc | cargo-llvm-cov（coverage）、Kani（proof） |
| Haskell | complexity | mcdc | hlint（lint）、LiquidHaskell（proof） |
| Lean | coverage、complexity | stmt、dec、mcdc | なし。lake |

ツールの実行ファイルが端末にないときも、その量は書けない。言語を追加する手順は、src/WAISO-harness/waiso_for_software/adapters/README.md にある。

## 重要度の分類の記録

重要度の分類は、機能を持つ最小のコンポーネントごとに付ける（決定 45）。ライターが分類の案を書き、人間が承認する。分類は A〜D の 4 段で、A が最も高い。

記録は qmd で、YAML のヘッダーに次の欄を持つ（docs/waiso-auth/software/criticality-record.md）。欄 root には、プロジェクトのルートを、記録のファイルのディレクトリーからの相対パスで書く（省くと「.」）。ほかの欄に書くパスは全て、プロジェクトのルートからの相対パスである。記録は、LCOV と SARIF のファイルのディレクトリーの先祖に置く。

| 欄 | 値 |
|---|---|
| type | 重要度の分類の記録 |
| sources | 審査するソースファイルを決定する、ディレクトリーかファイルの列 |
| components | コンポーネントの列 |

コンポーネントの欄は、次のとおりである。

| 欄 | 値 |
|---|---|
| id | コンポーネントの識別子 |
| language | 言語 |
| units | ビルドの単位の列。ディレクトリーかファイルのパスで書く。ディレクトリーは、その下の言語の拡張子のファイルの全てを表す |
| functions | 機能と、機能ごとの重大度（I〜IV）と補償の手段 |
| c0、reason | 解析で決定した分類と、その理由 |
| interferes | このコンポーネントが故障を起こせる、ほかのコンポーネントの id の列 |
| separations | 分離を示した組と、分離の手段と証拠 |
| c | 干渉するコンポーネントの分類を引き継いだ後の分類 |
| proposer、status、approver、date | 案を書いたライター、承認の状態（案か承認）、承認した人間、日付 |
| thresholds | 出典に値がないしきい値（stmt、dec、mcdc、lint、type、cwe-特性）と、書いた日付 written。complexity_reason に理由を書くと、複雑度のしきい値が 15 になる |
| justified | 網羅の種類 → 試験で網羅できず、分析、検査、設計のレビューで振る舞いを確認した箇所の数 |

ハーネスが読む欄は、次のとおりである。ほかの欄は、人間が承認のときに読む。

- 記録の欄：type、sources
- コンポーネントの欄：id、language、units、c0、c、status、interferes、thresholds、justified

書くときは、次の点を守る。

1. 全てのソースファイルを、ちょうど 1 個のコンポーネントに入れる。CMake のターゲットのように、ディレクトリーで表せない単位は、ファイルを列挙する。
2. c は、次のコンポーネントの c0 のうち、最も高い分類にする（ECSS-Q-ST-80C の 6.2.2.10）。分離を示した組は、interferes に入れない。
   - そのコンポーネント自身
   - interferes を 1 回以上たどって行き着く全てのコンポーネント
3. thresholds の値は、評価の日付より前に書く。評価の日付は、共通の形式のファイルを書いた日である。
4. 記録は、共通の形式のファイルのディレクトリーか、その先祖のディレクトリーに置く。同じディレクトリーに 2 個置かない。

status が承認でないコンポーネントでは、しきい値が分類で変わる規則の判定の値は、情報不足になる。

## 検査

1. `waiso_check(path, target, domain="SW")` を呼ぶ。path は、リポジトリーのルートからの相対パスである。target は、拡張子と YAML の type で型が決定されないときの型である。domain は、審査する分野である。
2. 結果の所見を、スキル waiso-auth の「審査」の手順で読み、ソースか記録を修正する。
3. 共通の形式のファイルを再作成し、手順 1 から繰り返す。

### 検査の一覧

Software の検査は、次の表のとおりである（src/WAISO-harness/waiso_for_software/checks/README.md）。規則の表の「検査」の列が、この名前を指す。

| 検査 | 対象の型 | 違反の条件 | 規則のパラメーター |
|---|---|---|---|
| sw-test | 試験の結果 | failure か error の要素を持つ試験がある | なし |
| sw-cov-stmt、sw-cov-dec、sw-cov-mcdc | 網羅率の記録 | コンポーネントの網羅率が、分類のしきい値を下回る | defaults：分類 → 出典のしきい値 |
| sw-lint、sw-type | 診断の記録 | コンポーネントの error と warning の数が、しきい値を超える | なし。しきい値は分類の記録の thresholds |
| sw-complexity | 診断の記録 | 関数の循環的複雑度がしきい値を超える | max（既定 10）、relaxed（既定 15） |
| sw-5055 | 診断の記録 | ISO/IEC 5055 の特性ごとの弱点の数が、しきい値を超える | cwe：特性 → CWE の番号の列 |
| sw-proof | 診断の記録 | 未完の証明、許可にない公理、失敗した証明のハーネスがある | なし |
| sw-trace | トレース行列 | 要求、設計の要素、コードの部分、試験の間のリンクが欠けている | なし |
| sw-component-map | 重要度の分類の記録 | どのコンポーネントにも属さないか、2 個以上に属するソースファイルがある | なし |
| sw-crit | 重要度の分類の記録 | 記録の c が、c0 と interferes から計算した分類と違う | なし |

ISO/IEC 5055 の特性は、次の 4 個である。

- 信頼性
- セキュリティー
- 性能効率
- 保守性

### 判定者

判定者の記号は、スキル waiso-auth の「規則の状態と判定者」の表による。P はプログラムの検査、L はエディター、H は人間である。上の表の検査では、規則の判定者は P である。sw-cov-just は、判定者が L の規則である。エディターが、網羅しなかった箇所の分析の記録を判定する。エディターは、ライターが成果物のファイルで `waso_review` を受けるときに、この規則を判定する。

### しきい値

しきい値の既定の値は、次のとおりである（docs/waiso-auth/software/formalization.md の「しきい値」）。

| しきい値 | 値 | 出典 |
|---|---|---|
| 命令と判定の網羅率（分類 A、B） | 1 | ECSS-E-ST-40C の 5.8.3.5b |
| MC/DC の網羅率（分類 A） | 1 | 同上 |
| 循環的複雑度 | 10 | NIST SP 500-235 の 2.5 |

次のしきい値は、出典に値がない。

- 分類 B の MC/DC の網羅率
- 分類 C と D の網羅率
- lint と type の指摘の数
- 5055 の特性ごとの弱点の数

ライターは、これらのしきい値を、評価の前に、重要度の分類の記録の thresholds に書く（決定 42）。値がないとき、規則の判定の値は情報不足になる。

### 検査が使う重要度の分類の記録

LCOV と SARIF の成果物の検査は、成果物のディレクトリーから親へたどって最初に検出した、重要度の分類の記録を使う。記録がないか、同じディレクトリーに 2 個あるとき、判定の値は情報不足になる。

## 工程

1. `waso_organize_plan(root, model="waiso-software")` で、プロジェクトを Software の工程の表に登録する。
2. docs/waiso-auth/software/process.md の「成果物の表」で、各成果物を出すレビューと、求める成熟度を読む。
3. 成果物の状態を、スキル waiso-auth の「工程とレビュー」の手順で進める。

レビューは、ECSS-E-ST-40C の 5.3.4 の列である。各レビューで承認するファイルは、次のとおりである。PAF は、全てのレビューで承認する。

| レビュー | 承認するファイル |
|---|---|
| SRR | RB |
| PDR | TS、DDF、DJF、MGT |
| CDR | DDF、DJF |
| QR | RB、TS、DDF、DJF、MGT、MF |
| AR | RB、TS、DDF、DJF、MGT、MF |
| ORR | OP |

成果物の表は 25 行である。11 行は、PCB の表と CAD の表に共通の成果物である。14 行は、Software の成果物である。

| 記号 | 成果物 |
|---|---|
| IRD | インターフェース要求ドキュメント |
| SRS | ソフトウェア要求仕様 |
| ICD | ソフトウェアのインターフェース管理ドキュメント |
| SDD | ソフトウェア設計ドキュメント |
| SRC | ソースコード |
| SVALP | 妥当性確認の計画 |
| TSTP | 単体と結合の試験計画 |
| SVS | 妥当性確認の仕様 |
| TSTR | 試験の報告（JUnit XML と qmd） |
| COV | 網羅率の検証の報告（LCOV と qmd） |
| TRC | トレース行列 |
| SAN | 静的解析、型の検査、複雑度、証明の結果（SARIF） |
| CRIT | 重要度の分類の記録 |
| OPS | 運用の支援の計画と、運用の試験の結果 |

TRC、SAN、CRIT は記録なので、作った後に内容を変えない。各レビューでは、新しい版の記録を別のファイルとして作る。
