# 規定の種類と文末の形の対応表（V）の版 3 の案

版 3 の案（2026-11-29）。版 3 の案は、人間の承認を待っている。[translation.md](../../../waiso/translation.md) の「作業の順序」の 4 により、固定した版を上げるのは、人間が承認する操作である。そのため、承認されるまで、和訳のライターは、[forms.md](../forms.md) の対応表の行だけを使う。

## 範囲

このファイルは、対応表 V の版 3 で追加する行の案を示す。追加する行は、ドキュメント（Docs）、マネジメント（MG）、数学（Math）の 3 個のプロファイルが使う規格について、原文のユニットに出た形のうち、版 2 の表にない 21 個の形の 22 行である。may not は、禁止と起こり得ることの 2 行に分けた。この案は、計画のフェーズ 1 で、2 体目のライターが対応表に形を追加する作業の成果物である（[bootstrap-docs-management-math.md](../../../waiso-auth/profiles/bootstrap-docs-management-math.md)）。版 2 の表の既にある行は変えない。

人間が承認した後に、ライターが、この案の行を forms.md の対応表の最後に移し、forms.md の版を 3 にする。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [forms.md](../forms.md) | 対応表 V。対応表の行は、人間が承認した版 2 の行である。表の読み方、要求の文の検査に渡す値、訳すときの注意もある |
| [tools/segment/modal_forms.py](../../../../tools/segment/modal_forms.py) | 原文のユニットから、規定の表現の形を集めて数えるスクリプト |
| [translation-docs-management-math.md](../../../waiso/translation-docs-management-math.md) | Docs、MG、Math の規格の原文の範囲 |
| [docs/sources/standards/document-structure/iso-iec-2021-directives-part2-cta.txt](../../../../docs/sources/standards/document-structure/iso-iec-2021-directives-part2-cta.txt) | ISO/IEC Directives Part 2:2021 の写し。箇条 7 に規定の表現の形の表がある |
| [docs/sources/standards/document-structure/jsa-2019-jis-z-8301-preview.txt](../../../../docs/sources/standards/document-structure/jsa-2019-jis-z-8301-preview.txt) | JIS Z 8301:2019 のプレビュー。附属書 H の題名は目次にある |

## 形の集め方

リポジトリーのルートで「python tools/segment/modal_forms.py」を実行すると、スクリプトは、形ごとの出現の数とユニットの数を表で出す。形ごとのユニットの ID は、.work/units/waiso/modal-forms.json に書く。スクリプトが読むユニットは、.work/units/waiso/units.jsonl の 1,412 個のユニットで、次のどちらかに該当する。

- 規格の standards.tsv の group の値が、docs-、mg-、math- で始まる。このユニットは 1,401 個である。
- 原文が、決定 52 で購入した本文である。ISO/IEC/IEEE 24765 の 11 個のユニットは、group が sw-vocabulary なので、こちらで選ぶ。

購入した本文から作ったユニットでは、原文が、docs/md-ref/WAISO-JP/{群}/{規格}/ の {ユニットの ID}.en.md と同じ文である。

スクリプトは、形を決めた順に探し、前の形に一致した箇所を後の形で探さない。例えば、shall not に一致した箇所は、shall として数えない。Directives Part 2 の 7.1 は、表 3〜表 7 に単数の形だけを示す。そのため、複数の形（are to など）は、単数の形の行に数える。

## 行の決め方

- 行の規定の種類は、次の三つの根拠のどれかで決めた。
  - 資料の定め：資料が自分の文で語の意味を定めたときは、その定めに従う。DITA 1.3 の 1.2 は、IETF の RFC 2119（要求の水準を示すキーワード。Key words for use in RFCs to Indicate Requirement Levels）の語（MUST、REQUIRED、SHOULD、RECOMMENDED、MAY、OPTIONAL など）の意味を定める。NASA の手続の要求（NASA Procedural Requirements、NPR）と暫定の指令（NASA Interim Directive、NID）の P.2 は、may と can を許しを表す語とし、will を期待される結果を表す語とする。
  - Directives の箇条 7：箇条 7 がその形の扱いを書いたときは、その扱いに従う。例えば、7.4 は、許容の may の代わりに might を使わないとする。
  - 近い形の行：上の二つがないときは、肯定と否定、能動と受け身、主語の形のどれかだけが違う既にある行と同じ種類にする。例えば、is not required は、it is not required that と同じ許容にする。
