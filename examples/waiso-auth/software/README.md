# WAISO-Auth で unitconv を審査した例

このファイルは、WAISO-Auth で Software の成果物を審査する例を説明する。WAISO-Auth は、成果物を承認済みの規則で審査する仕組みである（.claude/skills/waiso-auth/SKILL.md）。この審査は、成果物を認証官へ出す前の段階で行う。この例の題材は、長さの単位を換算する Python のパッケージ unitconv である。エージェントは、unitconv の成果物を作る。そして、工程をシステム要求レビュー（SRR）から詳細設計レビュー（CDR）まで進める。換算できる単位は 6 個で、メートル法の単位とヤード・ポンド法の単位を含む。unitconv は、誤った入力を例外で拒む。

この例の目的は、Software のハーネス（.claude/skills/waiso-for-software/SKILL.md）を、初めから終わりまで動かせるかを確認することである。確認するときは、次のものを使う。

- 言語のアダプターが作る試験の結果、網羅率の記録、診断の記録
- 重要度の分類の記録とトレース行列
- `waiso_check` が出す所見
- 工程の表への登録と、成果物の状態

## 結果の概要

結果は、次のとおりである。CDR までに成熟度を求める 22 行のうち、20 行の成果物を作った。IRD（インターフェース要求ドキュメント）と ARCH（システムの構造と参照指定の表）の 2 行は、理由を付けて除外にした。`waiso_check` は、どの成果物にも差戻しの所見を出さなかった。ただし、人間は、Software の規則をまだ承認していない。そのため、`waiso_check` は、次の Software の型について、承認した規則がないことを示す文を返した。

- ソースコード
- 試験の結果
- 網羅率の記録
- 診断の記録

Software の検査は、検査の関数を直接呼んで確認した（「Software の検査を直接呼んだ結果」の節）。20 行の成果物の状態は「レビュー中」である。CDR を通るかは、人間が成果物と重要度の分類を承認した後に決まる。

## パス、コンポーネント、略語

このファイルのパスのうち、次の文字列で始まるものは、WASo-JP のリポジトリーのルートからの相対パスである。

- docs/waiso/
- docs/waiso-auth/
- .claude/
- src/

ほかのパスは、examples/waiso-auth/software/ からの相対パスである。

unitconv は、次の 2 個のコンポーネントから成る。各ソースファイルは、どちらか一つのコンポーネントに属する（重要度の分類の記録 crit.qmd）。

| コンポーネント | ソースファイル | 役割 | 分類の案（c0、c） |
|---|---|---|---|
| CONVERSION | unitconv/__init__.py、unitconv/convert.py、unitconv/units.py | 長さの値を換算する | C、C |
| VALIDATION | unitconv/validate.py | 換算の入力を検証する | D、C |

VALIDATION は、CONVERSION の故障を起こせる。そのため、VALIDATION の分類 c は、CONVERSION の c0 と同じ C になる（ECSS-Q-ST-80C の 6.2.2.10）。

このファイルで使う略語は、次のとおりである。

