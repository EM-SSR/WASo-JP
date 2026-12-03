# Docs の規則の表（型の項目、見出しの構造、ドキュメントの状態）

## 範囲

このファイルは、Docs（ドキュメントのプロファイル）の規則のうち、20 個を有する。対象は、ISO/IEC/IEEE 15289 の型を、YAML（YAML Ain't Markup Language）のヘッダーの type に有するドキュメントである。ドキュメントの形式は、Quarto の Markdown（qmd）か markdown である。20 個は、次の事柄を判定する。

- 型ごとの必須の節と、その内容
- 見出しの段と細分
- 未定の語と、リンクの参照先
- 完全さと一貫性
- ドキュメントの状態

14 個はプログラムが判定し、6 個はエディターが判定する。

次の事項は、[README.md](README.md) にある。

- Docs の規則を分割した 4 個のファイル
- 重大を決定する意図した結果
- 既にある規則との統合

対象の列の 8 個の型は、$Y_{\text{Docs}}$ の型である。分野の列は、全て Docs である。

このファイルは、docs/waiso/rules/ のサブディレクトリー docs/ にある。この深さは、organize の規則 D-2 を満たすための例外である。例外の理由は、[docs/waiso/rules/README.md](../README.md)「ファイルの一覧」の後の段落にある。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [docs/waiso/rules/README.md](../README.md) | 表の形、判定者、分野、重大、件数の決定の方法 |
| [documentation/formalization.md](../../../waiso-auth/documentation/formalization.md) | $Y_{\text{Docs}}$、必須の項目 $R(y)$、成果物の条件 |
| [documentation/checks.md](../../../waiso-auth/documentation/checks.md) | Docs の 10 個のテストの式としきい値 |
| [translation-docs-management-math.md](../../translation-docs-management-math.md) | 規則が根拠にする節と、原文のユニット |
| [README.md](README.md) | Docs の規則のファイルの一覧、意図した結果、統合した候補 |

## 略語

| 略語 | 元の用語 |
|---|---|
| Docs | ドキュメントのプロファイル |
| Directives | ISO/IEC Directives Part 2（ISO/IEC 専門業務用指針 第 2 部） |
| qmd、YAML | Quarto の Markdown のファイル、qmd のヘッダーに使用するデータの形式（YAML Ain't Markup Language） |
| TBD、TBR | to be determined、to be resolved（24765 の 3.4168、3.4169） |

## 規格と、規則を立てた範囲

版は [src/WAISO-harness/data/standards.tsv](../../../../src/WAISO-harness/data/standards.tsv) の版である。

| 規格 | 版 | 規則を立てた範囲 |
|---|---|---|
| ISO/IEC Directives Part 2 | 2021（第 9 版） | 区分の配列（6.4 の表 2）、細分箇条と、宙に浮いた段落（22.3.2、22.3.3） |
| ISO/IEC/IEEE 24765 | 2017（第 2 版） | 15289 から引いた用語の定義（計画、手順、報告、方針、記述、TBD、TBR、include、complete、consistent） |
| ISO 7200 | 2004（第 2 版） | ドキュメントの状態のデータフィールド（5.3.8） |
| ISO/IEC/IEEE 15289 | 2019（第 4 版） | 型ごとの一般の内容（7.2〜7.8） |
| ISO 214 | 1976（第 1 版） | 要約の内容（4.1〜4.3） |

## 根拠にした原文のユニット

水準が本文の規則では、次の原文のユニットから、根拠の箇条の文をそのまま規則の列に写した。このファイルに、水準が無料の規則はない。原文のユニットの一覧は、[translation-docs-management-math.md](../../translation-docs-management-math.md)「検査と規則が根拠にする節」にある。

- ISO/IEC Directives Part 2：ユニット 6.4、22.3.2、22.3.3（.work/units/waiso/units.jsonl）。WI-1、WI-48、WI-2 は、6.4 の表 2 の行の文字を写した。
- ISO/IEC/IEEE 24765：ユニット 3.686、3.798、3.1123、3.1909、3.2913、3.2958、3.3035、3.3412、3.4168、3.4169（docs/md-ref/WAISO-JP/sw-vocabulary/iso-iec-ieee-24765/）。決定 52 で取った本文である。規則の列には、用語の定義の文を写した。WI-9 と WI-10 は、3.2958 の同じ定義 2 を写した。2 個の規則は、テストと範囲で分かれる。
- ISO/IEC/IEEE 15289：ユニット 3.1.7（.work/units/waiso/units.jsonl）。WI-14 の重要な情報の定義である。

