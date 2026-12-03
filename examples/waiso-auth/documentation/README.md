# WAISO-Auth で charcount の取扱説明書を審査した例

このファイルは、WAISO-Auth で Docs の成果物を審査する例を説明する。WAISO-Auth は、成果物を承認済みの規則で審査する仕組みである（`.claude/skills/waiso-auth/SKILL.md`）。この審査は、成果物を認証官へ提出する前の段階で行う。

この例の主題は、コマンド `charcount` の取扱説明書である。`charcount` は、UTF-8（Unicode Transformation Format, 8-bit）のテキストファイルについて、行数と文字数を出力する。エージェントは、取扱説明書と、その作成に必要な成果物を作成した。そして、工程をシステム要求レビュー（SRR）から詳細設計レビュー（CDR）まで進めた。

この例の目的は、Docs のハーネス（`.claude/skills/waiso-for-docs/SKILL.md`）を、初めから終わりまで実行できるかを確認することである。確認するときは、次のものを使用する。

- 規格 ISO/IEC/IEEE 15289 の型を、ヘッダーの欄 `type` に有する成果物。成果物は、Quarto Markdown の形式のファイルである
- テスト `waiso_check`（分野 Docs）が出力する所見
- ドキュメントのレビュー `waso_review`
- 工程の表への登録と、成果物の状態

## 結果の概要

CDR までに成熟度を求める 15 行のうち、14 行の成果物を作成した。ARCH（システムの構造と参照指定の表）の 1 行には、除外の理由を登録した。`waiso_check` は、14 個の成果物の全てに、差戻しの所見を出力しなかった。注意の所見は、各成果物に 1 件で、全て規則 WI-38 の情報不足である。

14 行の成果物の状態は「レビュー中」である。人間が成果物を承認し、ARCH を除外にするまで、$\mathrm{pass}_{\text{Docs}}(\mathrm{CDR})$ は偽である。

## パスと略語

このファイルのパスのうち、次の文字列を先頭に有するものは、WASo-JP のリポジトリーのルートからの相対パスである。

- `docs/waiso/`
- `docs/waiso-auth/`
- `.claude/`
- `src/`

ほかのパスは、`examples/waiso-auth/documentation/` からの相対パスである。

| 略語 | 元の用語 |
|---|---|
| SRR、PDR、CDR | システム要求レビュー（System Requirements Review）、基本設計レビュー（Preliminary Design Review）、詳細設計レビュー（Critical Design Review） |
| Docs | ドキュメントを扱うプロファイルの分野名 |
| 15289 | 規格 ISO/IEC/IEEE 15289。ライフサイクルの情報項目の内容と型を規定する |
| ISO、IEC、IEEE | 国際標準化機構（International Organization for Standardization）、国際電気標準会議（International Electrotechnical Commission）、米国電気電子学会（Institute of Electrical and Electronics Engineers） |
| qmd | Quarto で描画する Markdown のファイル（Quarto Markdown） |
| YAML | qmd のヘッダーに使用するデータの形式（YAML Ain't Markup Language） |
| UTF-8 | Unicode の文字を 1〜4 バイトで表す符号化の方式（Unicode Transformation Format, 8-bit） |
| GUI | グラフィカルユーザーインターフェース（Graphical User Interface） |
| HTML | ウェブページを記載する言語（HyperText Markup Language） |
| SHA-256 | ファイルの内容から 256 ビットの値を計算するハッシュ関数（Secure Hash Algorithm 256-bit） |
| LH | 規則の判定者の記号。人間（H）とエディター（L）の両方が評定する規則を表す |
| API | プログラムから管理システムを使用するためのインターフェース（Application Programming Interface） |
| 成果物の記号 | `docs/waiso-auth/documentation/process.md` の成果物の表の記号。各記号が指す成果物は、「成果物の一覧」の表にある |

## 成果物の一覧

エージェントは、このプロジェクトを、`waso_organize_plan(root="examples/waiso-auth/documentation", model="waiso-docs")` で工程の表に登録した。モデル waiso-docs の成果物の表は、`docs/waiso-auth/documentation/process.md` にある。

次の表は、CDR までに成熟度を求める 14 行の成果物である。パスと基になるファイルは、`waso_organize_deliverable` に指定した値である。人間が成果物を承認すると、管理システムは、パスのファイルと基になるファイルの SHA-256 を記録する。

