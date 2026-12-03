# Docs、MG、Math の規格の原文の範囲

## 範囲

このドキュメントは、ドキュメント（Docs）、マネジメント（MG）、数学（Math）の 3 個のプロファイルの規格について、原文のユニットにする範囲を規定する。範囲は、次の 4 個の部分である。

- 目次
- 適用範囲
- 用語と定義
- 検査と規則が根拠にする節。一覧は、節「検査と規則が根拠にする節」にある

和訳の手順の全体は、[WAISO の規格の和訳の手順](translation.md)にある。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [translation.md](translation.md) | 和訳の手順、ユニットの ID、検査の項目 |
| [WAISO-Auth の決定](../waiso-auth/decisions.md) | 決定 48〜52、64〜66 の索引 |
| [Docs の検査](../waiso-auth/documentation/checks.md)、[Docs の規則の候補](../waiso-auth/documentation/rule-candidates.md) | Docs の検査と規則の候補 WI-1〜WI-47 |
| [MG の計画の式と検査](../waiso-auth/management/checks.md)、[MG の規則](../waiso-auth/management/rules.md) | MG の検査と規則 WR-1〜WR-41 |
| [Math の検査と規則の候補](../waiso-auth/math/checks.md) | Math の検査と規則の候補 WT-1〜WT-28 |
| [tools/segment/docs-management-math-standards.md](../../tools/segment/docs-management-math-standards.md) | 原文をユニットに分割するスクリプトの、分割の方法 |

## ユニットにする規格

tools/segment/docs_mg_math.py は、standards.tsv の group の値の先頭が docs-、mg-、math- である 86 本の規格のうち、83 本の原文を、節「範囲」の 4 個の部分のユニットに分割する。ただし、Knuth 1989 と Inglis 2015 では、規則が根拠にする箇条だけをユニットにする。2 本は、適用範囲と用語と定義の章を持たない報告書と論文である。残りの 3 本は、次の規格である。

- この節の後の表の S1000D
- この節の後の表の JCGM 200
- 原文が日本語の JIS Z 8301

docs_mg_math.py は、ISO/IEC/IEEE 24765 の購入した本文からも、ユニットを作る。24765 の group の値は sw-vocabulary である。24765 では、Docs の規則が根拠にする 11 個の項目だけをユニットにする。24765 の目次、適用範囲、ほかの項目のユニットは、試し読みの原文から既に作ってある。

ISO の試し読みの原文を持ち、前の版を置き換えた規格では、まえがきの変更点もユニットにする。この扱いは、[translation.md](translation.md) の 18 本の規格のうち、ISO の 5 本と同じである。適用範囲の章を持たない資料では、資料の目的と読者を述べた節のユニットの種類を、適用範囲にする。種類は、units.jsonl の kind の値で、適用範囲は scope である。例えば、GAO の 2 本では Preface を、NASA の NPR と NID では P.2 Applicability を、適用範囲にする。

和訳は、既定では作らない（決定 64）。和訳するのは、原文のユニットで規則か検査を書けないと判定し、理由を記録したユニットだけである。理由は、規格のディレクトリーの README.md に、ユニットごとに書く。

決定 52 で購入した本文のユニットは、docs/md-ref/WAISO-JP/{群}/{規格}/ に置く（決定 64）。原文は、.work/waiso-auth/purchased/text/ のテキストである。PDF は、.work/waiso-auth/purchased/ の外に複製しない。無料の原文のユニットは、ほかの規格と同じく .work/units/waiso/ に置く。

次の 2 本の規格は、ユニットにしない。

| 規格 | 理由 |
|---|---|
| S1000D | 本文は、ユーザーが利用条件に同意して取得する（決定 65）。docs/sources/standards/documentation/formats/ の写しは、配布の条件と Issue の一覧を載せた配布のページである |
| JCGM 200 | 原文は英語と仏語の 2 段組みで、表の行の位置が段ごとにずれる。同じ語彙の英語の原文は、ISO/IEC Guide 99 の試し読みにある |

JIS Z 8301 は、原文が日本語なので訳さない。この原文は、用語集 $T$ の訳語の根拠に使う。

## 検査と規則が根拠にする節

次の表は、3 個のプロファイルの検査と規則が根拠にする節を、規格ごとに列挙したものである。出典は、節「参照するドキュメント」の表の次の 5 本のファイルである。