ISO 7200 の 5.3.8、15289 の 7.2〜7.8、ISO 214 の 4.1〜4.3 を含む原文のユニットはない。そのため、WI-37、WI-40、WI-45 の水準は知識である。箇条の番号は、目次のユニットで確認した。規則の列に写した資料の文は、「水準が知識の規則の資料」の節にある。原文の和訳は、既定では作成しない（WAISO-Auth の決定 64）ので、規則の列に訳文を添えていない。

## 候補から分割した規則

1 個の候補の内容が原文の 2 個の文にわたるときは、文ごとに規則を分割した。分割した規則の ID は、候補の最後の ID WI-47 の後に続けた。

| 候補 | 分割した規則 | 理由 |
|---|---|---|
| WI-1 | WI-1（範囲）、WI-48（引用規格） | Directives の表 2 は、範囲と引用規格を別の行に記載する |
| WI-12 | WI-12（TBD）、WI-49（TBR） | 24765 は、TBD と TBR を 3.4168 と 3.4169 の別の項目で定義する |

## 規則の表

| ID | 規格 | 箇条 | 水準 | 範囲 | 対象 | テスト | 規則 | パラメーター | 判定者 | 分野 | 重大 | 件数 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WI-1 | ISO/IEC Directives Part 2 | 6.4 | 本文 | S | 記述、計画、方針、手順、報告、要求、仕様、記録 | docs-items | Scope Mandatory | {"kinds": ["missing-section", "empty-section"], "items": [{"key": "範囲", "where": "heading", "names": ["範囲"]}]} | P | Docs | 1 | なし |
| WI-48 | ISO/IEC Directives Part 2 | 6.4 | 本文 | S | 記述、計画、方針、手順、報告、要求、仕様、記録 | docs-items | Normative references Mandatory | {"kinds": ["missing-section", "empty-section"], "items": [{"key": "参照", "where": "heading", "names": ["参照するドキュメント"]}]} | P | Docs | 1 | なし |
| WI-2 | ISO/IEC Directives Part 2 | 6.4 | 知識 | S | 記述、計画、方針、手順、報告、要求、仕様、記録 | docs-items | Symbols and abbreviated terms Conditional | {"kinds": ["missing-section", "empty-section"], "items": [{"key": "記号と略語", "where": "heading", "names": ["記号と略語", "略語", "記号", "用語と定義"], "cond": "abbreviation"}]} | P | Docs | 0 | なし |
| WI-3 | ISO/IEC Directives Part 2 | 22.3.2 | 本文 | S | 記述、計画、方針、手順、報告、要求、仕様、記録 | docs-numbering | A clause may be subdivided into subclauses as far as the fifth level | {"kinds": ["depth"], "max_depth": 5} | P | Docs | 0 | 3 |
| WI-4 | ISO/IEC Directives Part 2 | 22.3.2 | 本文 | S | 記述、計画、方針、手順、報告、要求、仕様、記録 | docs-numbering | A subclause shall not be created unless there is at least one further subclause at the same level. | {"kinds": ["single-child"]} | P | Docs | 0 | 3 |
| WI-5 | ISO/IEC Directives Part 2 | 22.3.3 | 本文 | S | 記述、計画、方針、手順、報告、要求、仕様、記録 | docs-numbering | "Hanging paragraphs" shall be avoided since reference to them is ambiguous. | {"kinds": ["hanging"]} | P | Docs | 0 | 3 |
| WI-6 | ISO/IEC/IEEE 24765 | 3.2913 | 本文 | S | 計画 | docs-items | information item that presents a systematic course of action for achieving a declared purpose, including when, how, and by whom specific activities are to be performed | {"kinds": ["missing-section", "empty-section"], "items": [{"key": "目的", "where": "heading", "names": ["目的"]}, {"key": "活動", "where": "heading", "names": ["活動"]}, {"key": "日程", "where": "heading", "names": ["日程"]}, {"key": "方法", "where": "heading", "names": ["方法"]}, {"key": "責任", "where": "heading", "names": ["責任"]}]} | P | Docs | 1 | なし |
| WI-7 | ISO/IEC/IEEE 24765 | 3.3035 | 知識 | S | 手順 | docs-items | information item that presents an ordered series of steps to perform a process, activity, or task | {"kinds": ["missing-section"], "items": [{"key": "手順の段", "where": "list"}]} | P | Docs | 1 | なし |
| WI-8 | ISO/IEC/IEEE 24765 | 3.3412 | 知識 | S | 報告 | docs-items | information item that describes the results of activities such as investigations, observations, assessments, or tests | {"kinds": ["missing-section", "empty-section"], "items": [{"key": "対象の活動", "where": "heading", "names": ["対象"]}, {"key": "結果", "where": "heading", "names": ["結果"]}]} | P | Docs | 1 | なし |
| WI-9 | ISO/IEC/IEEE 24765 | 3.2958 | 知識 | S | 方針 | docs-items | clear and measurable statements of preferred direction and behavior to condition the decisions made within an organization | {"kinds": ["missing-section", "empty-section"], "items": [{"key": "方針の文", "where": "heading", "names": ["方針"]}, {"key": "適用する決定", "where": "heading", "names": ["適用する決定"]}]} | P | Docs | 1 | なし |
| WI-10 | ISO/IEC/IEEE 24765 | 3.2958 | 知識 | N | 方針 | なし | clear and measurable statements of preferred direction and behavior to condition the decisions made within an organization | なし | L | Docs | 0 | 3 |
| WI-11 | ISO/IEC/IEEE 24765 | 3.1123 | 知識 | F | 記述 | なし | information item that represents a planned or actual concept, function, design, or object | なし | L | Docs | 0 | なし |
| WI-12 | ISO/IEC/IEEE 24765 | 3.4168 | 知識 | S | 記述、計画、方針、手順、報告、要求、仕様、記録 | docs-placeholder | to be determined | {"kinds": ["tbd"], "words": ["TBD"]} | P | Docs | 1 | なし |
| WI-49 | ISO/IEC/IEEE 24765 | 3.4169 | 知識 | S | 記述、計画、方針、手順、報告、要求、仕様、記録 | docs-placeholder | to be resolved | {"kinds": ["tbr"], "words": ["TBR"]} | P | Docs | 1 | なし |
| WI-13 | ISO/IEC/IEEE 24765 | 3.1909 | 知識 | S | 記述、計画、方針、手順、報告、要求、仕様、記録 | docs-link | having either the information or a reference to the information present in the document | {"kinds": ["broken"]} | P | Docs | 0 | 3 |
| WI-14 | ISO/IEC/IEEE 24765 | 3.686 | 知識 | F | 記述、計画、方針、手順、報告、要求、仕様、記録 | なし | including all critical information and any necessary, relevant information for the intended audience | なし | L | Docs | 1 | なし |
| WI-15 | ISO/IEC/IEEE 24765 | 3.798 | 知識 | F | 記述、計画、方針、手順、報告、要求、仕様、記録 | なし | without internal conflicts | なし | L | Docs | 1 | なし |
| WI-37 | ISO 7200 | 5.3.8 | 知識 | S | 記述、計画、方針、手順、報告、要求、仕様、記録 | docs-status | This International Standard specifies the data fields used in the title blocks and headers of technical product documents. | {"kinds": ["status-unknown", "status-mismatch"], "values": ["Initial", "Preliminary", "Baseline", "Updated", "Final"]} | P | Docs | 1 | なし |
| WI-40 | ISO/IEC/IEEE 15289 | 7.2〜7.8 | 知識 | F | 記述、計画、方針、手順、報告、要求、仕様 | なし | The information item contents are defined according to generic document types, as presented in Clause 7, and the specific purpose of the document, as presented in Clause 10. | なし | L | Docs | 0 | なし |
| WI-45 | ISO 214 | 4.1、4.2、4.3 | 知識 | N | 報告 | なし | This International Standard presents guidelines for the preparation and presentation of abstracts of documents. | なし | L | Docs | 0 | なし |