| 略語 | 元の用語 |
|---|---|
| SRR、PDR、CDR | システム要求レビュー（System Requirements Review）、基本設計レビュー（Preliminary Design Review）、詳細設計レビュー（Critical Design Review） |
| c0、c | 重要度の分類の記号。解析で決めた分類と、干渉するコンポーネントの分類を引き継いだ後の分類（docs/waiso-auth/software/formalization.md の「記号」） |
| ECSS | 欧州宇宙標準化協力機構（European Cooperation for Space Standardization） |
| WAISO | 規格に沿って設計するハーネスの名前（docs/waiso/README.md）。ここでのハーネスは、エージェントに作業の手順と道具を与える仕組みを指す |
| qmd | Quarto で描画する Markdown のファイル（Quarto Markdown） |
| API | プログラムから管理システムを使うためのインターフェース（Application Programming Interface） |
| HTML | ウェブページを書く言語（HyperText Markup Language） |
| ISO、IEC | 国際標準化機構（International Organization for Standardization）、国際電気標準会議（International Electrotechnical Commission） |
| SW | Software の分野の名前。各 qmd は、YAML のヘッダーで、domain にこの名前を書く |
| YAML | データを書く形式の名前（YAML Ain't Markup Language） |
| SHA-256 | ファイルの内容から 256 ビットの値を求める関数の名前（Secure Hash Algorithm 256-bit） |
| JUnit XML、LCOV、SARIF | 試験の結果、網羅率の記録、診断の記録の共通の形式。SARIF は、静的解析の結果を交換するための形式（Static Analysis Results Interchange Format）である（docs/waiso-auth/software/languages.md） |
| MC/DC | 改良条件判定網羅（Modified Condition/Decision Coverage） |
| CWE | ソフトウェアの弱点の一覧（Common Weakness Enumeration） |
| 成果物の記号 | docs/waiso-auth/software/process.md の成果物の表で定めた記号。各記号が指す成果物は、次の行のとおりである |
| SYRS | 要求仕様 |
| SDP | 開発の計画 |
| REVP | レビューの計画 |
| VERP | 検証の計画 |
| VERR | 検証の報告 |
| DOCL | ドキュメントの一覧 |
| HDR | 各ドキュメントのヘッダー |
| IRD | インターフェース要求ドキュメント |
| ARCH | システムの構造と参照指定の表 |
| SRS | ソフトウェア要求仕様 |
| ICD | ソフトウェアのインターフェース管理ドキュメント |
| SDD | ソフトウェア設計ドキュメント |
| SRC | ソースコード |
| SVALP | 妥当性確認の計画 |
| TSTP | 単体と結合の試験計画 |
| SVS | 妥当性確認の仕様 |
| TSTR | 試験の報告 |
| COV | 網羅率の検証の報告 |
| TRC | トレース行列 |
| SAN | 静的解析、型の検査、複雑度、証明の結果 |
| USRD | 取扱説明書 |
| CRIT | 重要度の分類の記録 |
| ACCP | 受入れの計画 |
| MNTP | 保守の計画 |
| OPS | 運用の支援の計画と、運用の試験の結果 |

## 成果物の一覧

エージェントは、このプロジェクトを、`waso_organize_plan(root="examples/waiso-auth/software", model="waiso-software")` で管理システムの工程の表に登録した。モデル waiso-software の成果物の表は、docs/waiso-auth/software/process.md にある。

次の表は、CDR までに成熟度を求める 20 行の成果物である。パスは、`waso_organize_deliverable` で付けたパスである。基になるファイルは、`waso_organize_deliverable` の traces に指定したファイルである。人間が成果物を承認すると、管理システムは、パスのファイルと基になるファイルの内容から SHA-256 を求め、その値を記録する。

| 記号 | パス | 基になるファイル | 審査の型 | CDR で求める成熟度 | 状態 |
|---|---|---|---|---|---|
| SYRS | docs/syrs.qmd | — | 要求仕様 | Updated | レビュー中 |
| SDP | docs/sdp.qmd | docs/syrs.qmd | ドキュメント | Updated | レビュー中 |
| REVP | docs/revp.qmd | docs/sdp.qmd | ドキュメント | Updated（PDR で求めた値。CDR では新しい値を求めない。） | レビュー中 |
| VERP | docs/verp.qmd | docs/syrs.qmd | ドキュメント | Updated | レビュー中 |
| CRIT | crit.qmd | unitconv/ の 4 個のファイル、docs/sdd.qmd | 重要度の分類の記録、ドキュメント | Baseline | レビュー中 |
| VERR | docs/verr.qmd | docs/verp.qmd、docs/tstr.qmd、docs/cov.qmd、docs/records/san-cdr.qmd、docs/records/trc-cdr.qmd | 検証報告、ドキュメント | Preliminary | レビュー中 |
| DOCL | docs/docl.qmd | — | ドキュメント | Baseline | レビュー中 |
| HDR | docs/hdr.qmd | docs/docl.qmd | ドキュメント | Baseline | レビュー中 |
| SRS | docs/srs.qmd | docs/syrs.qmd | 要求仕様 | Baseline（PDR で求めた値） | レビュー中 |
| ICD | docs/icd.qmd | docs/srs.qmd | ドキュメント | Baseline（PDR で求めた値） | レビュー中 |
| SDD | docs/sdd.qmd | docs/srs.qmd、docs/icd.qmd | 設計ドキュメント、ドキュメント | Baseline | レビュー中 |
| SVALP | docs/svalp.qmd | docs/syrs.qmd | 試験計画、ドキュメント | Updated | レビュー中 |
| TSTP | docs/tstp.qmd | docs/srs.qmd、docs/sdd.qmd | 試験計画、ドキュメント | Baseline | レビュー中 |
| TRC | docs/records/trc-cdr.qmd | docs/srs.qmd、docs/sdd.qmd、docs/tstp.qmd、docs/svs.qmd、unitconv/ の 4 個のファイル | トレース行列、ドキュメント | Baseline | レビュー中 |
| SRC | unitconv/__init__.py | unitconv/convert.py、unitconv/units.py、unitconv/validate.py、pyproject.toml | ソースコード | Baseline | レビュー中 |
| SVS | docs/svs.qmd | docs/syrs.qmd | ドキュメント | Baseline | レビュー中 |
| TSTR | docs/tstr.qmd | out/test.xml、tests/test_convert.py、tests/test_validate.py | 試験報告、ドキュメント | Baseline | レビュー中 |
| COV | docs/cov.qmd | out/coverage.info | 検証報告、ドキュメント | Baseline | レビュー中 |
| SAN | docs/records/san-cdr.qmd | out/lint.sarif、out/type.sarif、out/complexity.sarif | ドキュメント | Baseline | レビュー中 |
| USRD | docs/usrd.qmd | docs/icd.qmd | ユーザーマニュアル、ドキュメント | Preliminary | レビュー中 |

