# 原文をユニットとバッチに分けるスクリプト

このディレクトリーには、和訳する原文をユニットに分け、ユニットをバッチにまとめるスクリプトを置く。原文は次の二つである。

- W3C の COGA（Making Content Usable for People with Cognitive and Learning Disabilities）
- WAISO が使う規格

COGA のユニット、バッチ、種類は、[原文の分け方と訳し方](../../docs/translation/standard/units.md)に従って決める。COGA の ID とディレクトリーは、[ディレクトリー構成](../../docs/translation/standard/layout.md)に従って決める。規格の分け方は、この README の「WAISO の規格」から後の節と [WAISO の規格の和訳の手順](../../docs/waiso/translation.md)に書いた。

このディレクトリーのファイルと役割は、次のとおりである。

| ファイル | 役割 |
|---|---|
| coga.py | COGA の HTML をユニットに分け、units.jsonl とユニットごとの .md を書く |
| batch.py | units.jsonl のユニットをバッチにまとめ、batches.json を書く |
| standards.py | WAISO が使う規格について、無料で公開された原文をユニットに分け、units.jsonl、ユニットごとの .md、batches.json を書く |
| mechanical.py | 機械の規格（docs/sources/standards/mechanical/ の下）の原文の分け方。standards.py が呼ぶ |
| fulltext.py | PDF から抜き出した全文の原文を、目次に載った見出しでユニットに分ける。mechanical.py が使う |
| profiles.py | 3 分野（デザイン、ソフトウェア、ニューラルウェア）の規格の原文の分け方。standards.py が呼ぶ |
| profile-standards.md | profiles.py の分け方の説明 |
| docs_mg_math.py | Docs、MG、Math の 3 分野の規格の原文の分け方。standards.py が呼ぶ |
| docs_mg_math_texts.py | 3 分野の規格の全文と購入した本文から取り出す範囲 |
| text_spans.py | 全文の原文から、決めた範囲を取り出してユニットにする。docs_mg_math.py が使う |
| md_ref_units.py | 購入した本文のユニットを、docs/md-ref/WAISO-JP/{群}/{規格}/ に書く。standards.py が呼ぶ |
| vocabulary_list.py | ISO/IEC/IEEE 24765 の用語の一覧を書く。md_ref_units.py が呼ぶ |
| docs-management-math-standards.md | docs_mg_math.py の分け方の説明 |
| check_unchanged.py | 切り分けの前と後で、既にあるユニットとバッチの ID と語数を比べる |
| check_docs_mg_math.py | 3 分野の規格の切り分けについて、計画のフェーズ 1 の合格基準の 5 個を確認する |
| modal_forms.py | 3 分野の規格の原文のユニットから、規定の表現の形（shall、may など）を集めて数え、対応表 V（docs/md-ref/WAISO-JP/forms.md）と版の案の行と照らす |
| waiso_units.py | standards.py、mechanical.py、profiles.py が共に使う、文字の正規化、語数の数え方、ユニットと範囲の型 |
| glossary_subset.py | WAISO の規格ごとに、用語集 $T$ の行のうち、ユニットに出る語の行（$T\vert_u$）を取り出し、.work/units/waiso/{規格}/glossary-subset.md に書く |
| common.py | ユニットの型、1,500 語を超えるユニットの分割、出力、検査項目「原文を全て含む」の表示 |

Python 3.10 以降で動く。標準ライブラリーだけを使う。

## W3C COGA

### 実行の仕方

原文は 2021-04-29 版の HTML（https://www.w3.org/TR/2021/NOTE-coga-usable-20210429/ ）を保存して使う。リポジトリーのルートで次を実行する。

```
python tools/segment/coga.py <保存した HTML のパス>
python tools/segment/batch.py
```

出力先は次のとおりである。どれも .gitignore に入っており、いつでも作り直せる。

| ファイル | 内容 |
|---|---|
| .work/units/coga/units.jsonl | 1 行 1 ユニット。キーは id、heading_path、type、words、text |
| .work/units/coga/{id}.md | ユニットの本文。先頭のコメントに id、種類、語数を書く |
| .work/units/coga/batches.json | バッチの一覧。キーは id、type、words、units（ユニットの id の列） |