- Docs の検査
- Docs の規則の候補
- MG の計画の式と検査
- MG の規則
- Math の検査と規則の候補

規則と検査の列には、規則の ID（WI-1 など）と、検査の名前（docs-numbering など）を書いた。ID の頭の WI、WR、WT は、Docs、MG、Math の規則の群の記号である。検査の名前は、checks.md の検査の名前である。ユニットの列は、節を含むユニットの ID である。tools/segment/check_docs_mg_math.py は、この列の全ての ID のユニットが units.jsonl にあることを確認する。

| 規格 | 節 | 規則と検査 | 水準 | ユニット |
|---|---|---|---|---|
| ISO/IEC Directives Part 2 | 4 | WT-27 | 本文 | 4 |
| ISO/IEC Directives Part 2 | 5.6 | WT-2、WT-27 | 本文 | 5.6 |
| ISO/IEC Directives Part 2 | 6.4（表 2） | WI-1、WI-2 | 本文 | 6.4 |
| ISO/IEC Directives Part 2 | 9.3 | WT-6 | 本文 | 9.3 |
| ISO/IEC Directives Part 2 | 22.3.2 | WI-3、WI-4、docs-numbering | 本文 | 22.3.2 |
| ISO/IEC Directives Part 2 | 22.3.3 | WI-5、docs-numbering | 本文 | 22.3.3 |
| ISO/IEC Directives Part 2 | 27.5 | WT-1、WT-2、WT-4、WT-5、WT-26 | 本文 | 27.5 |
| ISO/IEC Directives Part 2 | 附属書 B の対数の書き方 | WT-3、math-symbols、math-log | 本文 | annex-b |
| ISO/IEC/IEEE 24765 | 3.686 | WI-14 | 本文 | 3.686 |
| ISO/IEC/IEEE 24765 | 3.798 | WI-15 | 本文 | 3.798 |
| ISO/IEC/IEEE 24765 | 3.1123 | WI-11 | 本文 | 3.1123 |
| ISO/IEC/IEEE 24765 | 3.1909 | WI-13、docs-link | 本文 | 3.1909 |
| ISO/IEC/IEEE 24765 | 3.2913 | WI-6 | 本文 | 3.2913 |
| ISO/IEC/IEEE 24765 | 3.2958 | WI-9、WI-10 | 本文 | 3.2958 |
| ISO/IEC/IEEE 24765 | 3.3035 | WI-7 | 本文 | 3.3035 |
| ISO/IEC/IEEE 24765 | 3.3412 | WI-8 | 本文 | 3.3412 |
| ISO/IEC/IEEE 24765 | 3.4168、3.4169 | WI-12、docs-placeholder | 本文 | 3.4168、3.4169 |
| ISO/IEC/IEEE 24765 | 3.4409 | WI-16 | 本文 | 3.4409 |
| ISO/IEC/IEEE 15289 | 3.1.7 | WI-14 | 本文 | 3.1.7 |
| ASD-STE100 | 1.10、1.11 | WI-33、WI-34、docs-terms | 本文 | rule-1.10、rule-1.11 |
| ASD-STE100 | 2.1 | WI-17、docs-sentence | 本文 | rule-2.1 |
| ASD-STE100 | 3.6 | WI-18 | 本文 | rule-3.6 |
| ASD-STE100 | 4.1〜4.4 | WI-19〜WI-22 | 本文 | rule-4.1、rule-4.2、rule-4.3、rule-4.4 |
| ASD-STE100 | 5.1〜5.5 | WI-23〜WI-27 | 本文 | rule-5.1、rule-5.2、rule-5.3、rule-5.4、rule-5.5 |
| ASD-STE100 | 6.1、6.3、6.5、6.6 | WI-23、WI-28〜WI-30、docs-paragraph | 本文 | rule-6.1、rule-6.3、rule-6.5、rule-6.6 |
| ASD-STE100 | 7.1〜7.3 | WI-31 | 本文 | rule-7.1、rule-7.2、rule-7.3 |
| ASD-STE100 | 8.1、8.5〜8.7 | WI-32、docs-sentence | 本文 | rule-8.1、rule-8.5、rule-8.6、rule-8.7 |
| ASD-STE100 | 9.4 | WI-33、docs-terms | 本文 | rule-9.4 |
| Diátaxis | The four kinds of documentation | WI-35 | 本文 | the-four-kinds-of-documentation |
| GAO-16-89G | 最良の実践 2 | WR-2、WR-3、mg-logic | 本文 | best-practice-2 |
| GAO-16-89G | 最良の実践 5 | WR-9、mg-vertical-trace | 本文 | best-practice-5 |
| GAO-16-89G | 最良の実践 7 | WR-5〜WR-7、mg-float | 本文 | best-practice-7 |
| GAO-16-89G | 附属書 IV | WR-1、mg-acyclic | 本文 | appendix-iv |
| GAO-16-89G | 附属書 VI の表 11 | WR-4、WR-8 | 本文 | appendix-vi |
| GAO-20-195G | 表 23 と p. 258 | WR-11〜WR-13、mg-evm | 本文 | table-23 |
| NPR 7120.5F | 2.4.3.1 | mg-jcl（コストと日程の同時信頼水準 JCL の検査）の、JCL の定義 | 本文 | 2.4.3.1 |
| NPR 7120.5F | 2.4.4.2〜2.4.4.4 | WR-14、WR-19 | 本文 | 2.4.4.2、2.4.4.3、2.4.4.4 |
| NID 7120.148 | 2.4.3.1、2.4.4.2〜2.4.4.4 | NPR 7120.5F の同じ箇条（決定 66） | 本文 | 2.4.3.1、2.4.4.2、2.4.4.3、2.4.4.4 |
| ECSS-M-ST-10C Rev.1 | 附属書 A.2.1 | WR-23 | 本文 | A.2.1 |
| ECSS-M-ST-10C Rev.1 | 附属書 C.2.1 | WR-10、WR-24、mg-wbs-cover | 本文 | C.2.1 |
| ECSS-M-ST-10C Rev.1 | 附属書 D.2.1 | WR-25、WR-28 | 本文 | D.2.1 |
| ECSS-M-ST-10C Rev.1 | 附属書 H | WR-16、mg-split | 本文 | annex-h |
| ECSS-M-ST-10-01C | 5.6 | WR-17、mg-gate | 本文 | 5.6 |
| ECSS-M-ST-60C | 5.2 | WR-29 | 本文 | 5.2 |
| ECSS-M-ST-60C | 附属書 B.2.1、C.2.1 | WR-26、WR-27 | 本文 | B.2.1、C.2.1 |
| ECSS-M-ST-60C | 附属書 G | WR-33 | 知識 | annex-g |
| ECSS-M-ST-80C | 5.2.1 の図 5-5、図 5-6 | WR-15、mg-risk-index | 本文 | 5.2.1 |
| ECSS-M-ST-80C | 附属書 B、C | WR-34、WR-35 | 知識 | annex-b、annex-c |
| ISO/IEC/IEEE 24748-1 | 4.3.2 の表 1 | WR-18、mg-gate | 本文 | 4.3.2 |
| ISO/IEC/IEEE 24748-1 | 5.1 | WR-20〜WR-22 | 本文 | 5.1 |
| ISO/IEC/IEEE 24748-1 | A.9.3 | MG の checks.md の節「計画」 | 本文 | A.9.3 |
| JCGM 100 | 5.1.2 | WT-13、math-uncertainty | 本文 | 5.1.2 |
| JCGM 100 | 7.2.6 | WT-11、WT-12、math-uncertainty | 本文 | 7.2.6 |
| ISO/IEC 10967-1 | 5.2 の注記 2、5.2.1〜5.2.4 | WT-14、WT-17、math-recompute | 本文 | 5.2、5.2.1、5.2.2、5.2.3、5.2.4 |
| ISO/IEC 10967-1 | A.6 | WT-14 | 本文 | A.6 |
| ISO/IEC 10967-2 | 5.3.1 | WT-15 | 本文 | 5.3.1 |
| ISO/IEC 10967-2 | 5.3.6 | math-recompute の $\kappa_{\mathrm{op}}$ | 本文 | 5.3.6 |
| ISO/IEC 10967-2 | A.1 | WT-15 | 本文 | A.1 |
| ISO/IEC 10967-3 | 5.2.1 | WT-16 | 本文 | 5.2.1 |
| ISO/IEC 10967-3 | 附属書 A | WT-16 | 本文 | annex-a |
| ISO/IEC 13568 | 5.2.1、5.2.5 と図 1 | WT-18、math-z | 本文 | 5.2.1、5.2.2、5.2.5 |
| ISO/IEC 13568 | 6.1 と、訂正票 Cor.1（Technical Corrigendum 1）の 6.1 | WT-19 | 本文 | 6.1、cor1-6.1 |
| ISO/IEC 14977 | 4.2〜4.21 | WT-20、WT-21、math-ebnf | 本文 | 4.2、4.3、4.4、4.5、4.6、4.7、4.8、4.9、4.10、4.11、4.12、4.13、4.14、4.15、4.16、4.17、4.18、4.19、4.20、4.21 |
| ISO/IEC 14977 | 7.8 | WT-22 | 本文 | 7.8 |
| ISO/IEC 14977 | 8.1 | WT-20 | 本文 | 8.1 |
| ISO/IEC 40314 | 2.3.1、2.3.2 | WT-24、WT-25、math-mathml | 本文 | 2.3.1、2.3.2 |
| ISO/IEC 40314 | A.1 | WT-23 | 本文 | A.1 |
| ISO/IEC 40314 | A.2 | WT-24 | 本文 | A.2 |
| Knuth 1989 | §1 の点 1〜3 | WT-8〜WT-10 | 本文 | 1 |
| Inglis 2015 | 5.2 | WT-28 | 本文 | 5.2 |