- 日本語の文末の形は、同じ規定の種類の既にある行の形を基本にした。次の 5 個の形は、既にある行にない。括弧の中は、その形を使う文である。
  - …より望ましい（二つを比べる文）
  - …でもよい（値や方法を許す文）
  - …は必要でない（名詞が主語の文）
  - …は推奨しない（名詞が主語の文）
  - …ないことがある（起こり得ないことを述べる文）
- will（NASA の NPR と NID）の行の規定の種類「規定でない文」も、既にある行にない種類である。
- ライターは、JIS Z 8301 の附属書 H の本文を読んでいない。ライターが確認したのは、プレビューの目次にある附属書 H の題名（文章の書き方並びに用字、用語、記述符号及び数字）だけである。追加する行の日本語の形は、既にある行と同じく常体にした。附属書 H の本文に従って決めた形はない。
- 行の水準は、規定の種類の根拠の水準と、日本語の形の根拠の水準のうち、低い水準にする。資料の定めで種類を決め、日本語の形が JSA の資料にある行は「無料」にする。ほかの行は「知識」にする。根拠に「（この形の訳し方は資料にない。）」と書いた行では、日本語の形は JSA の資料にある。ただし、その英語の形をその日本語の形で訳すことは、資料にない。
- 英語の形の後の括弧（RFC 2119 を引く資料、NASA の NPR と NID）は、その行を使う資料を限る。ほかの資料の同じ形は、括弧のない行で訳す。
- 根拠の「出たユニット」は、形が出たユニットを、規格の ID とユニットの ID で書く。全てのユニットは、節「形が出たユニット」にある。

## 追加する行