出力先を変えるときは、coga.py に `--out <ディレクトリー>` を、batch.py に units.jsonl のパスと `--out <ファイル>` を渡す。

coga.py は、検査項目「原文を全て含む」が成り立たないときと、markdown の語数が原文と食い違うブロックがあるときに、終了コード 1 を返す。

### ユニットの決め方

`<section id=...>` の入れ子でユニットを決める。

| 原文の節 | ユニット | ID | 種類 |
|---|---|---|---|
| 表紙、Abstract、Status of This Document | 1 個 | status | 書誌と記録 |
| §1 Summary | 1 個 | summary | 本文 |
| §2 Introduction | 1 個 | introduction | 本文 |
| §3 User Stories | User Story ごと | user-stories/objective-n/{ストーリー名} | ストーリーとペルソナ |
| §4.1 Introduction | 1 個 | design-guide/introduction | パターン |
| §4 の Objective の前書き | Objective ごと | design-guide/objective-n | パターン |
| §4 Design Guide | Pattern ごと | design-guide/objective-n/{パターン名} | パターン |
| §5 Usability Testing | 第 3 レベルの節（5.1〜5.5）ごと | usability-testing/{節名} | 本文 |
| §6 Use Cases / Personas | 一人ごと（シナリオを含む） | personas/{人名} | ストーリーとペルソナ |
| §7 Glossary | 1 個 | glossary | 用語 |
| 付録 A | 1 個 | appendix/mapping-user-needs-personas-and-patterns | 表 |
| 付録 B | 1 個 | appendix/considerations-for-different-contexts-and-policies | 本文 |
| 付録 C、D、E | 節ごと | appendix/change-log、appendix/acknowledgments、appendix/references | 書誌と記録 |

- ストーリー名とパターン名は、見出しから節番号と「(User Story)」「(Pattern)」を除き、英小文字とハイフンにしたものである。
- §3、§4、§6 の冒頭の文は、それぞれ user-stories、design-guide、personas のユニットにする。
- 見出ししか持たない節（§3 の各 Objective など）は、次のユニットの先頭に入れる。
- 1,500 語を超えるユニットは、原文の小見出しの位置で分け、ID の後ろに `#01`、`#02` を付ける。ファイルは `introduction/01.md` のようにディレクトリーに分ける。

### markdown への変換

- 次の要素を markdown にする。表のセルの中の箇条は `<br>` でつなぐ。
  - 見出し
  - 段落
  - 箇条（入れ子を含む）
  - 引用
  - 表
  - 定義リスト
- リンクは文字だけを残す。強調は `**`、`*` にする。
- 次のものは原文に数えず、出力にも入れない。
  - 目次（nav）
  - スクリプト
  - hidden の要素（定義の参照一覧）
  - 見出しの自己リンクの `§`
  - 「Back to Top」
  - 画像

### 語数の確認の方法

- 原文の語数は、HTML の木を節ごとにたどり、ブロック要素の境目に空白を入れて数える。
- ユニット側は、ブロックごとの語数を節ごとに合計する。節ごとの差を表示するので、どの節で文字が落ちたか分かる。
- markdown の記号を除いた語数も、ブロックごとに原文の語数と比べる。

## WAISO の規格

standards.py は、WAISO が使う規格について、無料で公開された原文と購入した本文をユニットに分け、バッチにまとめる。対象は次の四つである。

- src/WAISO-harness/data/standards.tsv の 18 本の規格。原文は、sources の列のディレクトリー（docs/sources/standards/ の下）から読む。分け方は「18 本の規格」の節に書いた。
- 機械の規格。原文は docs/sources/standards/mechanical/ の下から読む。分け方は「機械の規格」の節に書いた。
- 3 分野の規格。原文は docs/sources/standards/ の design/、software/、neuralware/ の下から読む。分け方は [profile-standards.md](profile-standards.md) に書いた。
- Docs、MG、Math の 3 分野の規格。原文は docs/sources/standards/ の documentation/、management/、math/、document-structure/ の下と、購入した本文の .work/waiso-auth/purchased/text/ から読む。分け方は [docs-management-math-standards.md](docs-management-math-standards.md) に書いた。

この節の最初には、三つに共通の実行の仕方を書く。その後に、18 本の規格と機械の規格の分け方を書く。

### 実行の仕方

