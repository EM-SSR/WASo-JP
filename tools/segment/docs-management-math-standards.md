# Docs、MG、Math の規格の原文の分け方

## 範囲

このドキュメントは、tools/segment/docs_mg_math.py が、Docs、MG、Math の 3 個のプロファイルの規格の原文をユニットに分割する方法を規定する。ユニットにする範囲と、検査と規則が根拠にする節の一覧は、[Docs、MG、Math の規格の原文の範囲](../../docs/waiso/translation-docs-management-math.md)にある。18 本、機械の規格、3 分野の規格の分け方は、[README](README.md) と [profile-standards.md](profile-standards.md) にある。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [translation-docs-management-math.md](../../docs/waiso/translation-docs-management-math.md) | ユニットにする範囲、根拠の節の一覧、ユニットにしない規格 |
| [profile-standards.md](profile-standards.md) | ISO の形と LAYOUTS の形の分け方 |
| [docs/md-ref/WAISO-JP/README.md](../../docs/md-ref/WAISO-JP/README.md) | 購入した本文のユニットの保存先 |
| [bootstrap-docs-management-math.md](../../docs/waiso-auth/profiles/bootstrap-docs-management-math.md) | 計画のフェーズ 1 と、合格基準 |

## ファイル

| ファイル | 役割 |
|---|---|
| docs_mg_math.py | 3 分野の規格を選び、原文の形ごとの分け方を呼ぶ。ISO の形の規格ごとの設定と、LAYOUTS を持つ |
| docs_mg_math_texts.py | PDF から抜き出した全文と購入した本文について、取り出す範囲を TextDoc に書く |
| text_spans.py | TextDoc の範囲を、全文の原文から取り出してユニットにする |
| md_ref_units.py | 購入した本文のユニットを、docs/md-ref/WAISO-JP/{群}/{規格}/ に書く |
| vocabulary_list.py | ISO/IEC/IEEE 24765 の用語の一覧 term-list.md を書く |
| check_unchanged.py | 切り分けの前と後で、既にあるユニットとバッチの ID と語数を比べる |
| check_docs_mg_math.py | 計画のフェーズ 1 の合格基準のうち、5 個を確認する |

## 対象の規格と原文の形

standards.py は、3 分野（デザイン、ソフトウェア、ニューラルウェア）の規格の後に、docs_mg_math.py を呼ぶ。対象は、standards.tsv の group の値の先頭が docs-、mg-、math- の 86 本である。日本語の JIS Z 8301 と、translation-docs-management-math.md の表の S1000D と JCGM 200 は、ユニットにしない。購入した ISO/IEC/IEEE 24765 の本文は、group の値が sw-vocabulary であるが、ここでユニットにする。

原文の形は、次の 4 種類である。

| 原文の形 | 規格 | 分け方 |
|---|---|---|
| ISO の試し読みの写し（-preview.md、-contents.md） | ISO、ISO/IEC、ISO/IEC/IEEE の規格と、IEC 31010、IEC 80000-13 | profiles.iso_units |
| そのほかの markdown の写し | DocBook 5.2、DITA 1.3、Diátaxis、IEC/IEEE 82079-1、MathML 3.0、DLMF | docs_mg_math.LAYOUTS の行で、profiles.layout_units が分割する |
| PDF から pdftotext で抜き出した全文（.txt） | 無料の 12 本（ECSS の 4 本、NASA の 3 本、GAO の 2 本、JCGM 100、OpenMath 2.0、ISO/IEC Directives Part 2）と、購入した 9 本 | docs_mg_math_texts.py の TextDoc の範囲を、text_spans.py が取り出す |
| pdftotext で抜き出した全文の行を、ページごとにテキストのブロックに写した markdown | Knuth 1989、Inglis 2015 | 同上。docs_mg_math.FULLTEXT_MARKDOWN の規格の markdown は、iso_units と layout_units で読まない |