WI-14 の重要な情報は、15289 の 3.1.7 が規定する次の情報である。

- システムを安全に使用するための情報
- システムで作成した情報のセキュリティーの情報
- システムが作成するか保存する個人情報の保護の情報

範囲が S の規則のテストは、documentation/checks.md「検査の一覧」にある。範囲の W'、N、F の意味は、docs/waiso/rules/README.md の「表の形」にある。規則が判定する事柄は、テストのパラメーターと、次の節の判定者の理由が規定する。

## 判定者、重大、件数の理由

Docs の 4 個のファイルでは、全ての規則に重大と件数の理由を記載した。計画（[bootstrap-docs-management-math.md](../../../waiso-auth/profiles/bootstrap-docs-management-math.md)）は、フェーズ 5 の合格基準で、この理由を求める。判定者が L の規則は、エディターが成果物のファイルの文字を参照して判定できる規則である。最終の確認は、人間が行える。このファイルに、判定者が H の規則はない。

| ID | 判定者の理由 | 重大の理由 | 件数の理由 |
|---|---|---|---|
| WI-1 | テスト docs-items が見出しと、その下のブロックを計数する。 | 範囲がないと、読み手と認証官は、ドキュメントが何を扱うかを決定できない。 | ドキュメントに範囲の節は 1 個なので、違反は 1 件までで、件数の値は使用しない。 |
| WI-48 | 同上。 | 参照するドキュメントがないと、読み手と認証官は、根拠のドキュメントを追えない。 | ドキュメントに参照するドキュメントの節は 1 個なので、違反は 1 件までである。 |
| WI-2 | 同上。 | 略語の節がなくても、書き手は WASo-JP のルール Ⅰ-6-ク に従い、略語の元の用語を本文に記載する。 | ドキュメントに記号と略語の節は 1 個なので、違反は 1 件までである。 |
| WI-3 | テスト docs-numbering が見出しの「#」の数を計数する。 | 深い見出しは読みにくいが、情報は失われない。 | 3 件以上の違反は、見出しの構成の手順の誤りと見る。 |
| WI-4 | 同上。 | 一つだけの子の見出しは、参照を曖昧にしない。 | 同上。 |
| WI-5 | 同上。 | 宙に浮いた段落も、親の見出しで参照できる。 | 同上。 |
| WI-6 | テスト docs-items が見出しと、その下のブロックを計数する。 | 節が欠けた計画は、いつ、どのように、誰が活動を行うかを示さず、メモ書きの水準である。 | 型の項目は 1 個のドキュメントに 1 個なので、違反は項目ごとに 1 件までで、件数の値は使用しない。 |
| WI-7 | テスト docs-items が番号付きの列を計数する。 | 段の順序がない手順は、読み手が順に実行できない。 | 同上。 |
| WI-8 | テスト docs-items が見出しと、その下のブロックを計数する。 | 結果のない報告は、報告の目的を果たさない。 | 同上。 |
| WI-9 | 同上。 | 適用する決定のない方針は、組織の決定に条件を付けない。 | 同上。 |
| WI-10 | 文が判定できる条件（measurable）を有するかは、文を参照すれば決定できる。 | 判定できない文が一部にあっても、ほかの文で方針を守ったかを判定できる。 | 3 件以上の違反は、方針の書き方の誤りと見る。 |
| WI-11 | 記述の対象が計画の段階のものか、実際にあるものかは、本文を参照すれば決定できる。 | 記述が対象の段階を記載していなくても、記述の内容は読み手に伝わる。 | ドキュメントに対象は一つなので、違反は 1 件までである。 |
| WI-12 | テスト docs-placeholder が地の文の TBD を探す。 | 未定の値が残ったドキュメントは、メモ書きの水準である（formalization.md「成果物の条件」）。 | 1 件で重大なので、件数は要らない。 |
| WI-49 | テスト docs-placeholder が地の文の TBR を探す。 | 未解決の値が残ったドキュメントは、メモ書きの水準である。 | 同上。 |
| WI-13 | テスト docs-link が、リンクが指すファイルとアンカーを探す。 | 切れたリンクの情報も、参照先の名前から探せる。 | 3 件以上の切れたリンクは、ファイルを移した後のリンクの修正の漏れと見る。 |
| WI-14 | 読み手に必要な情報と重要な情報があるかは、範囲の節と本文を比較して判定する。 | 安全の情報が欠けると、読み手がシステムを安全に使用できない。 | 1 件で重大なので、件数は要らない。 |
| WI-15 | 二つの記述が矛盾するかは、二つを比較すれば決定できる。 | 矛盾する二つの記述は、読み手がどちらに従うかを決定できない。 | 同上。 |
| WI-37 | テスト docs-status が、YAML の document_status の値を、organize が保持する成果物の行と比べる。 | 状態が違うと、認証官は審査した版の成熟度を決定できない。 | 状態の欄は 1 個なので、違反は 1 件までである。 |
| WI-40 | 型の一般の内容のうち、文脈、表記、要約があるかは、節の見出しと本文を参照すれば決定できる。 | 文脈や要約がなくても、本文の情報は読み手に伝わる。 | 型は 1 個なので、違反は 1 件までである。 |
| WI-45 | 報告の要約が目的、方法、結果、結論を述べるかは、要約の段落を参照すれば決定できる。 | 要約が欠けても、報告の結果は結果の節で参照できる。 | 報告の要約は 1 個なので、違反は 1 件までである。 |