リポジトリーのルートで次を実行する。

```
python tools/segment/standards.py
```

出力先は次のとおりである。どれも .gitignore に入っており、いつでも作り直せる。実行の度に、出力先の .md を全て消してから書く。

| ファイル | 内容 |
|---|---|
| .work/units/waiso/units.jsonl | 1 行 1 ユニット。キーは id、standard、clause、kind、words、source、text。source は「原文のファイル:最初の行-最後の行」の形 |
| .work/units/waiso/{規格}/{ユニットのファイル名}.md | ユニットの本文。先頭のコメントに、ID、規格、種類、語数、原文のファイルと行の範囲を書く |
| .work/units/waiso/batches.json | バッチの一覧。キーは id、standard、kind、words、units（「{規格}/{ユニットの ID}」の列） |

{規格} は、規格の ID を英小文字とハイフンにしたものである（ISO/IEC/IEEE 15288 なら iso-iec-ieee-15288）。ユニットのファイル名は、ユニットの ID の「#」を「-」にしたものである（toc#01 なら toc-01）。出力先は、`--out <ディレクトリー>` で変える。1 バッチの語数の上限は、`--max-words <語数>` で変える。

standards.py は、次のどちらかのときに終了コード 1 を返す。

- 検査項目「原文を全て含む」が成り立たない。
- markdown の語数が原文と食い違うブロックがある。

### 18 本の規格

#### 読む原文

ファイル名に規格の番号（29845、61082-1、j-std-001 など）を含むファイルを読む。次のファイルは読まない。

| ファイル | 読まない理由 |
|---|---|
| JIS のプレビュー（jsa-） | JIS は訳さず、訳語の根拠に使う |
| IEC の見え消し版の販売ページ（-rlv-） | 概要は、本体の販売ページと同じである |
| ISO の規格のページ（-catalog.md） | 概要は、プレビューの適用範囲を短くしたものである |

#### ユニットの決め方

| 発行元 | 原文 | 種類 | 取り出す範囲 | ID |
|---|---|---|---|---|
| ISO、ISO/IEC/IEEE | -contents.md | 目次 | 箇条書の行。ファイルの先頭にある取得の記録（URL、取得日、取得元）と、末尾の注は除く | toc |
| ISO、ISO/IEC/IEEE | -preview.md | まえがきの変更点 | Foreword のうち、「This ... edition cancels and replaces」の段落から、「Any feedback」の段落の前まで | foreword-changes |
| ISO、ISO/IEC/IEEE | -preview.md | 適用範囲 | 「1 Scope」の見出しから、「2 Normative references」の見出しの前まで | 1 |
| ISO、ISO/IEC/IEEE | -preview.md | 用語と定義 | 箇条 3 の見出しから、番号だけが表示された最初の項の前まで | 3、3.1、3.1.1 など |
| IEC | -webstore.md | 販売ページの概要 | 規格の表題の次の行から、「**BASE PUBLICATION**」の行の前まで。価格の行（CHF を含む行）は除く | catalog-abstract |
| IPC | -toc.txt の 2 ページ目から、最後の前のページまで | 目次 | 全ての項目。柱（各ページの上端か下端に印刷された規格の記号や表題）とページ番号と点線は除く | toc |
| IPC | -toc.txt の最後のページ（本文の 1 ページ目） | 適用範囲 | 箇条 1 の見出しから、箇条 2 の見出しかページの終わりまで | 1、1.1 など |
| IPC | -toc.txt の最後のページ | 用語と定義 | 箇条 1 のうち、「Definition of Terms」か「Terms and Definitions」の箇条と、その下位の箇条 | 1.4、1.4.1 など |

- 箇条の番号の見出しで区切り、1 箇条を 1 ユニットにする。用語と定義では、1 用語が 1 ユニットになる。箇条 3 と 3.1 の見出しと前書きも、それぞれ 1 ユニットにする。
- 原文にない種類のユニットは作らない。ISO 29845 は第 1 版で、まえがきに前の版からの変更点がない。IEC では、前の版からの変更点が販売ページの概要に含まれるので、概要と分けない。
- IPC の箇条 1 は「SCOPE」か「General」で、Purpose、Classification などの下位の箇条を含む。下位の箇条は、用語と定義の箇条とその下位の箇条を除いて、適用範囲の種類にする。
- 1,500 語を超えるユニットは、common.py の split_long で分ける。IPC の目次は、最上位の箇条の位置で分け、ID の後ろに `#01`、`#02` を付ける。

