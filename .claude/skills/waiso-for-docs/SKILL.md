---
name: waiso-for-docs
description: ドキュメントの成果物を作成し、認証官に提出する前に規格に沿って審査する。qmd と Markdown のドキュメントの YAML のヘッダーに、ISO/IEC/IEEE 15289 の型と、識別と管理のデータフィールドを記載するときに使用する。ドキュメントの必須の項目、見出しの段、未決の印 TBD と TBR をテストするときにも使用する。文の長さ、読点の数、続く漢字と名詞の数、段落の文の数をテストするときにも使用する。リンクの参照先、用語の書き方の一貫性、行の言語をテストするときにも使用する。和文の読みやすさを、成果物が記載したしきい値と比べるときにも使用する。ドキュメントが成果物の条件 deliv を満たすかを確認するときにも使用する。Docs の工程の表で、工程のレビュー（システム要求レビュー SRR から運用準備レビュー ORR まで）に提出するドキュメントを準備するときにも使用する。ほかの分野の成果物のうち、type に 15289 の型を有する qmd と Markdown のファイルを審査するときにも使用する。審査の共通の手順はスキル waiso-auth に、規格のデータはスキル waiso にある。
---

# waiso-for-docs でドキュメントを審査する手順

waiso-for-docs は、ドキュメントのプロファイルである。分野の名前は Docs である。waiso-for-docs は、waiso-auth に次のものを追加する。

- Docs の成果物の型
- Docs のテスト
- Docs の工程の表
- 成果物の条件 $\mathrm{deliv}(\delta)$ を返す API（Application Programming Interface）

Docs は、プロファイルの依存の木の根である（決定 53）。次の 7 個の分野は、Docs を祖先に有する。

- PCB
- CAD
- Design
- SW
- NW
- MG
- Math

そのため、ほかの分野の成果物のうち、type に Docs の型を有するものにも、Docs の規則が適用される。

スキル waiso-auth には、次の手順がある。

- 成果物の型の決定の方法
- 判定の値
- 所見の分類と扱い
- 提出の条件
- レビューを通る条件

規格の一覧、和訳、用語集、規則の表を参照する手順は、スキル waiso にある。

パスは全て、WASo-JP のリポジトリーのルートからの相対パスである。設計の理由は、次のファイルにある。

- docs/waiso-auth/documentation/formalization.md：Docs のプロファイルの規格、成果物の型、必須の項目 $R(y)$、成果物の条件 $\mathrm{deliv}(\delta)$、判定者、既にある成果物の type
- docs/waiso-auth/documentation/checks.md：10 個のテストの入力、指摘の種類 kind、違反の式、しきい値
- docs/waiso-auth/documentation/rule-candidates.md：規則の候補と、必須の項目の根拠
- docs/waiso-auth/documentation/process.md：Docs の工程と成果物の表
- docs/waiso-auth/documentation/design.md、design-tests.md：パッケージの設計と、試験の設計
- docs/waiso-auth/decisions/docs-management-math.md の決定 49、53、57、60：規格、型の形、しきい値、英語の用語
- docs/waiso-auth/decisions/rule-tables-and-vocabulary.md の決定 75：判定者

実装は src/WAISO-harness/waiso_for_docs にある。モジュールの一覧は、src/WAISO-harness/waiso_for_docs/README.md にある。サブエージェントは、src/WAISO-harness のファイルを変更しない。

## 略語

| 略語 | 元の用語 |
|---|---|
| qmd | Quarto が読み込む Markdown のファイルの形式（Quarto Markdown） |
| YAML | qmd のヘッダーに使用するデータの形式（YAML Ain't Markup Language） |
| STE | ASD-STE100 が規定する Simplified Technical English |
| Directives | ISO/IEC 専門業務用指針 第 2 部（ISO/IEC Directives, Part 2） |
| TBD、TBR | 未決の印。To Be Determined、To Be Reviewed |
| PCB、CAD | プリント基板（Printed Circuit Board）、コンピューターによる設計（Computer-Aided Design） |
| SW、NW、MG | ソフトウェア、ニューラルウェア、マネジメントのプロファイル |
| JSON | データの交換の形式（JavaScript Object Notation） |
| API | アプリケーションプログラミングインターフェース（Application Programming Interface）。管理システムが HTTP で受け付ける要求の仕様 |
| SARIF | 静的解析の結果の交換の形式（Static Analysis Results Interchange Format） |
| STEP | 製品データの交換の規格 ISO 10303（STandard for the Exchange of Product model data） |
| SRR | システム要求レビュー（System Requirements Review） |
| PDR | 基本設計レビュー（Preliminary Design Review） |
| CDR | 詳細設計レビュー（Critical Design Review） |
| QR | 適格性確認レビュー（Qualification Review） |
| AR | 受入れレビュー（Acceptance Review） |
| ORR | 運用準備レビュー（Operational Readiness Review） |

