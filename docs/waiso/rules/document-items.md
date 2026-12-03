# document の規則（ドキュメントの種類と情報項目）

このファイルは、WAISO の規則のうち、ドキュメントと工程を扱う規格の群（document）から立てた規則の前半を有する。前半は、次の事柄を扱う。

- ドキュメントの種類
- ヘッダーのデータフィールド
- 情報項目の内容

後半の、要求と工程の規則は [document-requirements.md](document-requirements.md) にある。表の形と記述の規則は、[README.md](README.md) にある。管理システムがテストに使用する規則は、人間が管理 GUI（管理システムの画面）で承認した規則である。

## 規格と、規則を立てた範囲

この群の規格は 5 本で、このファイルは次の 3 本から立てた規則を有する。版は src/WAISO-harness/data/standards.tsv の版である。

| 規格 | 版 | 扱う事柄 |
|---|---|---|
| ISO 29845 | 2011 | ドキュメントの種類 |
| ISO 7200 | 2004 | 表題欄とドキュメントのヘッダーのデータフィールド |
| ISO/IEC/IEEE 15289 | 2019 | ライフサイクルの情報項目の内容 |

規則の根拠に参照したのは、次の無料の範囲である（docs/sources/standards/document-structure/ と docs/sources/standards/process/iso-iec-ieee/）。本文はどれも購入していない。

- 5 本の目次
- 15288 を除く 4 本のプレビュー

プレビューで参照した箇条は、次の三つである。

- 適用範囲
- 引用規格
- 用語と定義

目次と、プレビューの適用範囲と用語と定義は、原文のユニットとして .work/units/waiso/units.jsonl にある。プレビューの引用規格の箇条は、原文のユニットに切り分けていない。

このファイルの規則の対象は、[成果物の表](../../waiso-auth/pcb/process.md) にある成果物のうち、次のものである。

- qmd（Quarto のマークダウン）で記述するドキュメントと、その YAML のヘッダー
- 部品表と、回路図の表題欄

規則には、根拠を目次か無料のプレビューで確認したものに「無料」、目次の外の知識で立てたものに「知識」の水準を付けた。水準が知識の規則への違反は、差し戻さず、注意として扱う（[decisions.md](../decisions.md) の決定 7）。

規則の列には、根拠の箇条の原文を写した。原文のユニットが箇条の本文を有するときは、本文の文を写した。本文の文を写した規則は、WD-2、WD-11、WD-12 である。ほかの規則では、原文のユニットは箇条の見出しを有するので、目次の見出しを写した。規則が求める内容のうち、本文で確認する点は、節「要求の内容と本文で確認する点」にある。

## 規則の表

### ISO 29845

| ID | 規格 | 箇条 | 水準 | 範囲 | 対象 | テスト | 規則 | パラメーター | 判定者 | 分野 | 重大 | 件数 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WD-1 | ISO 29845 | 3.2 | 知識 | S | ドキュメント | doctype | Document types | {"types": ["Part drawing", "Assembly drawing", "Tabular drawing", "Fabrication drawing", "Installation drawing", "Layout drawing", "Interface drawing", "Outline drawing", "Supplier drawing", "Illustration drawing", "Space envelope drawing", "Block plan", "Site plan", "Part model", "Assembly model", "Installation model", "Interference model", "Space envelope model", "Annotated design model", "Overview diagram", "Network map", "Block diagram", "Network diagram", "Circuit diagram", "Function diagram", "Process flow diagram", "P&I diagram", "Angular chart", "Structure diagram", "Graph", "Parts list", "Document list", "Bill-of-material", "Signal list", "Coordinate data list", "Apparatus list", "Connection table", "Standard", "Technical specification", "Requirement specification", "Part definition", "Calculation sheet", "Process specification", "Assembly instruction", "Test specification", "Plan", "Test plan", "Quality plan", "Report", "Test report"]} | P | 0 | 0 | なし |
| WD-2 | ISO 29845 | 3.1.12 | 知識 | N | 部品表 | なし | document in which the information is presented in columns and rows | なし | L | 0 | 0 | なし |
| WD-3 | ISO 29845 | 4.7.3 | 知識 | F | 部品表 | なし | Bill-of-material (BOM) | なし | L | 0 | 1 | なし |
| WD-4 | ISO 29845 | 4.7.2 | 知識 | F | ドキュメント | なし | Document list | なし | L | 0 | 0 | 3 |