## パラメーターの値と根拠

documentation/checks.md は、テストのパラメーターの形を規定しない。このファイルの形は、checks.md の式の記号に合わせて決定した（仮説）。kinds は、checks.md「検査の一覧」の kind の値である。

### docs-items の items

items の各要素は、formalization.md「必須の項目 R(y)」の項目 $r = (\mathit{key},\ \mathit{where},\ N_r,\ \mathit{cond}_r)$ である。names が $N_r$、cond が $\mathit{cond}_r$ である。names の値は、formalization.md の $R(y)$ の表の既定の値である。

| 規則 | 値 | 根拠 | 水準 |
|---|---|---|---|
| WI-1 | 範囲 | Directives の表 2 は、範囲（Scope）を必須（Mandatory）にする | 本文 |
| WI-48 | 参照するドキュメント | 表 2 は、引用規格（Normative references）を必須にする | 本文 |
| WI-2 | 記号と略語、略語、記号、用語と定義 | 表 2 は、記号と略語（Symbols and abbreviated terms）を条件付（Conditional）にする | 知識 |
| WI-6 | 目的、活動、日程、方法、責任 | 24765 の 3.2913 は、計画を、宣言した目的のための活動の道筋で、いつ、どのように、誰が行うかを含むものと定義する | 本文 |
| WI-7 | 番号付きの列 | 24765 の 3.3035 は、手順を、段の順序付きの列と定義する | 知識 |
| WI-8 | 対象、結果 | 24765 の 3.3412 は、報告を、調査や試験などの活動の結果を記述する情報項目と定義する | 知識 |
| WI-9 | 方針、適用する決定 | 24765 の 3.2958 の定義 2 は、方針の文が組織の中の決定に条件を付けるとする | 知識 |

