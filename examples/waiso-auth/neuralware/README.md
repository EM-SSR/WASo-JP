# 報告：部品の良否判定モデルを WAISO-Auth で審査した例

このファイルは、WAISO-Auth で審査する Neuralware の例を説明する。WAISO-Auth は、成果物を承認済みの規則で審査する仕組みである（.claude/skills/waiso-auth/SKILL.md）。この審査は、成果物を認証官へ出す前の段階で行う。この例では、エージェントが、部品の良否判定モデル（以下、PCHK）の成果物を作る。エージェントは、成果物を WAISO-Auth で審査して、工程をシステム要求レビュー（SRR）から詳細設計レビュー（CDR）まで進める。PCHK は、樹脂の成形部品を測った 4 個の値から、部品が不良である確率を出すニューラルネットワークのモデルである。4 個の値は、次のとおりである。

- 直径
- 厚さ
- 反り
- 質量

この例の目的は、Neuralware のハーネスが、工程の SRR から CDR まで動くかを確かめることである。確かめるときは、WAISO-Auth の次の三つを使う。

- `waiso_check` が出す所見
- 提出の条件 submit
- レビューを通る条件 pass_NW

結果は、次のとおりである。

- CDR までに成熟度を求める 32 行のうち、30 行の成果物を作り、2 行（TDOC、REDR）を除外にした。
- 作った時点で、Neuralware と Software の規則は、まだ承認されていなかった。そのため、`waiso_check` が所見を出したのは、Quarto の Markdown（qmd）のドキュメントだけである。qmd の 26 個のファイルには、差戻しの所見も注意の所見もなかった。
- 承認前の規則で前もって審査すると、モデルの評価の報告書（docs/model-evaluation.qmd）に、差戻しの所見が 1 件出る。区間ごとの校正の誤差の最大値（MCE）が、評価の前に書いたしきい値 0.35 を満たさないからである（「承認前の規則での審査」の節）。
- 30 行の成果物の状態は「レビュー中」である。CDR を通るかは、規則と成果物を人間が承認した後に決まる。

## パスと略語

このファイルのパスのうち、次の文字列で始まるものは、WASo-JP のリポジトリーのルートからの相対パスである。

- docs/waiso-auth/
- docs/waiso/
- .claude/
- src/WAISO-harness/

ほかのパスは、examples/waiso-auth/neuralware/ からの相対パスである。

このファイルで使う略語は、次のとおりである。

| 略語 | 元の用語 |
|---|---|
| SRR、PDR、CDR、QR | システム要求レビュー、基本設計レビュー、詳細設計レビュー、適格性確認レビュー |
| ONNX | ニューラルネットワークのモデルの交換の形式（Open Neural Network Exchange） |
| FP32、FP16 | 32 ビットと 16 ビットの浮動小数点数 |
| ECE、MCE | 校正の誤差（Expected Calibration Error）と、区間ごとの校正の誤差の最大値（Maximum Calibration Error） |
| EOD | 均等オッズの差（Equalized Odds Difference） |
| SQNR | 信号対量子化雑音比（Signal-to-Quantization-Noise Ratio） |
| AI | 人工知能（Artificial Intelligence） |
| LLM | 大規模言語モデル（Large Language Model） |
| ReLU | 正の部分を通す活性化関数（Rectified Linear Unit） |
| AISI | AI セーフティ・インスティテュート |
| MC/DC | 改良条件判定網羅（Modified Condition/Decision Coverage） |
| LH | 規則の判定者の記号。途中の成果物ではエディター（L）が、最終成果物では人間（H）が判定する |
| JUnit XML、LCOV、SARIF | 試験の結果、網羅率、静的解析の結果の共通の形式 |
| npy | NumPy が配列を保存するファイルの形式 |
| JSON、CSV | データを書く形式の名前（JavaScript Object Notation）、値をコンマで区切ったテキストの形式 |
| qmd | Quarto で描画する Markdown のファイル（Quarto Markdown） |
| GUI、API | 画面で操作するユーザーインターフェース、プログラムから管理システムを呼ぶ口 |
| SHA-256 | ファイルの内容から 256 ビットの値を求める関数の名前（Secure Hash Algorithm 256-bit） |
| WD、WN、WF | WAISO の規則の ID の接頭辞。順に、ドキュメント、Neuralware、Software の規則である |
| PCHK と、SYRS ほかの英大文字の記号 | この例のシステムの記号と、docs/waiso-auth/neuralware/process.md の成果物の表で定めた成果物の記号 |