ISO/IEC 13568 の図 1 は、5.2.2 のユニットにある。ISO/IEC 40314 の A.2.1〜A.2.6 は、RELAX NG のスキーマのコードである。検査 math-mathml はスキーマのファイル mathml3.rng を読むので、この 6 個の節はユニットにしない。

## ユニットにできなかった節

次の表の節は、手元の原文に含まれないので、ユニットにできなかった。

| 規格 | 節 | 規則と検査 | 水準 |
|---|---|---|---|
| ISO 7200 | 5.1.8、5.3.8 | WI-36、WI-37、docs-language、docs-status | 無料 |
| ISO/IEC/IEEE 15289 | 7.2〜7.8 | WI-40 | 知識 |
| ISO/IEC/IEEE 24748-4 | 6.3.1〜6.3.11 | WR-30 | 無料 |
| ISO/IEC/IEEE 16326 | 7.2〜7.10 | WR-31 | 無料 |
| ISO/IEC/IEEE 29148 | 附属書 B.2 | WR-32 | 無料 |
| ISO 55001 | 4.5、6.2.1、10.3 | WR-36〜WR-38 | 知識 |
| ECSS-E-ST-40C Rev.1 | 附属書 S.1 | MG の rules.md のテーラリングの定義 | 本文 |

表の ECSS-E-ST-40C Rev.1 の写しは、附属書 S を目次の項目だけに含む。表のほかの 6 本では、試し読みの原文が、節を表示しない。