| 規定の種類 | 英語の形 | 日本語の文末の形 | 使い方 | 根拠 | 水準 |
|---|---|---|---|---|---|
| 要求 | must（RFC 2119 を引く資料） | …しなければならない、…でなければならない、…とする | 資料が RFC 2119 の語として must の意味を定めるときに使う。shall と同じに選ぶ。外部の制約の must の行と違い、「とされている」を付けない。大文字の MUST も同じである | DITA 1.3 1.2（MUST は SHALL と同じ絶対の要求）、Directives 7.2 表 3、JIS Z 8301 7（JSA 手引 表 1 の 16）。出たユニット：DITA 1.3 1.2 | 無料 |
| 要求 | must not | …してはならない、…であってはならない | shall not と同じに選ぶ。RFC 2119 を引く資料の must not は、禁止である。ISO と IEC の規格で、規格の外で決まる制約の否定を表す文は、外部の制約の must の行に合わせて「…してはならないとされている」で終える | DITA 1.3 1.2（MUST NOT は SHALL NOT と同じ）、Directives 7.6 表 7（日本語の形は資料にない。）。出たユニット：DITA 1.3 1.2 など 7 個 | 知識 |
| 要求 | REQUIRED（RFC 2119 を引く資料） | …しなければならない、…でなければならない、…とする | must（RFC 2119 を引く資料）と同じに選ぶ。項目が REQUIRED であると述べる文は、「…でなければならない」か「…とする」で終える | DITA 1.3 1.2（REQUIRED は MUST と同じ）、JIS Z 8301 7（JSA 手引 表 1 の 16）。出たユニット：DITA 1.3 1.2 | 無料 |
| 要求 | is mandatory | …しなければならない、…でなければならない、…とする | it is mandatory to … は、shall と同じに選ぶ。「…は義務である」と訳さない | Directives 7.1（表 3〜表 7 にない形を規定に使わない。）（この形の訳し方は資料にない。）。出たユニット：ASD-STE100 rule-5.5 | 知識 |
| 要求 | may not（禁止） | …してはならない、…であってはならない | 文脈で禁止と決めた may not に使う。Directives 7.2 は、禁止に may not を使わないとする。禁止か、起こり得ないことかが決まらない文は、ログに書いてメインエージェントに確認する | Directives 7.2（日本語の形は資料にない。）。出たユニット：MathML 3.0 2.3.1.2 など 6 個 | 知識 |
| 推奨 | RECOMMENDED（RFC 2119 を引く資料） | …することが望ましい、…するのがよい、…することを推奨する | should と同じに選ぶ | DITA 1.3 1.2（RECOMMENDED は SHOULD と同じ）、Directives 7.3 表 4、JIS Z 8301 7（JSA 説明会資料 2.6）。出たユニット：DITA 1.3 1.2 | 無料 |
| 推奨 | NOT RECOMMENDED（RFC 2119 を引く資料） | …しないことが望ましい、…しないのがよい、…することは推奨しない | should not と同じに選ぶ | DITA 1.3 1.2（NOT RECOMMENDED は SHOULD NOT と同じ）（日本語の形は資料にない。）。出たユニット：DITA 1.3 1.2 | 知識 |
| 推奨 | is recommended | …することが望ましい、…することを推奨する | it is recommended that と同じに選ぶ。名詞が主語の文（A is recommended）は、「…を推奨する」で終える | Directives 7.3 表 4（この形の訳し方は資料にない。）。出たユニット：NPR 7120.5F P.2 など 5 個 | 知識 |
| 推奨 | is not recommended | …しないことが望ましい、…することは推奨しない、…は推奨しない | it is not recommended that と同じに選ぶ。名詞が主語の文（This usage is not recommended）は、「…は推奨しない」で終える | Directives 7.3 表 4（日本語の形は資料にない。）。出たユニット：ISO 3534-3 3.1.3、ISO 3534-3 3.1.4、ISO 5725-1 3.6 | 知識 |
| 推奨 | is encouraged | …することが望ましい、…することを推奨する | should と同じ種類として選ぶ。「…が奨励される」と訳さない。is strongly encouraged は、「…することを強く推奨する」で終える | Directives 7.1（この形の訳し方は資料にない。）。出たユニット：MathML 3.0 2.3 など 7 個 | 知識 |
| 推奨 | is preferred | …が望ましい、…より望ましい | 二つを比べる文（A is preferred to B）は、「A は B より望ましい」で終える | Directives 7.1（日本語の形は資料にない。）。出たユニット：ISO/IEC Directives Part 2 annex-b、ISO 690 3.10 | 知識 |
| 許容 | OPTIONAL（RFC 2119 を引く資料） | …してもよい、…してよい、…差し支えない | may と同じに選ぶ | DITA 1.3 1.2（OPTIONAL は MAY と同じ）、Directives 7.4 表 5、JIS Z 8301 7（JSA 説明会資料 2.7）。出たユニット：DITA 1.3 1.2 | 無料 |
| 許容 | can（NASA の NPR と NID） | …してもよい、…してよい、…差し支えない | NPR と NID の P.2 は、may と can を、裁量による許しを表す語とする。許しを与える文の can は、may と同じに選ぶ。用語の定義などで、起こり得ることや能力を述べる文の can は、可能の can の行で訳し、ログに書く | NPR 7120.5F P.2、NPR 7123.1D P.2、NID 7120.148 P.2、JIS Z 8301 7（JSA 説明会資料 2.7）。出たユニット：NPR 7120.5F P.2 など 13 個 | 無料 |
| 許容 | is not required | …しなくてもよい、…する必要はない、…は必要でない | it is not required that と同じに選ぶ。名詞が主語の文（A JCL is not required）は、「…は必要でない」で終える。「…は要求されない」と訳さない | Directives 7.4 表 5（2021 年版で削除した it is not required that の行。日本語の形は資料にない。）。出たユニット：NPR 7120.5F 2.4.3.1 など 9 個 | 知識 |
| 許容 | it is not necessary | …する必要はない、…しなくてもよい | 基本は「する必要はない」 | Directives 7.2 表 3（肯定の it is necessary は要求）（日本語の形は資料にない。）。出たユニット：ASD-STE100 rule-1.12、ASD-STE100 rule-2.2、ASD-STE100 rule-5.5、ASD-STE100 rule-9.1 | 知識 |
| 許容 | does not need to | …しなくてもよい、…する必要はない | need not と同じに選ぶ。短縮形の doesn't need to と don't need to も同じである | Directives 7.4 表 5（日本語の形は資料にない。）。出たユニット：Diátaxis start-here、Diátaxis do-what-you-like、GAO-16-89G appendix-iv#02 | 知識 |
| 許容 | is acceptable | …してもよい、…差し支えない、…でもよい | 値や方法を許す文（A value of 2 mm is acceptable）は、「…でもよい」か「…で差し支えない」で終える。否定の is not acceptable は、要求の行で訳す | Directives 7.2 表 3（is not acceptable は禁止）（日本語の形は資料にない。）。出たユニット：ASD-STE100 rule-1.2 など 7 個 | 知識 |
| 可能 | may not（起こり得ること） | …ないことがある、…ない場合がある | 起こり得ないことがあると述べる may not に使う。may or may not は、「…こともあり、…ないこともある」で終える。「…してはならない」と訳さない | Directives 7.5（日本語の形は資料にない。）。出たユニット：ISO/IEC 10967-1 4.2.19 など 19 個 | 知識 |
| 可能 | it is possible that | …可能性がある、…場合がある、…ことがある | 起こり得ることを表す文に使う。能力を表す it is possible to とは、別の行である | Directives 7.5 表 6（この形の訳し方は資料にない。）。出たユニット：ASD-STE100 rule-5.5、ASD-STE100 section-7、ASD-STE100 rule-9.1、ISO 3534-4 3.1.3 | 知識 |
| 可能 | is capable of | …能力がある、…可能である | be able to と同じに選ぶ | Directives 7.5 表 6（この形の訳し方は資料にない。）。出たユニット：ISO/IEC/IEEE 24748-1 3.35 など 7 個 | 知識 |
| 可能 | might | …ことがある、…可能性がある、…場合がある | 起こり得ることを表す文に使う。Directives 7.4 は、許容の may の代わりに might を使わないとする。「…してもよい」と訳さない | Directives 7.4（この形の訳し方は資料にない。）。出たユニット：ISO/IEC 10967-1 4.2.8 など 33 個 | 知識 |
| 規定でない文（期待される結果） | will（NASA の NPR と NID） | 動詞の終止形（…する、…となる） | NPR と NID の P.2 は、要求を shall の文だけとし、will を期待される結果を表す語とする。要求と推奨の文末で訳さない。「…しなければならない」と訳さない | NPR 7120.5F P.2、NPR 7123.1D P.2、NID 7120.148 P.2（日本語の形は資料にない。）。出たユニット：NPR 7120.5F P.2 など 19 個 | 知識 |