### ISO 7200

| ID | 規格 | 箇条 | 水準 | 範囲 | 対象 | テスト | 規則 | パラメーター | 判定者 | 分野 | 重大 | 件数 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WD-5 | ISO 7200 | 5.1 | 知識 | S | ドキュメント | titleblock | Identifying data fields | {"fields": ["legal_owner", "identification_number", "revision_index", "date_of_issue", "language_code"]} | P | 0 | 1 | なし |
| WD-6 | ISO 7200 | 5.2 | 知識 | S | ドキュメント | titleblock | Descriptive data fields | {"fields": ["title"]} | P | 0 | 0 | なし |
| WD-7 | ISO 7200 | 5.3 | 知識 | S | ドキュメント | titleblock | Administrative data fields | {"fields": ["responsible_department", "creator", "document_type", "document_status"]} | P | 0 | 0 | なし |
| WD-8 | ISO 7200 | 5.3.4 | 知識 | N | ドキュメント | なし | Approval person | なし | L | 0 | 1 | なし |
| WD-9 | ISO 7200 | 5.1.8 | 知識 | N | ドキュメント | なし | Language code | なし | L | 0 | 0 | なし |
| WD-10 | ISO 7200 | 5.1.4 | 知識 | F | ドキュメント | なし | Revision index | なし | L | 0 | 1 | なし |
| WD-11 | ISO 7200 | 1 | 知識 | N | 回路図 | なし | This International Standard specifies the data fields used in the title blocks and headers of technical product documents. | なし | L | 0 | 0 | なし |

### ISO/IEC/IEEE 15289

| ID | 規格 | 箇条 | 水準 | 範囲 | 対象 | テスト | 規則 | パラメーター | 判定者 | 分野 | 重大 | 件数 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WD-12 | ISO/IEC/IEEE 15289 | 3.1.10 | 知識 | F | ドキュメント | なし | uniquely identified unit of information for human use | なし | L | 0 | 1 | なし |
| WD-13 | ISO/IEC/IEEE 15289 | 7 | 知識 | F | ドキュメント | なし | Generic types of information items | なし | L | 0 | 0 | なし |
| WD-14 | ISO/IEC/IEEE 15289 | 7.3 | 知識 | F | ドキュメント | なし | Generic content | なし | L | 0 | 0 | なし |
| WD-15 | ISO/IEC/IEEE 15289 | 7.6 | 知識 | F | ドキュメント | なし | Generic content | なし | L | 0 | 1 | なし |
| WD-16 | ISO/IEC/IEEE 15289 | 9.2 | 知識 | F | ドキュメント | なし | Generic content | なし | L | 0 | 1 | なし |
| WD-17 | ISO/IEC/IEEE 15289 | 6.2 | 知識 | F | ドキュメント | なし | Records compared to information items (documents) | なし | L | 0 | 1 | なし |
| WD-18 | ISO/IEC/IEEE 15289 | 10.6 | 知識 | F | ドキュメント | なし | Change request | なし | L | 0 | 1 | なし |

7.3、7.6、9.2 の目次の見出しは、型の名前（Plan、Report、Record）と Generic content をダッシュでつないだ見出しである。WD-14〜WD-16 の規則の列には、ダッシュの後の部分を写した。規則の対象の型は、箇条の番号で区別する。

## 判定者、重大、件数の理由

決定の方法は、[README.md](README.md) の「判定者、分野、重大、件数の決定の方法」にある。範囲が S でない規則の判定者は、原則としてエディター（L）にした。人間（H）にする規則は、エディターでは判定できない十分な理由がある規則である（ユーザーの 2026-11-29 の決定。[math/README.md](math/README.md)「判定者の決定の方法」）。このファイルの規則に、判定者が H の規則はない。この表には、次のどれかに該当する規則を載せる。

- 判定者が L か H である
- 重大が 1 である
- 件数に数を記載した