## 成果物の型

Docs の成果物の形式は、qmd（拡張子 .qmd）と Markdown（拡張子 .md）である。型は、YAML のヘッダーの type の値で決定する。拡張子では型を決定しない。Docs の型 $Y_{\text{Docs}}$ は、ISO/IEC/IEEE 15289 の 7 個の一般の型と、記録の型から成る（src/WAISO-harness/waiso_for_docs/\_\_init\_\_.py の TYPES）。

| 型 | 型ごとの必須の項目 |
|---|---|
| 記述 | なし |
| 計画 | 節「目的」「活動」「日程」「方法」「責任」「資源」「リスク」 |
| 方針 | 節「方針」「適用する決定」 |
| 手順 | 番号付きの列 |
| 報告 | 節「対象」「結果」「結論」 |
| 要求 | なし |
| 仕様 | なし |
| 記録 | YAML の欄 recorded、target、tool、tool_version、result |

type には、型を「、」で列挙できる。1 個のドキュメントが有する Docs の型は、1 個までである。Docs の型を 2 個以上記載したドキュメントでは、判定の値は情報不足になる。

type の値の例は、次のとおりである。

- 要求仕様（SYRS）：「要求仕様、仕様」。分野 0 の要求の規則と、Docs の規則の両方が適用される
- マネジメントのプロファイルの、プロジェクトの管理の計画（PMP）：「PMP、計画」
- 開発の計画（SDP）：type に「計画」を追加する。規則 WI-6 は、計画の型のドキュメントに、目的、活動、日程、方法、責任の 5 個の節を求める

### 全ての型に求める項目

Docs の型を有しないドキュメントにも、次の項目 $R_0$ を求める（src/WAISO-harness/waiso_for_docs/items.py の DEFAULTS）。

| 項目 | 場所 | 値 |
|---|---|---|
| 題名 | YAML の欄 | title |
| 識別のデータフィールド | YAML の欄 | legal_owner、identification_number、revision_index、date_of_issue、language_code |
| 管理のデータフィールド | YAML の欄 | responsible_department、creator、document_type、document_status |
| 範囲 | 節の見出し | 範囲 |
| 参照 | 節の見出し | 参照するドキュメント |
| 記号と略語 | 節の見出し | 記号と略語、略語、記号、用語と定義のどれか。地の文に 2 字以上の大文字のラテン文字の語があるか、数式のブロックがあるときに求める |
| 変更の履歴 | 節の見出し | 変更の履歴 |

見出しの名前は、先頭の番号（1、2.3、A.1 など）を除いて比べる。見出しの下に次のブロックが一つもない節は、内容がない節とみなす。

- 段落
- 列
- 表
- 数式
- コードのブロック

## テスト

1. `waiso_check(path, target, domain="Docs")` を呼ぶ。path は、リポジトリーのルートからの相対パスである。ほかの分野の成果物では、domain にその分野の名前を指定する。
2. 結果の所見を、スキル waiso-auth の「審査」の手順で参照し、ドキュメントを修正する。
3. 手順 1 から繰り返す。

### テストの一覧

Docs のテストは、次の表のとおりである（src/WAISO-harness/waiso_for_docs/checks/\_\_init\_\_.py）。規則の表の「テスト」の列が、この名前を指す。対象は、全て qmd と Markdown のファイルである。パラメーターの列は、テストの関数が読み込むキーと既定の値である。