追加する要求の行の文末は、must not の「…してはならないとされている」を除き、forms.md の「要求の文の検査に渡す値」の 4 個の文末のどれかで終わる。「…してはならないとされている」は、外部の制約の must の行と同じく、要求の文末ではない。そのため、その節の値は変えない。

## 形が出たユニット

次の表は、追加する行の形が出たユニットである。ユニットの列は、規格の ID とユニットの ID である。「（2 回）」などの括弧は、そのユニットでの出現の数である。括弧がないユニットでは、出現の数は 1 である。スクリプトは、may not を 1 個の形として数え、32 個の出現を出した。ライターは、この 32 個を文脈で読み、禁止の 6 個と、起こり得ることの 26 個に分けた。ISO 690 1 には、may not が 2 個ある。1 個目は、引用してはならない情報資源を述べる文にある。ライターは、1 個目を禁止にし、2 個目を起こり得ることにした。

| 英語の形 | 出現の数 | ユニットの数 | ユニット |
|---|---:|---:|---|
| must（RFC 2119 を引く資料） | 5 | 1 | DITA 1.3 1.2（5 回） |
| must not | 13 | 7 | DITA 1.3 1.2（2 回）、ASD-STE100 rule-5.2、ASD-STE100 rule-5.5（3 回）、GAO-16-89G best-practice-2#06、MathML 3.0 2.1.2、ISO/IEC 14977 4.14（2 回）、ISO/IEC 14977 4.22（3 回） |
| REQUIRED（RFC 2119 を引く資料） | 2 | 1 | DITA 1.3 1.2（2 回） |
| is mandatory | 1 | 1 | ASD-STE100 rule-5.5 |
| may not（禁止） | 6 | 6 | ISO 690 1、GAO-16-89G best-practice-2#01、MathML 3.0 2.3.1.2、MathML 3.0 A.1、ISO/IEC 40314 2.3.1.2、ISO/IEC 40314 A.1 |
| RECOMMENDED（RFC 2119 を引く資料） | 2 | 1 | DITA 1.3 1.2（2 回） |
| NOT RECOMMENDED（RFC 2119 を引く資料） | 1 | 1 | DITA 1.3 1.2 |
| is recommended | 5 | 5 | NPR 7120.5F P.2、NPR 7123.1D P.2、ISO/IEC 10967-2 4.2、ISO/IEC 10967-3 4.2.29、NID 7120.148 P.2 |
| is not recommended | 3 | 3 | ISO 3534-3 3.1.3、ISO 3534-3 3.1.4、ISO 5725-1 3.6 |
| is encouraged | 13 | 7 | MathML 3.0 2.3、MathML 3.0 2.3.1.1（3 回）、MathML 3.0 2.3.1.2、MathML 3.0 2.3.1.3（2 回）、ISO/IEC 40314 2.3.1.1（3 回）、ISO/IEC 40314 2.3.1.2、ISO/IEC 40314 2.3.1.3（2 回） |
| is preferred | 2 | 2 | ISO/IEC Directives Part 2 annex-b、ISO 690 3.10 |
| OPTIONAL（RFC 2119 を引く資料） | 2 | 1 | DITA 1.3 1.2（2 回） |
| can（NASA の NPR と NID） | 26 | 13 | NPR 7120.5F P.2（2 回）、NPR 7120.5F appendix-a#01、NPR 7120.5F appendix-a#04、NPR 7120.5F appendix-a#05（2 回）、NPR 7123.1D P.2、NPR 7123.1D appendix-a#01（3 回）、NPR 7123.1D appendix-a#02（4 回）、NPR 7123.1D appendix-a#03（3 回）、NPR 7123.1D appendix-a#04（3 回）、NID 7120.148 P.2（2 回）、NID 7120.148 appendix-a#01、NID 7120.148 appendix-a#04、NID 7120.148 appendix-a#05（2 回） |
| is not required | 10 | 9 | NPR 7120.5F appendix-a#04、NPR 7120.5F 2.4.3.1、ISO/IEC 10967-1 4.2.10、ISO/IEC 10967-1 5.2.3（2 回）、ISO/IEC 10967-2 4.2、ISO/IEC 10967-3 4.2.10、ISO 5725-5 1、NID 7120.148 appendix-a#04、NID 7120.148 2.4.3.1 |
| it is not necessary | 5 | 4 | ASD-STE100 rule-1.12、ASD-STE100 rule-2.2（2 回）、ASD-STE100 rule-5.5、ASD-STE100 rule-9.1 |
| does not need to | 3 | 3 | Diátaxis start-here、Diátaxis do-what-you-like、GAO-16-89G appendix-iv#02 |
| is acceptable | 7 | 7 | DITA 1.3 1.2、ASD-STE100 rule-1.2、ASD-STE100 rule-9.1、NPR 7120.5F appendix-a#01、ECSS-M-ST-80C 5.2.1、ISO 5725-2 1、NID 7120.148 appendix-a#01 |
| may not（起こり得ること） | 26 | 19 | ISO 690 1、NPR 7120.5F appendix-a#05、GAO-16-89G best-practice-2#03、GAO-16-89G best-practice-2#04、GAO-16-89G best-practice-2#05（3 回）、GAO-16-89G best-practice-2#06、GAO-16-89G best-practice-7#01（2 回）、GAO-16-89G appendix-vi#01（4 回）、GAO-16-89G glossary#01（2 回）、ISO 31000 3.8、ISO/IEC 10967-1 4.2.19、ISO/IEC 10967-1 A.6、ISO/IEC 10967-2 4.2、ISO/IEC 10967-3 4.2.23、ISO 3534-2 1.1.7、ISO 3534-3 3.1.10、ISO 3534-4 3.1.2、ISO 16269-4 2.9、NID 7120.148 appendix-a#05 |
| it is possible that | 5 | 4 | ASD-STE100 rule-5.5、ASD-STE100 section-7、ASD-STE100 rule-9.1（2 回）、ISO 3534-4 3.1.3 |
| is capable of | 7 | 7 | DocBook 5.2 3、ISO/IEC/IEEE 24748-1 3.35、NPR 7120.5F appendix-a#06、NPR 7123.1D appendix-a#04、ISO 55000 3.1.2、ISO/IEC 13817-1 1、NID 7120.148 appendix-a#06 |
| might | 43 | 33 | ISO/IEC Directives Part 2 annex-b、Diátaxis how-to-guides、Diátaxis working、ISO/IEC/IEEE 26513 1、ISO 690 3.11、NPR 7120.5F appendix-a#03、NPR 7120.5F appendix-a#04、NPR 7123.1D appendix-a#01、NPR 7123.1D appendix-a#02、NPR 7123.1D appendix-a#03、NPR 7123.1D appendix-a#04、GAO-16-89G best-practice-2#02、GAO-16-89G best-practice-2#04（2 回）、GAO-16-89G best-practice-2#05、GAO-16-89G best-practice-2#06（2 回）、GAO-16-89G best-practice-7#01、GAO-16-89G best-practice-7#02、GAO-20-195G table-23、ISO 21506 3.95、ISO/IEC 19770-1 3.6（2 回）、ISO/IEC 19770-1 3.29（2 回）、JCGM 100 7.2.6、MathML 3.0 2.1.2、MathML 3.0 2.3.1（3 回）、MathML 3.0 abstract、ISO/IEC 10967-1 4.1.6、ISO/IEC 10967-1 4.2.8（2 回）、ISO/IEC 10967-2 4.2（2 回）、ISO/IEC 10967-3 4.2.8、ISO/IEC 40314 2.3.1（3 回）、ISO/IEC Guide 98-4 1、NID 7120.148 appendix-a#03、NID 7120.148 appendix-a#04 |
| will（NASA の NPR と NID） | 62 | 19 | NPR 7120.5F P.2（2 回）、NPR 7120.5F appendix-a#01、NPR 7120.5F appendix-a#02（4 回）、NPR 7120.5F appendix-a#03（6 回）、NPR 7120.5F appendix-a#04（3 回）、NPR 7120.5F appendix-a#05、NPR 7120.5F appendix-a#06（2 回）、NPR 7123.1D P.2、NPR 7123.1D appendix-a#01（7 回）、NPR 7123.1D appendix-a#02（8 回）、NPR 7123.1D appendix-a#03（4 回）、NPR 7123.1D appendix-a#04（4 回）、NID 7120.148 P.2（2 回）、NID 7120.148 appendix-a#01、NID 7120.148 appendix-a#02（4 回）、NID 7120.148 appendix-a#03（8 回）、NID 7120.148 appendix-a#04、NID 7120.148 appendix-a#05、NID 7120.148 appendix-a#06（2 回） |

