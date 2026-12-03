# 用語集のバージョン 6 の中身

このファイルは、[WAISO-JP の用語集](../glossary.md)の一部である。このファイルには、バージョン 6 の対象の語と変更点を書く。バージョン 5 までの中身は、[versions.md](versions.md) に書いた。versions.md は、Markdown のファイルの字数の上限（[docs/organize/rules.md](../../../organize/rules.md) の F-1。14,000 字）に近い。そのため、バージョン 6 の中身は、このファイルに分けた。

バージョン 6 は、人間の承認を待っている。バージョンを上げるのは、人間が承認する操作である。

## 対象の語

バージョン 6 では、次の 21 本の規格について、用語の項にある語を足す。どれも、用語と定義のユニット（.work/units/waiso/units.jsonl の kind が terms のユニット）のうち、OBP（ISO Online Browsing Platform）で取り直した項である。

- Design の 7 本：ISO/CIE 11664-1、ISO 9241-11、ISO 9241-125、ISO 9241-210、ISO 3864-1、ISO 3864-2、ISO/IEC 11581-10
- Software の 1 本：ISO/IEC/IEEE 29119-3
- Neuralware の 13 本：ISO/IEC 12792、ISO/IEC TS 4213、ISO/IEC TS 8200、ISO/IEC 24029-2、ISO/IEC 42001、ISO/IEC TR 24028、ISO/IEC TR 5469、ISO/IEC TR 17903、ISO/IEC TR 20226、ISO 21448、ISO/PAS 8800、ISO/IEC 5259-1、ISO/IEC 5259-2

この 21 本の「Read sample」の表示では、用語の項の一部が、番号だけで表示された。その項は、OBP で利用規約に同意した後の表示から写した。写した範囲は、次の 3 本の README の「番号だけが表示された用語」の節に書いた。

- [docs/sources/standards/design/README.md](../../../sources/standards/design/README.md)
- [docs/sources/standards/software/README.md](../../../sources/standards/software/README.md)
- [docs/sources/standards/neuralware/README.md](../../../sources/standards/neuralware/README.md)

範囲の中のユニットは 259 個ある。そのうち 6 個は、ISO 9241-11 の 3.2 と 3.3、ISO/PAS 8800 の 3.2〜3.5 の見出しで、用語の項でない。用語の項は 253 項である。

253 項の英語の語は、優先用語と許容用語を合わせて 273 個ある。用語集のバージョン 5 の英語の列と照らすと、184 個は、どの行の英語とも一致しなかった。照らすときは、大文字と小文字をそろえ、英語の列の括弧を除いた。

## 行の作り方

行の作り方は、[design/rules.md](design/rules.md)、[software/rules.md](software/rules.md)、[neuralware/rules.md](neuralware/rules.md) と同じにした。

- 既にある行と同じ概念の語は、行を足していない。既にある行の「概念の番号」の列に、規格の箇条を足した。定義が既にある行の規格と違うときは、注記にその定義を書いた。
- 同じ英語で概念が違う語は、英語に括弧を付けて、新しい行にした。
- 新しい行は、規格の分野と主題が合う、既にある表に足した。行の水準は、定義を読んだので、どれも「無料」にした。

## 変更点

バージョン 6 では、次の点を変える。訳語を変えた行はない。

- 新しい行を 160 行足す。表ごとの行の数は、この節の表に書いた。
- 既にある 82 行の「概念の番号」の列に、21 本の規格の箇条を足す。箇条を足した行は、その規格の表を置いたファイル（例えば trustworthiness.md）の冒頭の節に挙げた。
- design/ergonomics.md の user-interface element の行の英語の列に、ISO 9241-125 が許容用語にする user-interface object を足す。
- 同じ行の「概念の番号」の列から、ISO 9241-125 の 3.5 と 3.7 を除く。3.5 は field の行の、3.7 は group の行の概念である。
- 表のファイルを 4 本足し、4 本のファイルから表を移す。表のファイルは、32 本から 36 本になる。

表ごとの、足した行の数とバージョン 6 の行の数は、次のとおりである。