## モデル

| 項目 | 値 |
|---|---|
| 入力 | 4 個の測定値（直径 mm、厚さ mm、反り mm、質量 g）。float32 で N × 4 |
| 出力 | 不良の確率。float32 で N × 1。0.5 以上を不良と判定する |
| 構造 | 標準化（ONNX の演算子 Sub と Div）→ 全結合の層（出力 12）→ 活性化関数 ReLU → 全結合の層（出力 1）→ 活性化関数 Sigmoid |
| 学習 | 標準ライブラリーだけで書いた誤差逆伝搬法と Adam。60 エポックで約 3 秒 |
| データ | 合成データ。訓練 2,000 件、試験 1,000 件。2 個の製造のライン A と B を持つ |
| 配備するモデル | model/part-check-fp16.onnx（重みは FP16）。参照のモデルは model/part-check-fp32.onnx |

学習と評価の量の計算は、標準ライブラリーだけで書いた。Software のアダプターは、試験を一時の環境で動かす。その環境には、pytest と coverage.py だけが入るからである。onnx と NumPy を使うコードは、src/partcheck/ の次の 3 個のファイルにまとめた。

- onnx_model.py
- export.py
- evaluate.py

## 成果物の一覧

エージェントは、このプロジェクトを、`waso_organize_plan(root="examples/waiso-auth/neuralware", model="waiso-neuralware")` で管理システムの工程の表に登録した。次の表は、CDR までに成熟度を求める 32 行である。パスと基になるファイルは、`waso_organize_deliverable` の path と traces に指定した値である。人間が成果物を承認すると、管理システムは、パスのファイルと基になるファイルの SHA-256 を記録する。

| 記号 | パス | 基になるファイル | 審査の型 | CDR で求める成熟度 |
|---|---|---|---|---|
| SYRS | docs/system-requirements.qmd | — | 要求仕様 | Updated |
| SDP | docs/development-plan.qmd | docs/system-requirements.qmd | 開発計画、ドキュメント | Updated |
| REVP | docs/review-plan.qmd | docs/development-plan.qmd | ドキュメント | Updated（PDR で求めた値） |
| VERP | docs/verification-plan.qmd | docs/system-requirements.qmd | ドキュメント | Updated |
| IRD | docs/interface-requirements.qmd | docs/system-requirements.qmd | ドキュメント | Baseline（SRR で求めた値） |
| CRIT | src/criticality.qmd | docs/system-requirements.qmd、docs/software-design.qmd | 重要度の分類の記録、ドキュメント | Baseline |
| VERR | docs/verification-report.qmd | docs/verification-plan.qmd、docs/test-report.qmd、docs/coverage-report.qmd、docs/model-evaluation.qmd | 検証報告、ドキュメント | Preliminary |
| DOCL | docs/document-list.qmd | — | ドキュメント | Baseline |
| HDR | docs/document-headers.qmd | docs/document-list.qmd | ドキュメント | Baseline |
| RISK | docs/risk-management.qmd | docs/system-requirements.qmd、docs/model-evaluation.qmd | リスク管理の記述、ドキュメント | Updated |
| IMPA | docs/impact-assessment.qmd | docs/system-requirements.qmd | 影響評価、ドキュメント | Baseline（PDR で求めた値） |
| ARCH | docs/system-structure.qmd | docs/system-requirements.qmd | ドキュメント | Updated |
| SRS | docs/software-requirements.qmd | docs/system-requirements.qmd、docs/interface-requirements.qmd | ドキュメント | Baseline（PDR で求めた値） |
| ICD | docs/interface-control.qmd | docs/interface-requirements.qmd | ドキュメント | Baseline（PDR で求めた値） |
| SDD | docs/software-design.qmd | docs/software-requirements.qmd | 設計ドキュメント、ドキュメント | Baseline |
| SVALP | docs/validation-plan.qmd | docs/system-requirements.qmd | 試験計画、ドキュメント | Updated |
| TSTP | docs/test-plan.qmd | docs/software-requirements.qmd | 試験計画、ドキュメント | Baseline |
| TRC | docs/trace-matrix.qmd | docs/software-requirements.qmd、docs/software-design.qmd、docs/test-plan.qmd、docs/validation-specification.qmd | トレース行列、ドキュメント | Baseline |
| KNOW | docs/acquired-knowledge.qmd | — | 獲得した知識の記述、ドキュメント | Baseline（PDR で求めた値） |
| DATR | docs/data-record.qmd | data/train.csv、data/test.csv | データの記録、ドキュメント | Updated |
| SRC | src/partcheck/__init__.py | src/partcheck/ のほかの 8 個、src/tests/ の 4 個、src/mypy.ini | ソースコード | Baseline |
| SVS | docs/validation-specification.qmd | docs/validation-plan.qmd | ドキュメント | Baseline |
| TSTR | src/verification/test.xml | docs/test-report.qmd | 試験の結果 | Baseline |
| COV | src/verification/coverage.info | docs/coverage-report.qmd、src/criticality.qmd | 網羅率の記録 | Baseline |
| SAN | src/verification/lint.sarif | src/verification/type.sarif、complexity.sarif | 診断の記録 | Baseline |
| USRD | docs/user-manual.qmd | docs/interface-control.qmd | ユーザーマニュアル、ドキュメント | Preliminary |
| MODL | model/part-check-fp16.onnx | model/part-check-fp32.onnx、model/weights.json | モデル | Baseline |
| MCRD | docs/model-card.qmd | docs/model-evaluation.qmd | モデルカード、ドキュメント | Preliminary |
| EVLR | docs/model-evaluation.qmd | eval/ の 7 個の JSON | モデルの評価の報告書、ドキュメント | Baseline |
| EVLG | eval/classification-fp16.json | eval/ のほかの 6 個の JSON と、eval/arrays/ の 4 個の npy | 評価の記録 | Baseline |
| TDOC | — | — | — | 除外 |
| REDR | — | — | — | 除外 |