審査の型は、各 qmd の先頭にある YAML のヘッダーで、type に書いた値である。type の値には、型を「、」で区切って複数書ける。Software の型に「ドキュメント」を並べたので、ドキュメントの規則（WD-1、WD-5〜WD-7 など）も当たる。各 qmd は、YAML のヘッダーに domain: SW を持つ。

この例は、SRR と PDR の版を作らず、CDR に出す版を最初の版として作った。そのため、全てのドキュメントの改訂の記号は A である。

### 除外した成果物

| 記号 | 除外した理由 |
|---|---|
| IRD | unitconv は、外部のシステムとのインターフェースを持たない。呼出し側は、同じプロセスの中で unitconv の関数を呼ぶ。このインターフェースは、ICD（docs/icd.qmd）に書いた |
| ARCH | unitconv は、ハードウェアを持たず、参照指定（IEC 81346 が定める、システムの構成要素を識別する記号）を付ける物理的な構成要素がない。ソフトウェアの構造は、SDD（docs/sdd.qmd）の「構造」に書いた |

成果物の表には、SRR から CDR までの列が全て「—」の行が 3 行ある。受入れの計画（ACCP）、保守の計画（MNTP）、運用の支援の計画（OPS）である。この 3 行は、パスを付けずに「未着手」のままにした。

## 共通の形式のファイル

Python 用の言語のアダプターは、out/ に次のファイルを書いた。ツールの版は、アダプターが固定した版である。

| 量 | ファイル | ツール | 結果 |
|---|---|---|---|
| test | out/test.xml | pytest 9.2.0 | 試験 13 個、失敗 0、エラー 0 |
| coverage | out/coverage.info | coverage 7.17.5 | 4 個のファイルの全ての行を実行し、全ての分岐を通った |
| lint | out/lint.sarif | ruff 0.17.6 | 指摘 0 件 |
| type | out/type.sarif | mypy 2.4.1 | tests/ の 2 個のファイルに error が 1 件ずつ。unitconv/ には 0 件 |
| complexity | out/complexity.sarif | radon 6.0.1 | 最大は check_value の 5 |
| proof | 書けない | — | 量の種類 proof（証明の検査の結果）を作るツールが、Python のアダプターにない |

type の 2 件は、mypy が pytest の型の情報を見付けられないという指摘である。crit.qmd の sources は、tests/ を含まない。そのため、この 2 件は、どのコンポーネントの数にも入らない。

## waiso_check の結果

次の表は、`waiso_check(path, target)` の結果である。