| 記号 | 成果物 | パス | 基になるファイル | 15289 の型 | CDR で求める成熟度 | 状態 |
|---|---|---|---|---|---|---|
| SYRS | 要求仕様 | `docs/syrs.qmd` | なし | 仕様 | Updated | レビュー中 |
| SDP | 開発の計画 | `docs/sdp.qmd` | `docs/syrs.qmd` | 計画 | Updated | レビュー中 |
| REVP | レビューの計画 | `docs/revp.qmd` | `docs/sdp.qmd` | 計画 | Updated（PDR で求めた値） | レビュー中 |
| VERP | 検証の計画 | `docs/verp.qmd` | `docs/syrs.qmd`、`charcount/test_charcount.py` | 計画 | Updated | レビュー中 |
| VERR | 検証の報告 | `docs/verr.qmd` | `docs/verp.qmd`、`docs/usrd.qmd`、`charcount/test_charcount.py`、`docs/records/chk-cdr.qmd`、`docs/records/revm-cdr.qmd` | 報告 | Preliminary | レビュー中 |
| DOCL | ドキュメントの一覧 | `docs/docl.qmd` | なし | 記録 | Baseline | レビュー中 |
| HDR | 各ドキュメントのヘッダー | `docs/hdr.qmd` | `docs/docl.qmd` | 記録 | Baseline | レビュー中 |
| IMP | 情報管理の計画 | `docs/imp.qmd` | なし | 計画 | Updated | レビュー中 |
| STYP | 書き方の方針 | `docs/styp.qmd` | なし | 方針 | Updated（PDR で求めた値） | レビュー中 |
| IMPR | 情報管理の手順 | `docs/impr.qmd` | `docs/imp.qmd` | 手順 | Updated | レビュー中 |
| REVM | レビューの議事録 | `docs/records/revm-cdr.qmd` | `docs/revp.qmd` | 記録 | Baseline | レビュー中 |
| CHK | テストの結果の記録 | `docs/records/chk-cdr.qmd` | `docs/docl.qmd` | 記録 | Baseline | レビュー中 |
| USRD | 取扱説明書 | `docs/usrd.qmd` | `docs/syrs.qmd`、`docs/styp.qmd`、`charcount/charcount.py` | 記述 | Preliminary | レビュー中 |
| DEVR | ドキュメントの評価の報告 | `docs/devr.qmd` | `docs/usrd.qmd`、`docs/verr.qmd`、`docs/records/revm-cdr.qmd` | 報告 | Preliminary | レビュー中 |

各 qmd の `type` は、15289 の型を 1 個含む。SYRS の `type` は、15289 の型「仕様」と、分野 0 の型「要求仕様」を含む。そのため、SYRS には、分野 0 の要求の規則も適用される。各 qmd の `document_status` は、表の「CDR で求める成熟度」の値である。この例は、SRR と PDR の版を作成せず、CDR に提出する版を最初の版として作成した。そのため、全てのドキュメントの改訂の記号は A である。

### 除外した成果物

| 記号 | 除外の理由 |
|---|---|
| ARCH | `charcount` は、Python で記載した 1 個のスクリプトである。ハードウェアを有しないので、参照指定を付ける物理的な構成要素がない |

工程の表で SRR から CDR までの列が全て「なし」の成果物は、受入れの計画（ACCP）と保守の計画（MNTP）である。この 2 行は、パスを付けずに「未着手」のままにした。

## 主題の技術ドキュメント

主題の技術ドキュメントは、取扱説明書 `docs/usrd.qmd` である。型は記述で、成熟度は Preliminary である。説明書は、`charcount` について、次の事項を記載する。

- 使い方
- オプション
- 計数の方法
- 終了の状態

説明書の例の出力は、試験 `charcount/test_charcount.py` が実際の出力と比較する。

USRD について、成果物の条件 $\mathrm{deliv}(\delta)$ が有する 7 個の項の状態は、次のとおりである。式は、`.claude/skills/waiso-for-docs/SKILL.md` の「成果物の条件」にある。

| 項 | 状態 | 根拠 |
|---|---|---|
| row | 真 | 工程の表に、パス `docs/usrd.qmd` の行 USRD がある |
| approved | 偽 | 人間が承認していない。状態は「レビュー中」である |
| maturity | 偽 | 承認していないので、達した成熟度 $\hat\mu$ がない |
| miss | 真 | テスト `docs-items` の所見がない |
| unresolved | 真 | テスト `docs-placeholder` の所見がない |
| submit | 真 | 最新の `waiso_check` に、差戻しの所見がない |
| hum | 真 | Docs の規則の表に、判定者が LH の規則がない。そのため、人間の評定を待つ所見はない |

人間が USRD を Preliminary で承認すると、approved と maturity が真になり、$\mathrm{deliv}(\delta)$ は真になる。管理システムの API の `GET /api/waiso-for-docs/deliv?path=examples/waiso-auth/documentation/docs/usrd.qmd` は、7 個の項と積を返す。

## 実行の方法

1. `charcount/` で、次の試験のコマンドを実行する。

   ```
   python -m unittest -v test_charcount
   ```

   2026-11-30 に実行すると、`test_charcount.py` の 6 個の試験が全て合格した。結果は、検証の報告 `docs/verr.qmd` にある。

2. エージェントは、各成果物のパスを引数にして、管理システムのツール `waiso_check(path, target, domain="Docs")` を呼び出す。`target` は、成果物の 15289 の型である。

3. エージェントは、qmd の成果物と README で、ドキュメントのレビュー `waso_review` を受ける。この例のレビューは、レビュー 357 と 360 である。2 個のレビューは、どちらも確認待ちになった。

4. qmd を HTML に描画するときは、リポジトリーのルートで次のコマンドを実行する。

   ```
   quarto render examples/waiso-auth/documentation/docs
   ```