| ID | 判定者の理由 | 重大の理由 | 件数の理由 |
|---|---|---|---|
| WD-2 | 部品表のファイルが表の形かは、ファイルの文字を参照すれば決定できる。 | なし | なし |
| WD-3 | 部品表と回路図の参照指定は、どちらもファイルの中の文字列として突き合わせられる。 | 参照指定が一致しないと、部品が抜けるか違う部品が載り、回路が動かない。 | なし |
| WD-4 | 一覧の行と各ドキュメントのヘッダーの値は、文字として突き合わせられる。 | なし | 一覧から抜けたドキュメントが多いと、認証官は一覧から成果物を探せない。 |
| WD-5 | なし | 識別番号か改訂の記号がないと、認証官は審査した版を特定できない。 | なし |
| WD-8 | document_status と approval_person の値を参照すれば決定できる。 | 承認した人の名前がないと、認証官は承認を確認できない。 | なし |
| WD-9 | language_code の値が ISO 639 のコードかは、値を参照すれば決定できる。 | なし | なし |
| WD-10 | 承認した版と今の版の内容と revision_index を、文字で比べれば決定できる。 | 同じ改訂の記号で内容が違うと、承認していない内容で製造と審査が進む。 | なし |
| WD-11 | 表題欄の値は、.kicad_sch の title_block に文字で記載されている。 | なし | なし |
| WD-12 | 各ドキュメントの identification_number の値を比べれば決定できる。 | 二つのドキュメントの識別番号が同じであると、参照の対象のドキュメントを一つに決定できない。 | なし |
| WD-13 | 節の見出しを参照すれば決定できる。 | なし | なし |
| WD-14 | 計画の節の見出しと内容を参照すれば決定できる。 | なし | なし |
| WD-15 | 報告の節の見出しと内容を参照すれば決定できる。 | 結論のない報告は、読み手に結果を知らせるという報告の目的を果たさない。 | なし |
| WD-16 | 記録の中の日付、識別番号、ツールの版、結果を参照すれば決定できる。 | 対象、ツール、結果のどれかがないと、第三者が判定を再現できず、記録が証拠にならない。 | なし |
| WD-17 | 前に作成した記録と今の記録の内容を、文字で比べれば決定できる。 | 作成した後に変更した記録は、作成した時点の結果の証拠にならない。 | なし |
| WD-18 | 変更の要求の記録と、成果物の変更の履歴を参照すれば決定できる。 | 承認のない変更があると、ベースラインと今の成果物が食い違い、承認した設計と違うものが製造される。 | なし |

## 無料の規則の根拠

水準を無料にした規則の根拠は、次のとおりである。

| ID | 根拠 |
|---|---|
| WD-2 | ISO 29845 の 3.1.12 は、list を、情報を行と列で示すドキュメントと定義する。目次の 4.7.3 は、部品表（Bill-of-material）を list の一つに置く。 |
| WD-5〜WD-7 | ISO 7200 の目次は、箇条 5.1〜5.3 にデータフィールドの名前を挙げる。WAISO の定式化は、各ドキュメントが YAML のヘッダーに ISO 7200 のデータフィールドを有すると規定する（[formalization.md](../formalization.md) の「回路とドキュメントの成果物」）。 |
| WD-9 | ISO 7200 の目次の 5.1.8 は、言語コード（Language code）のデータフィールドを挙げる。プレビューの箇条 2 は、言語の名前のコードとして ISO 639 を引用規格に挙げる。箇条 2 は原文のユニットにないので、規則の箇条を 5.1.8 にした。 |
| WD-10 | ISO 7200 の目次の 5.1.4 は、改訂の記号（Revision index）のデータフィールドを挙げる。ISO/IEC/IEEE 15289 の 3.1.12 の注記 2 は、一つの情報項目に複数の版ができることを述べる。 |
| WD-11 | ISO 7200 の適用範囲は、この規格を全ての種類の技術製品のドキュメントに適用すると規定する。手作業の設計と計算機による設計の両方が対象である。規則の列には、適用範囲の第 1 文を写した。データフィールドの名前は、目次の箇条 5 にある。 |
| WD-12 | ISO/IEC/IEEE 15289 の 3.1.10 は、ドキュメントを、人が使用するための、一意に識別した情報の単位と定義する。 |