ISO の形では、ISO のオープンデータの書誌（-catalog.md）を読まない。書誌の scope の欄は、試し読みの適用範囲を短くしたものである。IEC/IEEE 82079-1 だけは、IEC Webstore の販売ページを写した -catalog.md を、LAYOUTS で読む。

## ISO の形の規格ごとの設定

docs_mg_math.ISO_OPTIONS に、profiles.IsoOptions の値を書く。

| 規格 | 設定 |
|---|---|
| ISO 3534-1、ISO 3534-2 | 用語の規格なので、番号を先頭に持つ見出しの節（「1 General statistical terms」など）を、全て用語と定義にする |
| ISO/IEC Guide 99 | 上と同じ。項の番号の行は、前の版の番号を括弧で書いた形（「\*\*1.2 (1.1, Note 2)\*\*」）である |
| ISO 80000-2 | Introduction の節を本文のユニットにする。Alphabetical index の節は、記号の名前の索引なので読まない |

## LAYOUTS の形

LAYOUTS の書き方は、[profile-standards.md](profile-standards.md) の「LAYOUTS の形」と同じである。規格ごとの扱いは、次のとおりである。

- DocBook 5.2：docbook.rnc の写しは、RELAX NG のスキーマのコードなので読まない。仕様の表紙から目次の前までと、附属書 A〜E も読まない。
- DITA 1.3：表紙から目次の前まで、ページの間を移るリンク、ページの足の著作権の行、1.3 Normative references を読まない。
- Diátaxis：言語を選択するリンクを読まない。ページの頭の段落を、適用範囲の種類にする。
- IEC/IEEE 82079-1：概要の段落を、販売ページの概要の種類にする。
- MathML 3.0：表紙、勧告の状態の記載、A.2.1〜A.2.6 のスキーマのコードを読まない。Abstract を、適用範囲の種類にする。
- DLMF：Organization and Objective を適用範囲の種類に、Common Notations and Definitions を用語と定義の種類にする。Special Acknowledgment は謝辞なので読まない。

## 全文の範囲

TextDoc は、原文 1 本の分け方である。次の値を持つ。

- furniture：ページのどこにあっても除く柱の行の正規表現
- edges：ページの最初か最後の行にあるときだけ除く柱の行の正規表現
- column：2 段組みの原文で、右の段を開始する文字の位置
- spans：取り出す範囲（Span）の列

Span は、範囲の始まりの行と、範囲の後の最初の行を、正規表現で書く。each に合う行からも、ユニットを開始する。Span の table を真にすると、左の列に見出しの語を持つ 2 列の表の行を、見出しの語の行と右の列の文の行に並べ替える（text_spans.table_lines）。ISO/IEC 専門業務用指針 第 2 部の附属書 B の表 B.1 に使う。ユニットの ID は、箇条の番号である。番号のない節の ID は、表題を英小文字とハイフンにした名前である（best-practice-2、appendix-iv、table-23 など）。

柱の扱いは、次のとおりである。

- 購入した本文の各ページの頭にある使用許諾の行（購入した人の名前と注文の番号を含む）は、全て furniture で除く。check_docs_mg_math.py は、md-ref のユニットのファイルに使用許諾の行がないことを確認する。
- ISO/IEC 10967 の 3 本の柱は、箇条の番号、名前、ページ番号を列挙した行（「4.2 Definitions of terms  7」）である。この形は目次の項目と同じなので、edges で、ページの端の行に限って除く。ISO/IEC 40314 の柱（「12  Chapter 1. Introduction」）も同じである。
- ISO/IEC 14977 は 2 段組みで、文字は PDF の画像から読み取った文字である。column を 60 にする。fulltext.split_columns は、2 段組みのページだけを、左の段と右の段に分割する。2 段組みのページは、column より長い行のうち 4 分の 1 以上で、column の前に 4 個以上の空白が続くページである。使用許諾の行は、段を分割する前に除く。

ASD-STE100 の Part 1 の各節は、節の頭に規則の一覧を置き、その後に規則ごとの説明を置く。Span の each_from を 2 にして、一覧の行は節のユニット（section-1 など）に残し、説明の行から規則のユニット（rule-1.1 など）を開始する。