## waiso_check の結果

次の表は、2026-11-30 に実行した `waiso_check` の最新の結果である。結果の記録は、`docs/records/chk-cdr.qmd` にある。

| パス | 差戻し | 注意 | 提出できるか |
|---|---:|---:|---|
| `docs/syrs.qmd` | 0 | 1 | 提出できる |
| `docs/sdp.qmd` | 0 | 1 | 提出できる |
| `docs/revp.qmd` | 0 | 1 | 提出できる |
| `docs/verp.qmd` | 0 | 1 | 提出できる |
| `docs/imp.qmd` | 0 | 1 | 提出できる |
| `docs/styp.qmd` | 0 | 1 | 提出できる |
| `docs/impr.qmd` | 0 | 1 | 提出できる |
| `docs/usrd.qmd` | 0 | 1 | 提出できる |
| `docs/verr.qmd` | 0 | 1 | 提出できる |
| `docs/devr.qmd` | 0 | 1 | 提出できる |
| `docs/docl.qmd` | 0 | 1 | 提出できる |
| `docs/hdr.qmd` | 0 | 1 | 提出できる |
| `docs/records/revm-cdr.qmd` | 0 | 1 | 提出できる |
| `docs/records/chk-cdr.qmd` | 0 | 1 | 提出できる |

注意の所見は、全て規則 WI-38 の情報不足である。WI-38 は、和文の読みやすさを、jReadability の記録から計算した値で判定する。jReadability は、日本語の文章の読みやすさを測定するウェブのツールである。この例は、jReadability の記録を作成していない。そのため、どの qmd も、YAML のヘッダーに WI-38 のしきい値と記録を有しない。

規則 WI-36（行の言語）の判定者は、エディターである。そのため、`waiso_check` は WI-36 を判定しない。エージェントは、テスト `docs-language` を直接呼び出した。テストは、候補の行を 1 行出力した。その行は、`docs/docl.qmd` にある列の項目「題名」である。テストは、ライブラリー fastText で行の言語を判定する。fastText は、この 2 文字の行の言語を、ウクライナ語（uk）と判定した。この行は和文なので、この判定は誤りである。

## 各レビューの状態

CDR を通る条件は、`docs/waiso-auth/formalization/review.md` の「レビューを通る条件」の式である。式の $\nu(\delta, k)$ は、レビュー $k$ が解析の報告書に求める段階である。Docs の成果物は解析の報告書を含まない。そのため、$\nu(\delta, k)$ は全ての行で 0 である。

```math
\mathrm{pass}_{\text{Docs}}(k) \iff \forall \delta \in \Delta_{\text{Docs}} :\ \mu^{*}(\delta, k) \text{ がある} \Rightarrow
\bigl(\sigma(\delta) = \text{承認} \land \hat\mu(\delta) \ge \mu^{*}(\delta, k) \land \mathrm{submit}(\delta)\bigr) \lor \sigma(\delta) = \text{除外}
```

| レビュー | 成熟度を求める成果物 | 状態 | 通らない理由 |
|---|---|---|---|
| SRR | SYRS、SDP、REVP、VERP、VERR、DOCL、HDR、IMP、STYP、IMPR、REVM、CHK | 未通過 | 12 行が「レビュー中」で、承認されていない |
| PDR | SRR の 12 行と ARCH | 未通過 | SRR の理由に加え、ARCH の除外が決定されていない |
| CDR | PDR の 13 行と USRD、DEVR | 未通過 | PDR の理由に加え、USRD と DEVR が承認されていない |

14 行の submit は、全て真である。そのため、人間が「人間に依頼する承認」の節の成果物の承認と除外の承認をすると、3 回のレビューの条件は真になる。

## 人間に依頼する承認

| 承認 | 対象 | 決定すること |
|---|---|---|
| 成果物の承認 | 「成果物の一覧」の 14 行 | 各行を、「CDR で求める成熟度」の列の値で承認する。`waso_organize_deliverable(root="examples/waiso-auth/documentation", code=記号, state="承認", maturity=成熟度)` を使用する |
| 除外の承認 | ARCH | 除外の理由を認めるか |
| WI-38 の扱い | 14 個の qmd | jReadability の記録を作成するか。jReadability はウェブのツールなので、文章を外部のサービスに送信する判断が必要である |

承認は、記録の型の成果物（DOCL、HDR、REVM、CHK）を含む。記録は、作成した後に内容を変更しない。この扱いは、分野 0 の規則 WD-17 による。WD は、`docs/waiso/rules/` の分野 0 のドキュメントの規則の識別子の接頭辞である。承認の後にファイルが変わった成果物は、「要更新」になる。

## ディレクトリーの内容

| パス | 内容 |
|---|---|
| `README.md` | このファイル |
| `charcount/` | コマンド `charcount` の本体、試験、入力の例（`charcount/README.md`） |
| `docs/` | qmd で記載した成果物（`docs/README.md`） |
| `docs/records/` | レビューごとに作成する記録の成果物（`docs/records/README.md`） |