## パラメーターの値と根拠

### WD-1 の types

| 値 | 根拠 | 水準 |
|---|---|---|
| types のうち、Plan と Report を除く 48 個 | ISO 29845 の目次で 4.2〜4.8 にある見出しから、表の後に挙げる見出しを除いたものである。数は 48 で、3.2 の項目の数（3.2.1〜3.2.48）と同じである。そのため、3.2 で定義した種類の名前と判断して使用した。3.2 の項目の名前は、プレビューに表示されていない。 | 知識 |
| Plan と Report | 目次の 4.8.3 と 4.8.4 の見出しである。WAISO の成果物のうち、開発の計画と検証の報告は、Test plan、Quality plan、Test report のどれにも該当しない。そのため、この 2 個を追加した。3.2 の本文にこの 2 個の種類がないときは、types から除くかを人間が決定する。 | 知識 |

48 個の選択では、次の見出しを除いた。

- General
- 表現の形の見出し（Drawing、Model、Diagram、Chart、List、Textual）
- Specification and instruction
- Plan と Report（前の表の 2 行目で扱う）

4.6 の Graph は、表現の形の見出しで、下に種類の見出しを有しない。そのため、Graph を種類の名前の一つとして 48 個に含めた。

値は、目次の見出しの英語のまま記載する。括弧の中の言い換え（Bill-of-material (BOM) の BOM、P&I diagram の括弧）は除いた。ヘッダーの document_type には、この値の一つを英語のまま記載する。

### WD-5〜WD-7 の fields

| 規則 | 値 | 根拠 | 水準 |
|---|---|---|---|
| WD-5 | legal_owner、identification_number、revision_index、date_of_issue、language_code | ISO 7200 の目次の 5.1.2〜5.1.5 と 5.1.8 の見出しである | 知識 |
| WD-6 | title | 目次の 5.2.2 の見出しである | 知識 |
| WD-7 | responsible_department、creator、document_type、document_status | 目次の 5.3.2、5.3.5、5.3.6、5.3.8 の見出しである | 知識 |

YAML の項目の名前は、見出しの英語を小文字にし、語の間を「_」でつないだ。WASo-JP のテスト document.py は、YAML のヘッダーの最上位の項目を 1 行ずつ参照する。そのため、各データフィールドは「名前: 値」の 1 行で記載する。

次の見出しのデータフィールドは、fields に含めなかった。

| 見出し | 含めなかった理由 |
|---|---|
| 5.1.6 Segment/sheet number、5.1.7 Number of segments/sheets | qmd のドキュメントは、一つのセグメントである。回路図のシートの番号は、KiCad が付ける。 |
| 5.2.3 Supplementary title、5.3.3 Technical reference、5.3.7 Classification/key words | 値が空のドキュメントがあり得る。テストは空の値も指摘する。 |
| 5.3.4 Approval person | 承認の前のドキュメントでは、値が空になる。承認した版の規則は、WD-8 にした。 |
| 5.3.9 Page number、5.3.10 Number of pages、5.3.11 Paper size | ISO 7200 の 3.6 は、ページを表示に依存する区分と定義する。Quarto で HTML に描画する qmd では、ページと紙の大きさが決定されない。 |

どのデータフィールドを ISO 7200 が必須にしているかは、本文に記載されている。本文は参照していないので、必須かどうかの水準は知識である。fields には、WAISO のどのドキュメントでも値が必ず決定されるデータフィールドを選択した。

## 水準が知識の規則の資料

水準が知識の規則は、根拠にした資料の文を、規則の列に写した。資料は、次の表のとおりである。