#### PDF から抜き出した文字の扱い

IPC の原文は、目次の PDF から PyMuPDF で抜き出した文字である。この文字は、次のように扱う。

- 次の文字を除く。
  - 制御文字
  - U+FFFD
  - 「!%>」
- 合字（ﬁ など）は 2 文字に分ける。ノーブレークスペース（U+00A0）、U+2000〜U+200A の空白、全角の空白（U+3000）、タブなどの空白は、半角の空白にする。
- J-STD-001J の目次では、点線が U+FFFD の並びになっている。目次の行では、U+FFFD の並びを点線として扱い、後のページ番号と共に除く。
- 柱とページ番号の行を除く。除く行は次のとおりである。
  - 版の記号（IPC-2221C など）
  - 年月
  - ページ番号
  - 著作権の行
  - 規格の表題
  - 「Table of Contents」
  - 「This Page Intentionally Left Blank」
- 目次の 1 項目は、項目の始まりの行から、点線とページ番号で終わる行までとする。項目の始まりは、次のどれかの行である。
  - 番号だけの行
  - 番号の後にタブか 2 個の空白が続く行
  - 「Figure」か「Table」で始まる行
- 表題の折り返しには、「3 oz.」のように数字で始まる行がある。そのため、数字で始まるだけの行は、項目の始まりにしない。
- 本文の箇条の見出しは、番号で始まる行のうち、次の三つを満たす行とする。
  - 番号の後が大文字で始まる。番号だけの行では、次の行が大文字で始まる。
  - 次のどれかに当たる。本文の中の参照（「see 1.3 Classification.」）を見出しにしないための条件である。
    - 前の行が、文の終わりの記号（「.」「:」「)」など）で終わる。
    - 前の行が、見出しの行である。
    - 見出しの行の中で、表題の後に 2 個の空白を置いて本文が続く。
  - 番号が、前の見出しの番号より大きい。同じ番号の行は、前の見出しの続きにする。
- 本文の行は、PDF の折り返しのまま残す。行末のハイフンもそのまま残す。

#### バッチの組み方

batch.py の make_batches で組む。1 バッチには、同じ規格の同じ種類のユニットだけを入れ、語数の合計を 4,000 語以内にする。用語と定義のユニットは用語集を作るサブエージェントが使うので、1 規格の用語と定義を全て 1 バッチに入れる。ただし、用語と定義の語数の和が 4,000 語を超える規格では、用語と定義を原文の順に 2 個以上のバッチに分ける。standards.py は、分けた規格を表示する。語数の和が 4,000 語以内なのに 2 個以上のバッチに分かれた規格があれば、standards.py はエラーを出して止まる。

#### 語数の確認の方法

- 原文の語数は、取り出した範囲（原文のファイルと種類の組）ごとに、取り出した行の語数を合計する。行頭の箇条の記号（-、•）は語に数えない。
- ユニット側は、ブロックの語数を範囲ごとに合計し、原文の語数と比べる。差が出た範囲を表示する。
- markdown の記号（見出しの #、箇条の -、エスケープの \）を除いた語数も、ブロックごとに原文と比べる。

### 機械の規格

standards.py は、18 本の後に、mechanical.py で機械の規格を分ける。出力のファイルは、18 本と同じく次の三つである。

- units.jsonl
- ユニットごとの .md
- batches.json

機械の規格のユニットとバッチは、18 本の後に追加する。18 本のユニットとバッチの ID は変わらない。

#### 読む原文

機械の規格の原文の形は、次の表のとおりである。

| 原文の形 | 規格 | ファイル |
|---|---|---|
| PDF の全文 | NASA-STD-7009B、FDA の 2016 年のガイダンス（ID は FDA-2013-D-1530）、FDA の 2023 年のガイダンス（ID は FDA-2021-D-0980）、CAx-IF（CAx Interoperability Forum）の推奨手順の 4 本（PMI 4.1、GVP 4.6、Polyline 2.3、Unicode String 1.0） | .txt |
| ISO のプレビュー | drawing/ と gps/ の ISO の 18 本 | -preview.md、-preview-1.md、-preview-2.md |
| ISO のカタログのページ | product-data/ の ISO 10303 の 3 本 | -catalog.md |
| 販売ページ | ASME の VVUQ 1、V&V 10、V&V 20、V&V 40、NAFEMS ESQMS:01 | -sales.md |
| 目次だけの PDF | ASME の V&V 20、VVUQ 10.2 | -toc.txt |

