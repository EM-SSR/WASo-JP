# Docs、MG、Math の用語の表

## 範囲

このディレクトリーには、WAISO-JP の用語集の表のうち、3 個のプロファイルの規格の用語の表を置く。3 個のプロファイルは、ドキュメント（Docs）、マネジメント（MG）、数学（Math）である。このファイルには、表のファイルの一覧と、3 個の表に共通する決め方を書く。用語集の全体の決め方は、[glossary.md](../../glossary.md) に書いた。表は、用語集のバージョン 7 の案で追加した。バージョン 7 は、人間の承認を待っている。

| ファイル | 内容 | 行の数 |
|---|---|---:|
| [documentation.md](documentation.md) | Docs の規則と検査が使う用語 | 18 |
| [management.md](management.md) | MG の規則と検査が使う用語 | 34 |
| [math.md](math.md) | Math の規則と検査が使う用語 | 15 |

表は、glossary/ の直下でなく、このディレクトリーに置いた。Software と Neuralware の表と同じく、glossary/ の直下の要素の数を、[docs/organize/rules.md](../../../../organize/rules.md) の D-2 の最大値（32 個）以下に保つためである。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [glossary.md](../../glossary.md) | 訳語の選び方、列の意味、バージョンの表 |
| [version-7.md](../version-7.md) | バージョン 7 の案の対象の語と変更点 |
| [Docs、MG、Math の規格の原文の範囲](../../../../waiso/translation-docs-management-math.md) | 原文のユニットにする範囲と、規則と検査が根拠にする節 |
| [WAISO-Auth の決定](../../../../waiso-auth/decisions.md) | 決定 49〜52、60、66 |

## 語を選んだ条件

語のソースは、.work/units/waiso/units.jsonl の、次のユニットである。

- standards.tsv の group の値が docs-、mg-、math- で始まる規格のうち、ユニットにした 81 本の規格にある、用語と定義のユニット（kind が terms のユニット）。1,002 個ある
- ISO/IEC/IEEE 24765 の購入した本文のユニット 11 個
- [Docs、MG、Math の規格の原文の範囲](../../../../waiso/translation-docs-management-math.md)の「検査と規則が根拠にする節」の表のユニット

WAISO-Auth の決定 60 は、ISO の英語の用語を英語のまま書くことを基本にした。そのため、ユニットの用語の全てを行にはしなかった。行にしたのは、次の 3 個の条件を全て満たす語である。

1. 規則か検査を定めた次のファイルが、その語の概念を日本語の語で書いている。又は、その語の項が、日本語で書いた規則の根拠の箇条である。
   - Docs：[checks.md](../../../../waiso-auth/documentation/checks.md)、[rule-candidates.md](../../../../waiso-auth/documentation/rule-candidates.md)、[formalization.md](../../../../waiso-auth/documentation/formalization.md)
   - MG：[checks.md](../../../../waiso-auth/management/checks.md)、[rules.md](../../../../waiso-auth/management/rules.md)、[formalization.md](../../../../waiso-auth/management/formalization.md)
   - Math：[checks.md](../../../../waiso-auth/math/checks.md)、[formalization.md](../../../../waiso-auth/math/formalization.md)
2. 規則と検査のファイルが、その語を英語か略語だけで書いていない。例えば、次の語は、英語のまま書くので行にしなかった。
   - TBD（to be determined）
   - TBR（to be resolved）
   - RID（Review Item Discrepancy）
   - merror（MathML の誤りを示す要素の名前）
   - NFC（Unicode の正規化形式 C）
3. 用語集のほかのファイルに、同じ英語の行がない。同じ英語で概念が違う語は、英語に括弧を付けて行にした。

条件 3 で除いた語は、次のとおりである。既にある行は変えていない。

- 24765 の complete、consistent、description、include、plan、report：[information-items.md](../information-items.md) に 15289 の行がある
- 24765 の policy と procedure：[neuralware/management.md](../neuralware/management.md) と [software/documentation.md](../software/documentation.md) に行がある
- risk、baseline、tailoring、uncertainty、standard uncertainty、quantity、quantity value、stage、technical debt、project、portfolio、resource、audience、danger、caution、warning：既にある表に行がある

## 英語の列の括弧

tools/check/terms.py は、括弧を付けた英語の行だけを持つ語を、訳文で調べない。3 個の表の 67 行のうち、47 行の英語に括弧を付けた。理由は、次の二つである。

- 用語集のほかのファイルに同じ英語の別の概念の行があるか、ほかの規格の訳文で英語を別の意味でも使う（8 行）
- 括弧がないと、terms.py が、既にある訳文に外れを出す（39 行）

括弧を付けた行は、各表の冒頭の節に挙げた。

terms.py で、.work/units/waiso の原文と docs/md-ref/WAISO-JP の訳文を、2026-11-29 に調べた。ほかのライターが同じときに訳文を書いている。そのため、次の表の外れの数は、調べたときの訳文で数えた値である。

| 用語集 | 外れの数 |
|---|---:|
| バージョン 7 の案の前 | 15,924 |
| バージョン 7 の案で、外れを出す 39 行に括弧を付ける前 | 16,590 |
| バージョン 7 の案 | 15,930 |

外れの記録は、訳文のファイル、英語、訳語の欄の組で比べた。バージョン 7 の案の前と比べた差は、次のとおりである。

- 新しく出た外れは 75 件である。そのうち 67 件は operation の外れで、残りの 8 件は、括弧を付けていない次の 8 行の外れ 1 件ずつである。
  - MG の行：vertical traceability、date constraint、planned value、cost performance index、schedule performance index
  - Docs の行：index entry、mandatory element、conditional element
- 出なくなった外れは 69 件である。そのうち 67 件は operation の外れである。残りの 2 件の理由は、確認していない。

operation の 67 件は、バージョン 7 の案の前と同じ箇所の外れである。バージョン 7 の案で、operation に、訳語が「演算」の行を追加した。そのため、外れの記録では、訳語の欄が「運用、操作」から「運用、操作、演算」に変わった。

## 行の水準と種類

水準の列には、定義を読んだ原文で、次の値を書いた。

- 本文：決定 52 で購入した本文で、定義を読んだ
- 無料：無料の試し読みか、全文が無料の資料で、定義を読んだ
- 知識：定義を読んでいない

GAO-16-89G と GAO-20-195G の用語集は 2 段組みである。写しの .txt では、用語と定義の行の位置がずれている。そのため、用語の名前だけを写しから取り、定義は読んでいない。GAO の用語集だけにある語の行は、水準を「知識」にした。

用語の項で 2 番目以降に挙がった許容用語は、優先用語と同じ訳語で訳す。そのため、許容用語の行は分けず、優先用語の行の英語の列に「、」で並べた。3 個の表の種類の列は、全て「優先」である。

## 訳語の選び方

訳語は、glossary.md の「訳語の選び方」の順で選んだ。次の 4 本の規格には、対応する JIS か TS（標準仕様書）がある。この対応は、本文で確認していない知識である。

- ISO 21500：JIS Q 21500
- ISO 31000：JIS Q 31000
- ISO/IEC Guide 98-3：TS Z 0033
- ISO/IEC Guide 99：TS Z 0032

このディレクトリーの 3 本の表を書いたライターは、上の 4 本の規格に対応する JIS と TS の本文を読んでいない。そのため、根拠の列は全て「新規」にした。規則と検査のファイルが既に使っている語は、その語を訳語にした。ファイルの語と分野の標準の語が違うときは、注記に書いた。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-29 | 最初の版。用語集のバージョン 7 の案 |