| テスト | 違反の条件と kind | パラメーター |
|---|---|---|
| docs-items | 必須の項目がない。YAML の欄がない（missing-field）、節か番号付きの列がない（missing-section）、節に内容がない（empty-section） | items：項目のキーの列か、項目の定義（key、where、names、types）の列。names：キー → 見出しの名前の列 |
| docs-status | YAML の document_status が成熟度の 5 値のどれでもない（status-unknown）か、承認した成熟度と違う（status-mismatch）。document_status がないときは情報不足 | なし |
| docs-placeholder | 地の文に TBD（tbd）か TBR（tbr）がある | なし |
| docs-numbering | 見出しの段が最大値を超える（depth）、細分箇条が 1 個だけである（single-child）、見出しと最初の細分箇条の間にブロックがある（hanging） | max_depth（既定 5） |
| docs-sentence | 文の量がしきい値を超える。和文の文字の数（length-ja）、読点の数（comma）、続く漢字の数（kanji-run）、続く名詞の形態素の数（noun-run）、英文の語の数（手順の段は length-en-step、ほかは length-en）、セミコロンの数（semicolon） | length-ja（既定 100）、comma（3）、kanji-run（6）、noun-run（3）、length-en-step（20）、length-en（25）、semicolon（0） |
| docs-paragraph | 段落の文の数がしきい値を超える（sentences） | sentences（既定 6） |
| docs-link | リンクの参照先のファイルか、ファイルの中のアンカーがない（broken）。スキームを有する参照先（http: など）は判定しない | なし |
| docs-terms | 用語集の 1 個の用語を、英語の見出し語と訳語の両方で記載している（inconsistent） | なし |
| docs-language | 地の文の行の言語が、YAML の language_code と違う（line）。行は候補で、エディターが判定する。language_code がないときは情報不足 | なし |
| docs-readability | 和文の読みやすさ $X$ を、記録から計算した 1 行を返す（readability）。比べ方は、節「しきい値」による | records：記録のファイルの列。管理システムが YAML の results から追加する |

docs-sentence は、手順の段の英文に length-en-step を適用し、ほかの英文に length-en を適用する。手順の段は、型が手順のドキュメントにある、番号付きの列の項目である。文の言語は、fastText の言語判定のモデル lid.176 で決定する。和文の形態素は、kuromoji で取得する。外部のツールの版は、docs/waiso-auth/documentation/design.md「外部のツール」にある。

地の文は、段落、列の項目、表のセルの文字列である。地の文から、次のものを除く。

- YAML のヘッダー
- コードのブロックと、行の中のコード
- 数式
- URL
- 引用のブロック

docs-paragraph と docs-language は、表のセルも地の文から除く。

文は「。」か、ブロックの終わりで区切る。

### 判定者

判定者は、決定 75 に従う。規則の判定者は、原則としてエディター（L）である。判定者を人間（H）にする規則は、エディターでは判定できない理由がある規則である。

- テストを有する規則の判定者は、プログラムのテスト（P）である。
- 規則 WI-36 の判定者は、テストの列が docs-language でも、L である。プログラムが候補の行を出力し、エディターが候補を判定する。
- テストを有しない規則の判定者は L である。エディターは、ライターが `waso_review` を受けるときに、これらの規則を判定する。

2026-11-30 の規則の表（docs/waiso/rules/docs/）では、Docs の規則は 51 個で、判定者は P が 22 個、L が 29 個である。判定者が H と LH の規則はない。

## しきい値

しきい値の既定の値は、次のとおりである（docs/waiso-auth/documentation/checks.md「しきい値」）。人間が規則を承認した後に、テストがこの値を使用する（決定 57）。

| 量 | 既定の値 | 出典 |
|---|---|---|
| 見出しの段 | 5 以下 | Directives 22.3.2 |
| 細分箇条の数、細分箇条の前のブロックの数 | 1 以外、0 | Directives 22.3.2、22.3.3 |
| 和文の文字の数、読点の数、続く漢字の数 | 100、3、6 以下 | textlint の preset-ja-technical-writing 12.1.0 |
| 続く名詞の数 | 3 以下 | STE 2.1 |
| 英文の語の数 | 手順の段では 20 以下、ほかでは 25 以下 | STE 5.1、6.3 |
| セミコロンの数 | 0 | STE 8.1 |
| 段落の文の数 | 6 以下 | STE 6.6 |
| 欠けた項目の数、未決の印の数、参照先のないリンクの数 | 0 | formalization.md「成果物の条件」、24765 3.1909 |
| 用語の書き方の一貫性 | 1 | STE 1.11、9.4 |

### 成果物が記載するしきい値

和文の読みやすさ $X$ には、出典のしきい値がない。そのため、規則 WI-38 のパラメーターの threshold は artifact である。成果物は、評価の前にしきい値を記載する（決定 42、57）。ライターは、ドキュメントの YAML のヘッダーに、次の 2 個の欄を記載する。

| 欄 | 値 |
|---|---|
| thresholds の WI-38 | value（しきい値）、written（記載した日時） |
| results の WI-38 | value（成果物が記載した $X$）、records（記録のファイルの、ドキュメントのディレクトリーからの相対パスの列）、evaluated（評価を開始した日時） |

記録は、jReadability が出力した 1 個の JSON のファイルで、キー mean_length、kango、wago、verb、particle を有する。テストは、次の式で $X$ を計算する（Lee の式。r は百分率）。