除外の理由は、開発の計画（docs/development-plan.qmd）の「作らない成果物」の節に書き、`waso_organize_deliverable` の reason にも渡した。

- TDOC：PCHK は、AI 法の高リスクの AI システムにも、汎用 AI モデルにも当たらない。そのため、附属書 IV と XI の技術ドキュメントを作らない。
- REDR：AISI のレッドチーミング手法ガイドは、LLM を構成要素とする AI システムを対象にする。PCHK は LLM を持たない。

管理システムは、成果物ごとに 1 個のパスを持つ。TSTR、COV、SAN のパスは、プログラムの検査を受ける共通の形式のファイルにした。qmd の報告書は、基になるファイルとして登録した。SRC のパスは、ディレクトリーでなく、パッケージの src/partcheck/__init__.py にした。管理システムは、ディレクトリーの中身から SHA-256 を求めないからである。

## 審査の結果

次の表は、2026-11-25 の `waiso_check(path, target)` の結果である。この日には、Neuralware と Software の規則は承認されていなかった。

| パス | 差戻し | 注意 | 提出 |
|---|---|---|---|
| docs/ の 25 個の qmd と src/criticality.qmd | 0 | 0 | できる |
| src/verification/test.xml、coverage.info、lint.sarif | — | — | 型に当てる承認した規則がない |
| src/partcheck/__init__.py | — | — | 型に当てる承認した規則がない |
| model/part-check-fp16.onnx | — | — | 型に当てる承認した規則がない |
| eval/classification-fp16.json | — | — | 型に当てる承認した規則がない |

qmd の審査には、ドキュメントと要求仕様の規則（WD-1〜WD-37 のうち、承認した規則）が当たった。

## 承認前の規則での審査

規則の表 docs/waiso/rules/ の neuralware-*.md と software-*.md には、2026-11-25 の版の行がある。これらの行を全て承認したものとして、ハーネスの検査を前もって走らせた。走らせ方は、次のとおりである。規則の状態だけを差し替え、src/WAISO-harness の waiso_auth.verify.run を呼ぶ。ハーネスのファイルは変えていない。結果は、次のとおりである。

| パス | 差戻し | 注意 | 注意のうち人の確認 | 注意のうち情報不足 |
|---|---|---|---|---|
| docs/model-evaluation.qmd | 1 | 16 | 5 | 11 |
| docs/coverage-report.qmd、docs/verification-report.qmd | 0 | 各 3 | 各 3 | 0 |
| docs/risk-management.qmd | 0 | 2 | 2 | 0 |
| docs/impact-assessment.qmd、docs/acquired-knowledge.qmd、docs/test-plan.qmd、docs/validation-plan.qmd、docs/test-report.qmd | 0 | 各 1 | 各 1 | 0 |
| ほかの docs/ の qmd | 0 | 0 | 0 | 0 |
| src/criticality.qmd | 0 | 3 | 3 | 0 |
| src/verification/test.xml | 0 | 0 | 0 | 0 |
| src/verification/coverage.info | 0 | 3 | 0 | 3 |
| src/verification/ の 3 個の SARIF | 0 | 各 6 | 0 | 各 6 |
| model/ の 2 個の ONNX | 0 | 0 | 0 | 0 |
| eval/ の 7 個の JSON | 0 | 各 2 | 0 | 各 2 |
| src/partcheck/ の 9 個の Python | 0 | 0 | 0 | 0 |

