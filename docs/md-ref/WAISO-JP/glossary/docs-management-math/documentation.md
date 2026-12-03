# Docs の規則と検査の用語

## 範囲

このファイルは、[WAISO-JP の用語集](../../glossary.md)の一部である。対象は、ドキュメント（Docs）のプロファイルの規則と検査が日本語の語で書く概念の用語である。語のソースは、次の規格と資料のユニットである。ユニットは、用語と定義のユニットと、規則が根拠にする節のユニットである。

- ISO/IEC Directives Part 2、ISO 1087、ISO 10241-1、ISO 999、ISO 690、ISO 214、ISO 24495-1
- ISO/IEC/IEEE 24765
- ASD-STE100（Simplified Technical English。簡略化した技術英語の規格）
- Diátaxis

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [README.md](README.md) | 3 個の表に共通する決め方。語を選んだ条件、行の水準、訳語の選び方 |
| [rule-candidates.md](../../../../waiso-auth/documentation/rule-candidates.md) | Docs の規則の候補 WI-1〜WI-47 |
| [checks.md](../../../../waiso-auth/documentation/checks.md) | Docs の検査 |
| [software/documentation.md](../software/documentation.md)、[standard-structure.md](../standard-structure.md) | 同じ英語の、別の概念の行 |

## 英語の列の括弧

英語の列に括弧を付けた行は、次の 4 行である。4 行の英語は、ほかの規格の訳文で別の意味でも使う。そのため、括弧で概念を区別した。

- note（手順の注記）
- tutorial（Diátaxis のドキュメントの種類）
- reference（Diátaxis のドキュメントの種類）
- explanation（Diátaxis のドキュメントの種類）

次の 7 行の英語にも、括弧を付けた。括弧がないと、tools/check/terms.py が、既にある訳文に外れを出すからである。外れの数は、[README.md](README.md) の「英語の列の括弧」の節に書いた。

- characteristic（用語の作り方）
- concept（用語の作り方）
- unambiguous（ドキュメントの記述）
- index（ドキュメントの索引）
- creator（ドキュメントの作成者）
- abstract（ドキュメントの要約）
- reader（ドキュメントの読み手）

## ドキュメントの要素と用語の作り方

| 英語 | 訳語 | 種類 | 概念の番号 | 根拠 | 水準 | 注記 |
|---|---|---|---|---|---|---|
| mandatory element | 必須の要素 | 優先 | ISO/IEC Directives Part 2 3.2.3 | 新規。rule-candidates.md の「必須」に合わせた。 | 無料 | ドキュメントに必ずある要素を指す。Directives は、適用範囲を例に挙げる。 |
| conditional element | 条件付の要素 | 優先 | ISO/IEC Directives Part 2 3.2.4 | 新規。rule-candidates.md の「条件付」に合わせた。 | 無料 | ドキュメントの規定によって、あるかないかが決まる要素を指す。Directives は、記号と略語の箇条を例に挙げる。 |
| characteristic（用語の作り方） | 特性 | 優先 | ISO 1087 3.2.1 | 新規。 | 無料 | 対象の性質（property）を抽象化したものを指す。概念を記述するために使う。WI-44 の「区別する特性」は、この語である。 |
| concept（用語の作り方） | 概念 | 優先 | ISO 10241-1 3.2.1 | 新規。 | 無料 | 特性の一意の組合せで作る知識の単位を指す。10241-1 は、ISO 1087-1:2000 の 3.2.1 から引いている。 |
| unambiguous（ドキュメントの記述） | 曖昧でない | 優先 | ISO/IEC/IEEE 24765 3.4409 | 新規。 | 本文 | 記述が、一通りの解釈だけを許す語で書かれていることを指す。24765 は、必要なら定義を添えるとする。WI-16 は、この定義を「一通りにしか読めない語で書く」と書く。 |

## 索引、参考文献、要約、読み手