Knuth 1989 と Inglis 2015 の全文の markdown では、ページの見出し（「## PDF の 3 ページ」）と、テキストのブロックの記号の行（```text、```）を、furniture で除く（docs_mg_math_texts.MARKDOWN_PAGES）。TextDoc の path は、根拠の箇条を含む 1 個のファイルである。2 本のユニットは、既にあるバッチの ID を変えないように、ほかの群の購入した本文のユニットの後に出力する（docs_mg_math.SEGMENTED_LATER）。

試し読みの写しの、購入を求める OBP の表示（「Only informative sections of the standard are publicly available. To view the full standard you will need to purchase it.」など）は、どの節にあっても、ユニットに入れない（profiles.OBP_NOTICE）。

行頭の「- 」と「•」の箇条の記号は、原文の語数に数えない。前後が空白の「\」は、markdown の語数で除かれるので、ユニットの markdown では文字参照「&#92;」にする。

## 購入した本文のユニットの出力

standards.py は、購入した本文のユニットの行を、ほかのユニットと同じく units.jsonl に書く。ユニットの .md は、.work/units/waiso/ には書かず、md_ref_units.py が docs/md-ref/WAISO-JP/{群}/{規格}/ に書く。ファイル名は「{ユニットの ID}.en.md」で、ID の「#」は「-」にする。

規格のディレクトリーの直下の要素が 32 個を超えるときは、次のディレクトリーに分割する。

| ディレクトリー | ユニット |
|---|---|
| front-matter/ | 目次、まえがきの変更点、ASD-STE100 の General introduction |
| clause-N/ | 箇条 N。32 個を超えるときは、細分箇条ごとの clause-N-M/ に分割する |
| clause-N-entries-a-b/ | 細分箇条を持たない用語の項が並ぶ箇条で、項の番号が a から b のユニット。1 個のディレクトリーに、30 個の項を置く |
| annex-x/ | 附属書 X |
| section-N/ | ASD-STE100 の節 N と、その規則 |

各ディレクトリーの README.md の、印の行の間に、ユニットの一覧を書く。印の外の文は、修正しない。和訳したユニットの理由は、印の外に書く。群のディレクトリーの README.md にも、同じ形で規格の一覧を書く。

購入したテキストの .md は、Quarto の描画の対象になる。訳文の {ユニットの ID}.qmd と HTML の名前が重ならないように、拡張子を .en.md にした。

ISO/IEC/IEEE 24765 では、Docs の規則が根拠にする 11 個の項目だけをユニットにする。目次、適用範囲、ほかの項目のユニットは、試し読みの原文から作ったユニットにある。vocabulary_list.py は、箇条 3 の全ての項目の番号と用語を、term-list.md に書く。

購入した本文のユニットのバッチは、同じ規格の試し読みのユニットのバッチと分割する。24765 の試し読みのユニットのバッチの、ユニットと語数を変えないためである。

## 検査項目の確認の方法

切り分けの前の .work/units/waiso/units.jsonl と batches.json を、別のディレクトリーに写す。standards.py を実行した後に、リポジトリーのルートで次を実行する。

```
python tools/segment/check_docs_mg_math.py <写したディレクトリー>
```

check_docs_mg_math.py は、計画のフェーズ 1 の合格基準のうち、次の 5 個を確認する。

1. translation.md「検査」の「原文を全て含む」が、追加した全ての規格で成り立つ
2. translation-docs-management-math.md の根拠の節の表の、全てのユニットがある
3. 購入した本文の全てのユニットが、docs/md-ref/WAISO-JP/{群}/{規格}/ にある
4. 既にあるユニットとバッチの ID と語数が、切り分けの前と同じである
5. 3 本のドキュメントのログのパスが、bootstrap-docs-management-math-code.md の式に一致する

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-29 | 最初の版 |
| 2026-11-29 | Knuth 1989 と Inglis 2015 の全文の markdown をユニットにした。購入を求める OBP の表示を、全ての節で除くことにした |