cond の値 abbreviation は、ドキュメントが略語か記号を使用することを表す。テストは、地の文にラテン文字の大文字が 2 字以上続く語か、数式があるとき、条件を真にする（仮説）。WI-7 で、番号付きの列がないときの指摘の kind は、missing-section にした。checks.md の kind に、列の欠けを表す値がないためである。

### docs-numbering の max_depth

WI-3 の 5 は、Directives の 22.3.2 が細分箇条を 5 段目までとすることによる。段の計数の方法は、checks.md「見出しの構造」の $\mathrm{depth}(h)$ の式による。

### docs-placeholder の words

WI-12 の TBD と WI-49 の TBR は、24765 の 3.4168 と 3.4169 の見出し語である。

### docs-status の values

WI-37 の values は、成熟度の列 $\mathcal{M}_\mu$ の 5 個の名前である（[formalization/review.md](../../../waiso-auth/formalization/review.md)「最終成果物」）。

## 水準が知識の規則の資料

次の 3 個の規則では、規則の列に、資料の文を写した。どの資料も、規格の発行元が無料で公開する試し読みのページで、箇条の本文を含まない。規則が判定する事柄は、目次の項目の名前と、判定者の理由の節で決定した。

| ID | 資料 | 写した文の箇所 | 規則の箇条を確認した目次の項目 |
|---|---|---|---|
| WI-37 | docs/sources/standards/document-structure/iso-2004-7200-title-blocks-preview.md | 1 Scope の第 1 文 | 5.3.8 Document status |
| WI-40 | docs/sources/standards/process/iso-iec-ieee/iso-iec-ieee-2019-15289-information-items-preview-1.md | 1 Scope の第 2 文 | Clause 7 の 7.2〜7.8 |
| WI-45 | docs/sources/standards/documentation/references/iso-1976-214-abstracts-preview.md | 1 SCOPE AND FIELD OF APPLICATION の第 1 文 | 4.1 Purpose、4.2 Methodology、4.3 Results and conclusions |

## 要求の内容と本文で確認する点

| ID | 照らす箇条 | 確認する点 |
|---|---|---|
| WI-37 | ISO 7200 5.3.8 | ドキュメントの状態の値の一覧と、成熟度の 5 個の名前の対応。規則の列に写す要求の文 |
| WI-40 | ISO/IEC/IEEE 15289 7.2〜7.8 | 型ごとの一般の内容の項目。文脈、表記、要約が、7 個の型の全てに含まれるか。規則の列に写す要求の文 |
| WI-45 | ISO 214 4.1〜4.3 | 要約に、目的、方法、結果、結論を記載することを求めるか。規則の列に写す要求の文 |
| WI-3〜WI-5 | ISO 2145 | 番号付けの段の最大値が、Directives の 5 段と同じか |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-29 | 最初の版 |
| 2026-11-29 | 規則の列を、根拠の箇条の原文の文にした。WI-1 から WI-48 を、WI-12 から WI-49 を分割した。水準が知識の規則の資料の節を追加した。列の見出しを「テスト」にした |