| 英語 | 訳語 | 種類 | 概念の番号 | 根拠 | 水準 | 注記 |
|---|---|---|---|---|---|---|
| index（ドキュメントの索引） | 索引 | 優先 | ISO 999 3.5 | 新規。 | 無料 | 項目を、ドキュメントの順序と違う順序（英字の順など）に並べたものを指す。ユーザーが、ドキュメントの中の情報を見付けるために使う。 |
| index entry | 索引の項目 | 優先 | ISO 999 3.6 | 新規。rule-candidates.md の WI-46 の「索引の各項目」に合わせた。 | 無料 | 索引の 1 個の記録を指す。見出しと、所在指示（locator）か相互参照（cross-reference）から成る。 |
| creator（ドキュメントの作成者） | 作成者 | 優先 | ISO 690 3.9 | 新規。 | 無料 | ドキュメントを作成、集積、維持した団体、家族、個人を指す。WI-43 の「作成者」は、この語である。 |
| abstract（ドキュメントの要約） | 要約 | 優先 | ISO 214 2 | 新規。 | 無料 | ドキュメントの内容を、解釈と批評を加えずに、短く正確に表したものを指す。ISO 214 は、要約を書いた人を区別しない。 |
| reader（ドキュメントの読み手） | 読み手 | 優先 | ISO 24495-1 3.2 | 新規。 | 無料 | ドキュメントの意図した読者の一人を指す。24495-1 は、ドキュメントを見る人、聞く人、触る人も含める。ユーザー向け情報の読者の集団は、[software/documentation.md](../software/documentation.md) の audience（対象読者）である。 |

## 文の書き方

次の表の語は、ASD-STE100 Issue 9 の、規則を述べた節から取った。ASD-STE100 は、この節のどの語も、用語と定義の節に挙げていない。規則の節の本文で使う語である。

| 英語 | 訳語 | 種類 | 概念の番号 | 根拠 | 水準 | 注記 |
|---|---|---|---|---|---|---|
| work step | 段 | 優先 | ASD-STE100 rule-5.1、rule-5.2 | 新規。rule-candidates.md の「手順の段」に合わせた。 | 本文 | 手順の中で、番号か英字で順序を示した 1 個の作業を指す。WI-24 は、1 個の段の文に指示を 1 個だけ書くことを求める。 |
| descriptive writing | 記述の文 | 優先 | ASD-STE100 rule-5.5、rule-6.3 | 新規。rule-candidates.md の WI-18 の語に合わせた。 | 本文 | 手順の文と区別する、情報を述べる文を指す。ASD-STE100 は、1 文の語の数の最大値を、手順の文で 20 語、記述の文で 25 語にする。 |
| safety instruction | 安全の指示 | 優先 | ASD-STE100 rule-5.1、rule-7.2、rule-7.3 | 新規。rule-candidates.md の WI-31 の語に合わせた。 | 本文 | 警告（warning）と注意（caution）を含む。ASD-STE100 の 7.1 は、危険の程度を、warning や caution などの語で示すことを求める。 |
| note（手順の注記） | 注記 | 優先 | ASD-STE100 rule-5.5 | 新規。[standard-structure.md](../standard-structure.md) の Note 1 to entry の訳語に合わせた。 | 本文 | 手順の中で、読み手を助ける情報だけを書く注記を指す。指示、要求、制限を書かない。 |

## ドキュメントの種類

Diátaxis の 4 種類のドキュメントの語である。Diátaxis は、4 種類が、それぞれ違う目的に応じると述べる。

| 英語 | 訳語 | 種類 | 概念の番号 | 根拠 | 水準 | 注記 |
|---|---|---|---|---|---|---|
| tutorial（Diátaxis のドキュメントの種類） | チュートリアル | 優先 | Diátaxis the-four-kinds-of-documentation | 新規。rule-candidates.md の WI-35 の語に合わせた。 | 無料 | [software/documentation.md](../software/documentation.md) の tutorial（操作説明情報）とは、定義のソースが違う。 |
| how-to guide | ハウツーガイド | 優先 | Diátaxis the-four-kinds-of-documentation | 新規。rule-candidates.md の WI-35 の語に合わせた。 | 無料 | |
| reference（Diátaxis のドキュメントの種類） | 参照 | 優先 | Diátaxis the-four-kinds-of-documentation | 新規。rule-candidates.md の WI-35 の語に合わせた。 | 無料 | 日本の技術者は「リファレンス」とも書く。 |
| explanation（Diátaxis のドキュメントの種類） | 説明 | 優先 | Diátaxis the-four-kinds-of-documentation | 新規。rule-candidates.md の WI-35 の語に合わせた。 | 無料 | |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-29 | 最初の版。用語集のバージョン 7 の案 |