CAx-IF の推奨手順の 4 本は、次の内容を定める。

- PMI（Product and Manufacturing Information。3D モデルに付ける寸法、公差、注記）の表示と意味の書き方（PMI 4.1）
- 検証用のプロパティー（GVP。Geometric and Assembly Validation Properties）の書き方（GVP 4.6）
- PMI をポリラインで表示する書き方（Polyline 2.3）
- PMI を Unicode の文字列に直す書き方（Unicode String 1.0）

推奨手順の版と入手先は、[product-data の README](../../docs/sources/standards/mechanical/product-data/README.md) にある。

ISO 10303 の 3 本は、プレビューが「Content not found」を表示した。そのため、カタログのページにある Abstract の節を訳す。種類は「販売ページの概要」にする。ISO のファイルは、実行の度に drawing/、gps/、product-data/ から探す。後から取得したファイルも、次の実行で分ける。

次の原文は読まない。

| ファイル | 読まない理由 |
|---|---|
| caxif-2016-pmi-v404-ap242 | PMI の 4.0.4 版は、4.1 版が置き換えた古い版である |
| jsces- の 3 本 | 原文が日本語である。訳さず、訳語の根拠に使う |
| asme-2026-vvuq-portfolio-brochure | ASME が VVUQ（Verification, Validation, and Uncertainty Quantification）の規格の一覧を紹介した案内である |
| -list.md、-archive.md、-page.md | 規格の一覧と、版と公開日を確認したページである |

#### ユニットの決め方

種類には、18 本の種類に加えて、次の 4 個を使う。

| 種類 | units.jsonl の kind |
|---|---|
| 表紙 | cover |
| ドキュメントの履歴 | history |
| まえがき | foreword |
| 本文 | body |

PDF の全文は、次のように分ける。

- 前付けは、決まった見出しの行で区切り、それぞれ 1 ユニットにする。最初の見出しより前は表紙にする。見出しの行は、ドキュメントごとに mechanical.py の FULLTEXT に書いた。

  | ID | 種類 | 見出しの行 |
  |---|---|---|
  | cover | 表紙 | なし（ファイルの先頭から） |
  | history | ドキュメントの履歴 | DOCUMENT HISTORY LOG（NASA）、Document History（CAx-IF） |
  | foreword、preface | まえがき | FOREWORD（NASA）、Preface（FDA） |
  | toc | 目次 | TABLE OF CONTENTS、Table of Contents、Contents |

- 本文は、目次に載った見出しの行で区切り、1 見出しを 1 ユニットにする。目次の項目のうち、本文の最初の箇条（NASA の「1. SCOPE」など）から、図と表の一覧の前までを使う。本文の見出しは、目次の順に探す。番号のある見出しでは、見出しの後に同じ行で本文が続いてもよい。
- pdftotext の抜き出しで、目次から 2 個の見出しが落ちた。NASA の「1.3 Tailoring」と、Polyline の「3 Document Identification」である。この 2 個は、FULLTEXT の missing_toc_headings に書いて補う。
- 目次に載らない下位の見出し（PMI 4.1 の 9.4.1 など）と、番号の付いた段落は、ユニットの中に残す。1,500 語を超えるユニットは、まずこの位置で分け、次に段落の境目で分ける。
- ID は箇条の番号（4.2、E.3.1、B.1）である。付録は appendix-a、annex-b、appendix-i、appendix-1 の形にする。FDA の箇条はローマ数字で、その下の箇条は VI.A、VI.A.1 の形にする。番号のない見出しは、表題を英小文字とハイフンにする（introduction、glossary）。
- 用語と定義の種類にするユニットは、次のとおりである。
  - NASA-STD-7009B：3、3.1、3.2
  - FDA 2016：glossary
  - FDA 2023：IV
  - PMI 4.1：annex-b、その下の B.1 などの箇条
  - Polyline：annex-b、その下の B.1 などの箇条
  - Unicode String：3.6