表の 7 本のうち、ISO/IEC/IEEE 24748-4 と ISO 55001 は、3 個のプロファイルのために追加した規格である。ほかの 5 本は、3 個のプロファイルより前に standards.tsv に追加した規格で、原文は試し読みと無料の写しだけである。5 本は、次の規格である。

- ISO 7200
- ISO/IEC/IEEE 15289
- ISO/IEC/IEEE 16326
- ISO/IEC/IEEE 29148
- ECSS-E-ST-40C Rev.1

表のどの規格も、本文を入手したときに、表の節をユニットにする。

## 規格の全体を根拠にする規則

水準が知識の規則には、箇条を挙げずに規格の全体を根拠にする規則がある。その規格は、次の 15 本である。これらの規格では、目次、適用範囲、用語と定義をユニットにする。

- ISO 24495-1、IEC/IEEE 82079-1、ISO/IEC/IEEE 26513（Docs）
- ISO 690、ISO 704、ISO 1087、ISO 214、ISO 7144、ISO 999、ISO 10241-1、ISO 2145（Docs）
- ISO 21503、ISO 21504、ISO 56001（MG）
- ISO 80000-2（Math）

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-29 | 最初の版 |
| 2026-11-29 | 規格の数を 86 本と 83 本にした。Knuth 1989 と Inglis 2015 の根拠の箇条を、根拠の節の表に追加した。禁止の語を規定の語にした |