| パス | target | 差戻し | 注意 | 結果 |
|---|---|---|---|---|
| docs/syrs.qmd | 要求仕様 | 0 | 0 | 提出できる |
| docs/sdp.qmd | ドキュメント | 0 | 0 | 提出できる |
| docs/revp.qmd | ドキュメント | 0 | 0 | 提出できる |
| docs/verp.qmd | ドキュメント | 0 | 0 | 提出できる |
| crit.qmd | 重要度の分類の記録 | 0 | 0 | 提出できる |
| docs/verr.qmd | ドキュメント | 0 | 0 | 提出できる |
| docs/docl.qmd | ドキュメント | 0 | 0 | 提出できる |
| docs/hdr.qmd | ドキュメント | 0 | 0 | 提出できる |
| docs/srs.qmd | 要求仕様 | 0 | 0 | 提出できる |
| docs/icd.qmd | ドキュメント | 0 | 0 | 提出できる |
| docs/sdd.qmd | 設計ドキュメント | 0 | 0 | 提出できる |
| docs/svalp.qmd | 試験計画 | 0 | 0 | 提出できる |
| docs/tstp.qmd | 試験計画 | 0 | 0 | 提出できる |
| docs/records/trc-cdr.qmd | トレース行列 | 0 | 0 | 提出できる |
| docs/svs.qmd | ドキュメント | 0 | 0 | 提出できる |
| docs/tstr.qmd | 試験報告 | 0 | 0 | 提出できる |
| docs/cov.qmd | 検証報告 | 0 | 0 | 提出できる |
| docs/records/san-cdr.qmd | ドキュメント | 0 | 0 | 提出できる |
| docs/usrd.qmd | ユーザーマニュアル | 0 | 0 | 提出できる |
| unitconv/__init__.py | ソースコード | — | — | この型に当てる承認した規則がない |
| out/test.xml | 試験の結果 | — | — | この型に当てる承認した規則がない |
| out/coverage.info | 網羅率の記録 | — | — | この型に当てる承認した規則がない |
| out/lint.sarif、out/type.sarif、out/complexity.sarif | 診断の記録 | — | — | この型に当てる承認した規則がない |

qmd に当たる承認した規則は、ドキュメントと要求仕様の規則である。crit.qmd のように Software の型を持つ qmd も、型に「ドキュメント」を並べたので、ドキュメントの規則が当たる。どの qmd も、これらの規則を満たした。Software の規則（WF-1〜WF-27）は、状態が「提案」なので、まだ当たらない。

## Software の検査を直接呼んだ結果

人間が Software の規則をまだ承認していないので、エージェントは、src/WAISO-harness/waiso_for_software/checks の検査の関数を直接呼んで、所見を確認した。規則のパラメーターは、docs/waiso/rules/software-testing.md の値を使った。

| 検査 | 対象 | 結果 |
|---|---|---|
| sw-test | out/test.xml | 所見 0 件 |
| sw-cov-stmt | out/coverage.info | 情報不足。コンポーネントの分類を、人間がまだ承認していない |
| sw-cov-dec | out/coverage.info | 情報不足。理由は sw-cov-stmt と同じ |
| sw-cov-mcdc | out/coverage.info | 情報不足。Python のツールは MC/DC の網羅を測れない |
| sw-lint | out/lint.sarif | 情報不足。理由は sw-cov-stmt と同じ |
| sw-type | out/type.sarif | 情報不足。理由は sw-cov-stmt と同じ |
| sw-complexity | out/complexity.sarif | 所見 0 件 |
| sw-component-map | crit.qmd | 所見 0 件 |
| sw-crit | crit.qmd | 所見 0 件 |
| sw-trace | docs/records/trc-cdr.qmd | 所見 0 件 |

人間が分類を承認した後の結果も確認した。記録のファイルは変えなかった。代わりに、検査の関数を呼ぶ Python のスクリプトで、読み込んだ記録の status だけを「承認」にした。スクリプトは作業用のファイルで、この例には含めない。次の 4 個の検査の所見は、どれも 0 件になった。

- sw-cov-stmt
- sw-cov-dec
- sw-lint
- sw-type

sw-cov-mcdc は、情報不足のままである。sw-5055 は、呼んでいない。sw-5055 には、規則のパラメーター cwe が必要である。cwe は、ISO/IEC 5055 が定める特性ごとに、CWE の番号を並べた列である。docs/waiso/rules/ には、cwe の値を持つ規則の行が、まだない。