ISO のプレビューから取り出す範囲は、ISO の 5 本と同じく、次の四つである。

- 目次
- まえがきの変更点
- 適用範囲
- 用語と定義

ただし、プレビューを写した .md の書き方が 5 本と違うので、次のように読む。

- 目次は、「## Table of Contents」の節の箇条である。
- 用語の項は、「**3.1.1**」の行から始まる。用語と定義は、番号だけの項（「3.1.16 – 3.1.110」）か、「> Only informative sections」の行の前で終える。
- まえがきの変更点は、「This second edition of ISO 286-1 cancels and replaces」の形の段落からも始める。

販売ページは、```text のブロックの中の行を読む。

- ASME の概要の終わりは、次のどれかで始まる行のうち、最初の行の前である。
  - 「Click here」
  - 「Table of Contents」
  - 「This standard has been placed on stabilized maintenance」
  - 「About ASME Digital Books」
- ASME の概要は、価格の行（「$60」など）か「Description」の行の直後から始まる。この 2 種類の行が、終わりより前に合わせて 2 回以上出るときは、最後に出た行の直後から始める。安定保守の文は、取得した HTML では表示されない（[simulation の README](../../docs/sources/standards/mechanical/simulation/README.md)）ので、概要に入れない。
- NAFEMS の概要は、規格の表題を書いた行より後で、「Contents」より前の行である。目次は、「Contents」の次の行から「Document Details」の前までで、ページ番号の行を除く。
- 小文字か句読点で始まる行は、リンクで行が折れたところなので、前の段落につなぐ。

目次だけの PDF は、「CONTENTS」の行から最後までを目次にする。

#### PDF から抜き出した全文の扱い

各ページの柱（上端か下端に繰り返し印刷された行）とページ番号の行は、ユニットから除く。除く行は次のとおりである。

| 原文 | 除く行 |
|---|---|
| NASA-STD-7009B | 各ページの上端の「NASA-STD-7009B」の行。表のページでは、この行がページの途中にある。このテキストには、ページ番号の行がない |
| FDA の 2 本 | 各ページの上端の「Contains Nonbinding Recommendations」の行と、本文の行の始まりにつながった同じ文。各ページで最後にあるページ番号の行 |
| CAx-IF の 4 本 | 各ページの上端の「CAx-IF Recommended Practices {題名} Version {版}, {日付}」の行。下端の著作権の行（「© CAx Interoperability Forum」「© CAx Implementor Forum」）、サイトのアドレスの行（「http://www.mbx-if.org/」「www.mbx-if.de – www.mbx-if.eu – www.mbx-if.org」など）、ページ番号の行 |
| ASME の目次だけの PDF | 各ページで最後にあるページ番号の行と、点線で終わる行に続くページ番号の行 |

ページ番号の行は、次のように決める。柱の行を除いた後で、ページの最後の行が数字かローマ数字だけなら、その行をページ番号として除く。ほかに、次のように扱う。

- 目次の点線と、その後のページ番号を除く。点線は「....」と「. . . .」の 2 通りである。
- 私用領域の箇条の記号 U+F0B7 と U+F0A7 は、「•」にする。ほかの私用領域の文字（矢印の U+F0E0 など）は、PDF と照らせるように残す。
- ゼロ幅の空白（U+200B）を除く。ほかの文字は、18 本と同じ clean() で正規化する。
- 1 行を 1 段落にし、「•」で始まる行は箇条にする。小文字で始まり、前の行が文の終わりの記号で終わらない行は、前の段落につなぐ。表のセルは、1 セル 1 段落のまま残る。

#### 語数の確認の方法

原文の語数は、18 本と同じく、取り出した範囲ごとに数える。PDF の全文で取り出す範囲は、全ての行から次のものを除いたものである。

- 柱とページ番号の行
- 目次の点線とページ番号

検査項目「原文を全て含む」の結果は、[WAISO の規格の和訳の手順](../../docs/waiso/translation.md)の「検査」の節にある。

2026-11-24 に分けた、規格ごとのユニットの数、語数、バッチの数は、[WAISO の規格の原文を分けた結果の一覧](../../docs/waiso/translation-unit-counts.md)にある。