| 規則 | 資料 | 規則の列に写した文の場所 |
|---|---|---|
| WD-1、WD-3、WD-4 | ISO 29845 の目次（docs/sources/standards/document-structure/iso-2011-29845-document-types-contents.md） | 3.2、4.7.3、4.7.2 の見出し |
| WD-8 | ISO 7200 の目次（docs/sources/standards/document-structure/iso-2004-7200-title-blocks-contents.md） | 5.3.4 の見出し |
| WD-13〜WD-18 | ISO/IEC/IEEE 15289 の目次（docs/sources/standards/process/iso-iec-ieee/iso-iec-ieee-2019-15289-information-items-contents.md） | 箇条 7 の見出しと、7.3、7.6、9.2、6.2、10.6 の見出し。7.3、7.6、9.2 では、見出しのダッシュの後の部分 |

## 要求の内容と本文で確認する点

規則の列の見出しと文は、規則の主題を示す。規則が求める内容は、次の表の点を本文で確認して決定する。確認した後に、規則の列を、要求を規定する本文の文に替える。

| ID | 照らす箇条 | 確認する点 |
|---|---|---|
| WD-1 | ISO 29845 3.2、4.8.3、4.8.4 | 3.2.1〜3.2.48 の名前が、types の 48 個と同じか。Plan と Report が種類として定義されているか。 |
| WD-2 | ISO 29845 3.1.12、4.7.3 | 部品表を、行と列から成る表の形で記述することを求めるか |
| WD-3 | ISO 29845 3.2、4.7.3 | 部品表の定義が、参照指定を列に求めるか。部品表の参照指定の集合を、回路図の参照指定の集合と一致させることを求めるか |
| WD-4 | ISO 29845 4.7.2 | ドキュメントの一覧に載せる項目。識別番号、題名、改訂の記号、ドキュメントの種類を含むか |
| WD-5〜WD-7 | ISO 7200 5、6 | 各データフィールドが必須か任意か。各データフィールドの文字数の最大値。最大値が分かれば、値の長さを確認する規則を追加できる。 |
| WD-8 | ISO 7200 5.3.4、5.3.8 | 承認する人のデータフィールドを、どの状態のドキュメントに求めるか。ドキュメントの状態の値の一覧。 |
| WD-9 | ISO 7200 2、5.1.8 | 言語コードに、ISO 639 のどの部（2 字か 3 字か）を使用するか |
| WD-10 | ISO 7200 5.1.4 | 承認の後に内容を変更したドキュメントに、前の版と違う改訂の記号を求めるか |
| WD-11 | ISO 7200 1、5 | 回路図の各シートの表題欄に、題名、改訂の記号、発行日、法的所有者、識別番号（KiCad の title、rev、date、company、comment 1）を求めるか |
| WD-12 | ISO/IEC/IEEE 15289 3.1.10 | WAISO の二つのドキュメントが、同じ identification_number を有しないことを求めるか |
| WD-13 | ISO/IEC/IEEE 15289 7.2〜7.8 | 全ての汎用の型が有する内容として、範囲、参照するドキュメント、変更の履歴を挙げているか |
| WD-14 | ISO/IEC/IEEE 15289 7.3 | 7.3 の Generic content が挙げる項目。日程、資源、責任、リスクを含むか |
| WD-15 | ISO/IEC/IEEE 15289 7.6 | 7.6 の Generic content が挙げる項目。結論を含むか |
| WD-16 | ISO/IEC/IEEE 15289 9.2 | 9.2 の Generic content が挙げる項目。記録した日、対象の成果物の識別番号と改訂の記号、使用したツールとその版、結果を含むか |
| WD-17 | ISO/IEC/IEEE 15289 6.2、6.3 | 記録と情報項目の違いとして、記録を作成した後に変更しないことを記載しているか |
| WD-18 | ISO/IEC/IEEE 15289 10.6、ISO/IEC/IEEE 15288 6.3.5 | Baseline 以上の成熟度で承認した後の変更に、変更ごとの、承認を受けた変更の要求を求めるか |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 記録なし | 最初の版。日付ごとの変更の記録はない |
| 2026-11-29 | 規則の列を、根拠の箇条の原文（本文の文か、目次の見出し）にした。WD-9 の箇条を 5.1.8 にした。節「水準が知識の規則の資料」を追加した。節「要求の内容と本文で確認する点」を一つの表にし、全ての規則の確認する点を記載した。禁止の語を規定の語にした |