| ファイル | 足した行 | バージョン 6 の行の数 |
|---|---:|---:|
| [design/ergonomics.md](design/ergonomics.md) | 20 | 70 |
| [design/color-symbols.md](design/color-symbols.md) | 7 | 74 |
| [software/testing.md](software/testing.md) | 2 | 67 |
| [neuralware/trustworthiness.md](neuralware/trustworthiness.md) | 11 | 43 |
| [neuralware/ml.md](neuralware/ml.md) | 1 | 57 |
| [neuralware/applications.md](neuralware/applications.md) | 13 | 43 |
| [neuralware/data.md](neuralware/data.md) | 11 | 74 |
| [neuralware/evaluation.md](neuralware/evaluation.md) | 7 | 29 |
| [neuralware/controllability.md](neuralware/controllability.md) | 11 | 24 |
| [neuralware/management.md](neuralware/management.md) | 10 | 47 |
| [neuralware/safety.md](neuralware/safety.md) | 18 | 42 |
| [neuralware/automotive-ai.md](neuralware/automotive-ai.md) | 49 | 62 |

ファイルの構成は、次のとおり変える。

- [neuralware/concepts.md](neuralware/concepts.md) の ISO/IEC 22989 の 3.5、ISO/IEC TR 24028、ISO/IEC 12792 の表（32 行）を、[neuralware/trustworthiness.md](neuralware/trustworthiness.md) に移す。ISO/IEC TR 24028 の行を足すと、concepts.md が 14,000 字を超えるからである。信頼できる AI の用語は、一つのファイルにまとめた。concepts.md は、33 行になる。
- [neuralware/evaluation.md](neuralware/evaluation.md) の ISO/IEC TS 8200 の表（13 行）を、[neuralware/controllability.md](neuralware/controllability.md) に移す。1 本のファイルに一つの主題を書く規則（docs/organize/rules.md の G-1）に従い、性能と品質の評価の用語と、制御可能性の用語を分けた。
- [software/documentation.md](software/documentation.md) の ISO/IEC 20246 の表（20 行）を、[software/review.md](software/review.md) に移す。G-1 に従い、レビューの用語と、ユーザー向け情報の用語を分けた。
- [neuralware/safety.md](neuralware/safety.md) の ISO/PAS 8800 の 3.1 の表（13 行）を、[neuralware/automotive-ai.md](neuralware/automotive-ai.md) に移す。ISO/PAS 8800 の 3.1.15〜3.5.10 の行（49 行）を足すと、safety.md は 14,000 字を超えるからである。automotive-ai.md には、ISO/PAS 8800 の 62 行を置く。
- 移した行を指していたほかのファイルの参照は、移した先のファイルに直す。

## 訳語の照らし方

terms.py で、docs/md-ref/WAISO-JP の訳文を調べた。訳文は、.work/units/waiso にユニットがある規格の全て（57 本）である。バージョン 5 とバージョン 6 の用語集で、同じときの訳文を続けて調べ、外れの数を比べた。ほかのライターが同じときに訳文を書いている。そのため、次の表の外れの数は、比べたときの訳文で数えた値である。

2026-11-25 に調べた結果は、次のとおりである。訳文のファイルがない組はなかった。

| 用語集 | 外れの数 |
|---|---:|
| バージョン 5 | 935 |
| バージョン 6 | 935 |

バージョン 6 で増えた外れと、減った外れは、どちらもない。

バージョン 6 で足した行のうち、次の 28 行の英語に括弧を付けた。括弧の中は、概念を区別するための説明である。括弧を付けた理由は、それぞれの表のファイルの冒頭の節に書いた。

- 用語集のほかのファイルに、同じ英語の別の概念の行がある語（10 行）：label、list、human factors、integrity、value の 2 行、reliability、control、scenario、use case
- 括弧がないと、terms.py が既にある訳文に外れを出す語（18 行）：variations、translation、legibility、table、target audience、functionality、topology、computing、processing、pattern、information、visualization、monitoring、assurance、claim、element、item、on-board

18 行の語に括弧を付ける前は、外れが 155 件増えた。そのうち 83 件は item である。item の 53 件は、製品データの規格の訳文で、geometric_representation_item などのエンティティー名に当たった箇所である。