## 行を追加しなかった形

スクリプトは、次の形も数えた。次の形には、行を追加しなかった。

| 英語の形 | 出現の数 | ユニットの数 | 理由 |
|---|---:|---:|---|
| needs to | 83 | 77 | 必要を述べる文に出る。77 個のユニットのうち 50 個では、出現は、OBP（ISO の規格の一部を無料で試し読みできる Web サイト。Online Browsing Platform）のページの定型の文「To view the full standard you will need to purchase it.」である。規定の種類を定める資料はない。NPR と NID は、要求を shall の文だけとする（P.2） |
| will（NASA の NPR と NID の外） | 205 | 139 | 未来や結果を述べる事実の文に出る。will の意味を定める資料は、NPR と NID だけである。出現には、OBP のページの定型の文の will も入る |
| will not | 19 | 14 | will と同じく、事実の文に出る |
| could | 70 | 45 | 起こり得ることを述べる文に出る。Directives の箇条 7 は、could の扱いを書いていない |
| is possible | 10 | 10 | ほかの形（it shall be possible、if it is possible、it may be possible）と共に出る。規定の種類は、共に出た形で決まる |
| is expected to | 8 | 7 | 見込みを述べる事実の文に出る |
| is prohibited、is advisable、is optional | 0 | 0 | ユニットに出ない |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-29 | 最初の版。版 3 の案として、22 行を書いた。レビューの指摘に従い、次の点を修正した。<br>・略語の NPR、NID、OBP、Docs、MG、Math の元の用語を書いた<br>・出現の数の括弧を「（2 回）」の形にした<br>・附属書 H と根拠の括弧を説明する文を分けた<br>・既にある行にない文末の形を挙げた<br>・形の数を 21 個、行の数を 22 行と書き分けた<br>・is preferred の行の文末を「…より望ましい」にし、is not required の行の文末を「…は必要でない」にした |