規則 WF-5 の判定者は、LH である。前もって走らせた検査では、WF-5 を判定していない。WF-5 は、`waso_review` のエディターが判定する。

差戻しの 1 件は、WN-29（MCE）の違反である。記録から計算し直した MCE は 0.3748 で、評価の前に書いたしきい値 0.35 を超える。最大の誤差の区間は、要素が 9 件しかない。しきい値は評価の後に変えないので、この結果のまま報告した。MCE の扱い（モデルを校正し直すか、試験データを増やして評価をやり直すか）は、CDR で決める。ほかの 14 個のしきい値は、記録から計算し直した値で満たした。計算し直した値は、成果物が書いた値と、許容幅の中で一致した。

coverage.info と SARIF の情報不足は、主に、重要度の分類の各コンポーネントを人間がまだ承認していないことによる。分類を承認したものとしても走らせた。このとき、coverage.info の情報不足は、WF-4 の 1 件だけになる（Python では MC/DC を測れない。）。SARIF の情報不足は、0 件になる。eval/ の JSON の情報不足は、LLM の判定の規則 WN-17 と WN-18 による。この 2 個の規則は、LLM を使わない評価の記録にも当たる。

## 必要な人間の承認

1. docs/waiso/rules/ の Neuralware と Software の規則の承認。承認の後に、メインエージェントが全ての成果物を審査し直す。
2. 重要度の分類の承認。対象は、src/criticality.qmd の 3 個のコンポーネントである。承認するまで、網羅率と診断の規則は、判定の値が情報不足になる。
3. WN-29（MCE）の違反をどう扱うかの決定。
4. 判定の値が「人の確認」の所見について、人間が判定の値を決めること。承認前の規則での審査では、次の 17 個の規則が、人の確認の所見を出した。
   - Neuralware の規則：WN-9、WN-11、WN-12、WN-13、WN-14、WN-20、WN-21、WN-37、WN-48
   - Software の規則：WF-6、WF-7、WF-8、WF-9、WF-18、WF-21、WF-22、WF-23
5. 評価の報告書（docs/model-evaluation.qmd）への責任者の署名（WN-9）。
6. 30 行の成果物の承認。承認するときは、`waso_organize_deliverable(root="examples/waiso-auth/neuralware", code=記号, state="承認", maturity=成熟度)` を使う。
7. TDOC と REDR の除外の確認。

## 作り方

次の 4 個のコマンドは、src/ で実行した。取扱説明書（docs/user-manual.qmd）にも同じコマンドがある。

```
py -3.12 -m partcheck.data ../data
py -3.12 -m partcheck.train ../data/train.csv ../model/weights.json
uv run --no-project --with onnx==1.23.2 --with numpy==2.5.5 python -m partcheck.export ../model/weights.json ../model
uv run --no-project --with onnx==1.23.2 --with numpy==2.5.5 python -m partcheck.evaluate ../data/test.csv ../model ../eval
```

しきい値は、評価のコマンドの前に、docs/model-evaluation.qmd の欄 thresholds に書いた。試験の結果、網羅率、診断の記録は、次のコマンドで作った。コマンドは、リポジトリーのルートで実行した。

```
set PYTHONPATH=src/WAISO-harness;src/WASo-JP-harness;src/WASo-organize-harness
py -3.12 -m waiso_for_software.adapters python examples/waiso-auth/neuralware/src examples/waiso-auth/neuralware/src/verification
```

## ディレクトリーの中身

| パス | 中身 |
|---|---|
| README.md | このファイル |
| docs/ | qmd で書いた成果物（docs/README.md） |
| src/ | Python のプロジェクト、重要度の分類の記録、アダプターの出力（src/README.md） |
| model/ | ONNX のモデルと重み（model/README.md） |
| data/ | 合成データ（data/README.md） |
| eval/ | 評価の記録と配列（eval/README.md） |