## 人の承認の一覧

次の承認は、人間が決める。メインエージェントが、まとめて依頼する。

| 承認 | 対象 | 決めること |
|---|---|---|
| 重要度の分類 | crit.qmd | CONVERSION と VALIDATION の c0 と c、解析の方法、thresholds の値 |
| 成果物の承認 | 上の「成果物の一覧」の 20 行 | 各行を、「CDR で求める成熟度」の列の値で承認する。`waso_organize_deliverable(root="examples/waiso-auth/software", code=記号, state="承認", maturity=成熟度)` を使う |
| 除外の承認 | IRD、ARCH | 除外の理由を認めるか |

crit.qmd は記録なので、作った後に内容を変えない（規則 WD-17）。人間が分類を承認したら、エージェントが承認の結果を新しい版 B の記録に書く。版 B では、各コンポーネントの status を「承認」にし、approver に承認した人の名前を書く。版 B は crit.qmd の名前で置き、版 A は、内容を変えずに crit-history/crit-A.qmd に移す。検査は、out/ を含むディレクトリーに置いた記録を、1 個だけ使うからである。成果物 CRIT のパスは、版 B の crit.qmd のままである。そのため、人間は、成果物 CRIT を、版 B を作った後に承認する。

## 承認とレビューを通る条件

CDR を通る条件は、docs/waiso-auth/formalization/review.md の「レビューを通る条件」の式である。Software の成果物では、式の ν(δ, k) が全て 0 である（docs/waiso-auth/software/formalization.md の「工程と成果物」）。そのため、条件は次の式になる。

```math
\mathrm{pass}_{\mathrm{SW}}(\mathrm{CDR}) \iff \forall \delta \in \Delta_{\mathrm{SW}} :\ \mu^{*}(\delta, \mathrm{CDR}) \text{ がある} \Rightarrow
\bigl(\sigma(\delta) = \text{承認} \land \hat\mu(\delta) \ge \mu^{*}(\delta, \mathrm{CDR}) \land \mathrm{submit}(\delta)\bigr) \lor \sigma(\delta) = \text{除外}
```

条件は、次の手順で確認する。

1. `waso_organize_state(root="examples/waiso-auth/software")` を呼ぶ。結果を読み、20 行の状態が全て「承認」であることと、各行の成熟度が「CDR で求める成熟度」以上であることを確認する。承認の後にファイルが変わった成果物は、「要更新」になる。
2. 管理システムの API の /api/waiso-auth/gates?root=examples/waiso-auth/software で、SRR から CDR までの 3 回のレビューの passed が、どれも真であることを確認する。unsubmittable が空なら、最新の審査で差戻しの所見を持つ成果物はない。
3. unsubmittable に記号があれば、その成果物のパスで `waiso_check` を呼び直し、差戻しの所見を直す。

submit(δ) は、成果物のパスを最後に審査したときの所見で決まる。基になるファイルの所見は、submit(δ) に入らない。そのため、次の 3 個の成果物の submit(δ) は、qmd の所見だけで決まる。

- TSTR
- COV
- SAN

out/ に置いた共通の形式のファイルは、その所見が submit(δ) に入らない。

## ディレクトリーの中身

| パス | 中身 |
|---|---|
| README.md | このファイル |
| crit.qmd | 成果物 CRIT（重要度の分類の記録）の最新の版。前の版は、crit-history/ に置く。crit-history/ は、前の版を作るときに作る |
| pyproject.toml | パッケージの名前と、pytest と coverage の設定 |
| unitconv/ | パッケージ unitconv のソースコード（unitconv/README.md） |
| tests/ | pytest の試験（tests/README.md） |
| docs/ | qmd で書いた成果物（docs/README.md） |
| out/ | 言語のアダプターが書いた共通の形式のファイル（out/README.md） |

CRIT の版は、docs/ でなく、プロジェクトのルートに集める。アダプターは、LCOV と SARIF に、ソースファイルのパスを、プロジェクトのルートからの相対パスで書く。検査は、そのパスを、記録のディレクトリーからの相対パスとして読む。そのため、記録のディレクトリーは、プロジェクトのルートと同じでなければならない。