```math
X = -0.056\,\bar\ell - 0.126\,r_{\text{漢語}} - 0.042\,r_{\text{和語}} - 0.145\,r_{\text{動詞}} - 0.044\,r_{\text{助詞}} + 11.724
```

比べ方は、大なりイコール（>=）である。記載した値と計算した値の差の許容幅は、0.005 である。次のどれかのとき、判定の値は違反になる。

- 計算した $X$ がしきい値より小さい
- 記載した $X$ と計算した $X$ の差が、許容幅を超える
- written が evaluated より前でない

written と evaluated が同じ日付で、どちらかが日付だけのとき、管理システムは written を前でないとみなす。同じ日に記載するときは、時刻まで記載する（src/WAISO-harness/waiso_auth/thresholds.py の before）。欄がないか、記録のファイルがないとき、判定の値は情報不足になる。

## 成果物の条件

メモ書きは、成果物の条件 $\mathrm{deliv}(\delta)$ が偽のドキュメントである（formalization.md「成果物の条件」）。

```math
\mathrm{deliv}(\delta) \iff \mathrm{row}(\delta) \ne \bot \ \land\ \sigma(\delta) = \text{承認} \ \land\ \hat\mu(\delta) \succeq \mu^{*}(\delta, k^{*}_d) \ \land\ \mathrm{miss}(\delta) = \emptyset \ \land\ \mathrm{unresolved}(\delta) = \emptyset \ \land\ \mathrm{submit}(\delta) \ \land\ \mathrm{hum}(\delta)
```

- $\mathrm{row}(\delta)$ は、organize の成果物の表で、パスが $\delta$ に一致する行である。
- $k^{*}_d$ は、今の工程を完了するレビューである。
- $\mathrm{miss}(\delta)$ は docs-items の指摘、$\mathrm{unresolved}(\delta)$ は docs-placeholder の指摘の集合である。
- $\mathrm{hum}(\delta)$ は、判定者が LH の規則に、人間の判定を待つ所見がないことである。

管理システムの API の GET /api/waiso-for-docs/deliv?path=（リポジトリーのルートからの相対パス）は、次の 7 個の項の真偽と、その積 deliv を返す。

- row
- approved
- maturity
- miss
- unresolved
- submit
- hum

## 工程

1. `waso_organize_plan(root, model="waiso-docs")` で、プロジェクトを Docs の工程の表に登録する。
2. docs/waiso-auth/documentation/process.md の「成果物の表」で、各成果物を提出するレビューと、求める成熟度を参照する。
3. 成果物の状態を、スキル waiso-auth の「工程とレビュー」の手順で進める。

レビューは、次の 6 個である（決定 39）。

- SRR
- PDR
- CDR
- QR
- AR
- ORR

Docs の成果物は、CAD の解析の報告書を含まない。そのため、解析の報告書に求める段階 $\nu(\delta, k)$ は、全ての行で 0 である。成果物の表は 17 行である。11 行は、PCB、CAD、Design の表に共通の成果物である。6 行は、Docs の成果物である。

| 記号 | 成果物 | 15289 の型 |
|---|---|---|
| SYRS | 要求仕様 | 仕様 |
| SDP | 開発の計画 | 計画 |
| REVP | レビューの計画 | 計画 |
| VERP | 検証の計画 | 計画 |
| ARCH | システムの構造と参照指定の表 | 記述 |
| VERR | 検証の報告 | 報告 |
| ACCP | 受入れの計画 | 計画 |
| USRD | 取扱説明書 | 記述 |
| MNTP | 保守の計画 | 計画 |
| DOCL | ドキュメントの一覧 | 記録 |
| HDR | 各ドキュメントのヘッダー | 記録 |
| IMP | 情報管理の計画 | 計画 |
| STYP | 書き方の方針 | 方針 |
| IMPR | 情報管理の手順 | 手順 |
| REVM | レビューの議事録 | 記録 |
| CHK | テストの結果の記録 | 記録 |
| DEVR | ドキュメントの評価の報告 | 報告 |

記録の型の成果物は、作成した後に内容を変更しない。各レビューでは、新しい版の記録を別のファイルとして作成する。

## ほかの分野の成果物

決定 53 により、ライターは、ほかの分野の qmd と Markdown の成果物の type に、15289 の型を追加する（formalization.md「既にある成果物の type」）。追加する型は、各分野の process.md の「15289 の型」の列の値である。追加すると、その型の必須の項目と、Docs の規則が適用される。ソースコード、SARIF、STEP、日程のファイルのように、qmd と Markdown でない形式の成果物には、Docs の規則は適用されない。
