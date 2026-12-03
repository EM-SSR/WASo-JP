# 3 分野の規格の原文の分け方

standards.py は、機械の規格の後に、profiles.py でデザイン、ソフトウェア、ニューラルウェアの 3 分野の規格を分ける。18 本と機械の規格の分け方は、[README](README.md) の「18 本の規格」と「機械の規格」の節にある。出力のファイルは、18 本と同じく次の三つである。

- units.jsonl
- ユニットごとの .md
- batches.json

3 分野のユニットとバッチは、機械の規格の後に足す。前からある規格のユニットとバッチの ID は変わらない。規格ごとのユニットの数、語数、バッチの数は、[WAISO の規格の原文を分けた結果の一覧](../../docs/waiso/translation-unit-counts.md)にある。

## 分野の選び方

分ける分野は、`--profiles` に design、software、neuralware のどれかを並べて選ぶ。既定は 3 分野の全てである。

```
python tools/segment/standards.py --profiles design
```

standards.py は、実行の度に出力を作り直す。そのため、`--profiles` で選ばなかった分野のユニットは、出力に残らない。standards.tsv に行がない分野からは、ユニットを作らない。

## 読む原文

standards.tsv のうち、sources の列が design/、software/、neuralware/ で始まる行の規格を読む。原文は、sources の列のパターン（design/web/w3c-2024-wcag-22-* など）に合う .md のファイルである。原文は、写し手が HTML と PDF から書いた markdown で、[WAISO-Auth の決定](../../docs/waiso-auth/decisions.md) 48 が決めた範囲だけを含む。写し方は、各分野の README（[design の README](../../docs/sources/standards/design/README.md) など）にある。

日本語で書かれた次の 3 本は訳さないので、ユニットを作らない。AISI は、AI セーフティ・インスティテュートである。standards.tsv では、3 本の行の publisher の列は「総務省・経済産業省」か「AISI」である。

- 総務省と経済産業省の AI 事業者ガイドライン
- AISI の AI セーフティに関する評価観点ガイド
- AISI の AI セーフティに関するレッドチーミング手法ガイド

ファイルの次の行は、ユニットに入れない。この扱いは、「ユニットの決め方」の節の二つの形（ISO の形と LAYOUTS の形）のどちらのファイルでも同じである。

| 行 | 入れない理由 |
|---|---|
| ファイルの先頭の題名と取得の記録（URL、取得日、版、取得元、このファイルの範囲） | 写し手が書いた取得の記録である |
| ISO の引用規格の節（「2 Normative references」「3 Normative References」など） | ISO の規格で訳す範囲は、目次、まえがきの変更点、適用範囲、用語と定義である（[WAISO の規格の和訳の手順](../../docs/waiso/translation.md)の「18 本の規格の発行元ごとの訳す範囲」） |
| まえがきのうち、前の版からの変更点の外の段落 | 訳すのは、まえがきの変更点だけである。変更点の段落は、「ユニットの決め方」の節に書いた |
| 用語と定義で、番号だけが表示された項の行（「3.1.15 – 3.3.3」） | プレビューに、用語と定義が表示されていない |
| 購入を求める表示の行（「> Only informative sections of the standard are publicly available.」） | ISO の試し読みのサイト ISO Online Browsing Platform（OBP）が、規格の文の外に表示する案内である |
| 目次の見出しの行（「## Table of Contents」）と、まえがきの見出しの行（「## Foreword」） | 機械の規格の ISO のプレビューと同じ扱いにした |
| PDF のページの区切りの行（「<!-- p. 4 -->」） | 写し手が、PDF のページの位置を示すために置いた |
| EU の AI 法で目次の前にある、写し手が書いた注記の行（「この目次は、規則の本文にはない。」で始まる行） | 写し手が書いた注記である |
| NIST（米国国立標準技術研究所）の AI 100-2e2025 の Acknowledgments と Author Contributions の段落 | 謝辞と、著者の分担である。決定 48 の範囲の外にある |

## ユニットの決め方

原文のファイルは、次の 3 種類である。profiles.py は、最初の 2 種類を ISO の形として読み、3 種類目を LAYOUTS の形として読む。

- ISO のプレビューの写し
- ISO のプレビューと同じ見出しを持つ全文の写し（ISO/IEC Guide 71、ISO/IEC 22989、ISO/IEC/IEEE 29119-1）
- そのほかの全文の写し（WCAG（Web Content Accessibility Guidelines）2.2、ECSS（European Cooperation for Space Standardization）の 2 本、ISO/IEC 5055、EU の AI 法など）

1 規格の原文が複数のファイルに分かれているときは、ファイル名の順に読む。2 本目からのファイルで、最初の「## 」の見出しより前の行は、1 本前のファイルで最後にある節の続きである。続きの行から作るユニットの種類は、1 本前のファイルで最後にあるユニットの種類と同じである。

### ISO の形

ISO の形のファイルは、「## 」の見出しの名前で節を探し、次のユニットにする。

| 節の見出し | 種類 | ID |
|---|---|---|
| Table of Contents | 目次 | toc |
| Foreword | まえがきの変更点 | foreword-changes |
| 1 Scope | 適用範囲 | 1 |
| 3 Terms and definitions | 用語と定義 | 3、3.1、3.1.1 など |

- ISO 24503 と ISO/IEC Guide 71 では、用語と定義は箇条 2 である。ISO/IEC 25023 では、箇条 4 である。
- ISO 7731 の用語と定義の見出しは、「3 Terms, definitions and symbols」である。ISO/IEC/IEEE 12207 などでは、「3 Terms, definitions and abbreviated terms」である。
- 用語と定義の節は、項の番号の行（「\*\*3.1.1\*\*」）と下位の見出しの行（「### 3.1」）で区切る。1 用語が 1 ユニットになる。
- まえがきの変更点は、「cancels and replaces」を含む段落から、「Any feedback」で始まる段落の前までである。前の版を置き換えていない規格のまえがきには、この段落がない。profiles.py は、この段落がないまえがきから、ユニットを作らない。
- 上の表にない見出しの節があれば、profiles.py はエラーを出して止まる。最初のファイルで、最初の見出しより前に行があるときも止まる。

### LAYOUTS の形

ほかの全文の写しは、profiles.py の LAYOUTS に書いた項目でユニットを区切る。LAYOUTS の項目は、原文の 1 行の全体に合う正規表現で、次の 2 種類がある。

- Part：合った行から、次のユニットが始まる。Part には、Part の中で次のユニットが始まる行（each）も書ける。
- Skip：合った行を、読まない行にする。

Part に読まない理由を書いたときは、profiles.py は、その Part に合った行から次の Part の前までの行を、全て読まない。規格ごとの Part は、次の表のとおりである。

| 規格 | ユニットが始まる原文の行 | 種類 | ID |
|---|---|---|---|
| WCAG 2.2 | 「## Table of Contents」 | 目次 | toc |
| WCAG 2.2 | 「## Abstract」 | 適用範囲 | abstract |
| WCAG 2.2 | 「## Guideline 1.4 Distinguishable」など | 本文 | 1.4、2.5 |
| WCAG 2.2 | 「### Success Criterion 1.4.3 Contrast (Minimum)」など | 本文 | 1.4.3 など |
| WCAG 2.2 | 「## 6. Glossary」 | 用語と定義 | 6 |
| WCAG 2.2 | 6 章の用語の行（「\*\*contrast ratio\*\*」など） | 用語と定義 | glossary-contrast-ratio など |
| ITU-R BS.1770-5 | 「## RECOMMENDATION ITU-R BS.1770-5」 | 本文 | recommendation |
| ITU-R BS.1770-5 | 「### Scope」 | 適用範囲 | scope |
| ITU-R BS.1770-5 | 「### Keywords」 | 本文 | keywords |
| ITU-R BS.1770-5 | 「The ITU Radiocommunication Assembly,」 | 本文 | recommends |
| ITU-R BS.1770-5 | 「## Annex 1 — 」で始まる行 | 本文 | annex-1 |
| ITU-R BS.1770-5 | 「## Annex 2 — 」で始まる行 | 本文 | annex-2 |
| EBU R 128 | 「## Loudness normalisation and permitted maximum level of audio signals」 | 本文 | recommendation |
| EBU R 128 | 「## Definitions」 | 用語と定義 | definitions |
| EBU R 128 | 「## References」 | 本文 | references |
| ECSS-E-ST-40C、ECSS-Q-ST-80C | 「## Table of contents」 | 目次 | toc |
| ECSS-E-ST-40C、ECSS-Q-ST-80C | 「## 1 Scope」 | 適用範囲 | 1 |
| ECSS-E-ST-40C、ECSS-Q-ST-80C | 「## 3 Terms, definitions and abbreviated terms」と、「## 3.1」〜「## 3.4」で始まる行 | 用語と定義 | 3、3.1〜3.4 |
| ECSS-E-ST-40C、ECSS-Q-ST-80C | 3.2 の用語の番号の行（「\*\*3.2.1\*\*」など） | 用語と定義 | 3.2.1 など |
| ECSS-E-ST-40C | 「### 5.3.4 Software project reviews description」「## 5.9 Software operation process」など | 本文 | 5.3.4、5.9、5.9.1 など |
| ECSS-Q-ST-80C | 「### 6.2.2 Software dependability and safety」 | 本文 | 6.2.2 |
| ECSS-E-ST-40C、ECSS-Q-ST-80C | 要求の箇条の行（「\*\*5.3.4.1 System requirement review\*\*」「\*\*6.2.2.1 .\*\*」など） | 本文 | 5.3.4.1、6.2.2.1 など |
| ECSS-E-ST-40C、ECSS-Q-ST-80C | 「## Annex A (informative) Software documentation」など | 本文 | annex-a、annex-d、annex-q、annex-r |
| ECSS-E-ST-40C | 附属書 Q と R の節の見出し（「## Q.1 Introduction」「### Q.3.1 PDR/SWRR」など） | 本文 | q-1、q-3-1、r-2 など |
| ECSS-Q-ST-80C | 「## D.1 Software criticality categories」 | 本文 | d-1 |
| ISO/IEC 5055 | 「## Table of Contents」 | 目次 | toc |
| ISO/IEC 5055 | 「## 1 Scope」 | 適用範囲 | 1 |
| ISO/IEC 5055 | 「## 2 Conformance」 | 本文 | 2 |
| ISO/IEC 5055 | 「## 4 Terms and Definitions」と、用語の番号の行（「\*\*4.1\*\*」など） | 用語と定義 | 4、4.1 など |
| ISO/IEC 5055 | 「## 7 List of ASCQM Weaknesses」と、弱点の特性の見出し（「### 7.1 Weakness Category Maintainability」など） | 本文 | 7、7.1〜7.4 |
| ISO/IEC 5055 | 「## 9 Calculation of the Quality Measures」 | 本文 | 9 |
| NIST AI 100-1 | 「Table of Contents」 | 目次 | toc |
| NIST AI 100-1 | 「Executive Summary」 | 本文 | executive-summary |
| NIST AI 100-1 | 「## Part 1: Foundational Information」 | 本文 | 1 |
| NIST AI 100-1 | 「## 1.1 Understanding and Addressing Risks, Impacts, and Harms」 | 本文 | 1.1 |
| NIST AI 100-1 | 「## 2. Audience」 | 適用範囲 | 2 |
| NIST AI 600-1 | 「Table of Contents」 | 目次 | toc |
| NIST AI 600-1 | 「## 1. Introduction」 | 適用範囲 | 1 |
| NIST AI 600-1 | 「## 2. Overview of Risks Unique to or Exacerbated by GAI」 | 本文 | 2 |
| NIST AI 100-2e2025 | 「Table of Contents」 | 目次 | toc |
| NIST AI 100-2e2025 | 「Audience 」で始まる行 | 適用範囲 | audience |
| NIST AI 100-2e2025 | 「Background 」「Trademark Information 」「How to Read This Document 」で始まる行 | 本文 | background、trademark-information、how-to-read-this-document |
| NIST AI 100-2e2025 | 「## Appendix A. Glossary」と、頭文字の行（「A」など） | 用語と定義 | glossary、glossary-a など |
| EU の AI 法（規則 (EU) 2024/1689） | 「## 目次」 | 目次 | toc |
| EU の AI 法 | 「## Article 1」 | 本文 | article-1 |
| EU の AI 法 | 「## Article 2」 | 適用範囲 | article-2 |
| EU の AI 法 | 「## Article 3」と、定義の項目の行（「- (1) ‘AI system’ means ...」など） | 用語と定義 | article-3、article-3-1 など |
| EU の AI 法 | 「## Article 9」などの、ほかの条の見出し | 本文 | article-9 など |
| EU の AI 法 | 「## ANNEX IV」などの、附属書の見出し | 本文 | annex-iv など |
| 規則 (EU) 2026/1744 | 「## REGULATION (EU) 2026/1744 OF THE EUROPEAN PARLIAMENT AND OF THE COUNCIL」 | 本文 | title |
| 規則 (EU) 2026/1744 | 「## Article 1」「## Article 4」 | 本文 | article-1、article-4 |

- WCAG 2.2 には、適用範囲の章がない。そのため、写し手は、ドキュメントが扱う範囲を書いた Abstract を写した（[web の README](../../docs/sources/standards/design/web/README.md)）。profiles.py は、Abstract を適用範囲の種類にする。
- NIST の 3 本にも、適用範囲の章がない。そのため、写し手は、目的、対象、読者を述べた章を写した（[frameworks の README](../../docs/sources/standards/neuralware/frameworks/README.md)）。profiles.py は、次の章を適用範囲の種類にする。
  - 読者を述べた章：AI 100-1 の 2. Audience、AI 100-2e2025 の Audience
  - 目的と対象を述べた章：AI 600-1 の 1. Introduction
- WCAG 2.2 の用語には番号がない。そのため、用語の ID は、用語を英小文字とハイフンにした名前の前に「glossary-」を付けたものにする。
- NIST AI 100-2e2025 の用語集では、用語と定義が 1 行に続けて書かれ、区切りの記号がない。そのため、用語集は、頭文字の見出しで区切る。
- ISO/IEC 5055 の 7 章は、弱点ごとに番号、名前、Reference の数行を持つ。弱点ごとに区切ると、1 ユニットの語数は 10 語前後である。そのため、7 章は、弱点の特性（7.1〜7.4）の見出しで区切る。
- ISO/IEC 5055 のまえがきは、前の版からの変更点を持たない。そのため、「## Foreword」の節を読まない。「## 3 Normative References」の節も読まない。
- 目次のユニットは、見出しの次の行から始まる。箇条でない行（NIST AI 100-1 の「List of Tables」など）は、深さ 0 の項目にする。
- LAYOUTS に書いた Part のうち、原文のどの行にも合わない Part があるときは、profiles.py はエラーを出して止まる。最初のファイルで、最初の Part より前にどのユニットにも入らない行があるときも止まる。

### ファイルをまたいで続くユニットの ID

前のファイルの最後の節の続きは、同じ規格のほかのユニットと別のユニットになる。続きのユニットの ID は、1 本前のファイルで最後にあるユニットの ID に、「-part2」を付けたものである。3 本目のファイルにも続くときは、「-part3」を付ける。同じ見出しの節が、複数のファイルの先頭にあるときも同じである。次の例がある。

| 規格 | ユニットの ID | 続く行 |
|---|---|---|
| ECSS-E-ST-40C | 5.3.4.2-part2 | 2 本目のファイルの 5.3.4.2 の続き |
| ECSS-E-ST-40C | r-2-part2、r-2-part3 | 附属書 R の表 R-1 の続き |
| ISO/IEC/IEEE 29119-4 | toc-part2 | 2 本目のファイルの「## Table of Contents」の節 |
| ISO/IEC 5055 | toc-part2、toc-part3 | 2 本目と 3 本目のファイルの「## Table of Contents」の節 |
| NIST AI 100-2e2025 | glossary-m-part2 | 用語集の M の続き |
| EU の AI 法 | article-3-part2 | 4 本目のファイルの「## Article 3」の見出しと「Definitions」の行 |

### ブロックとユニットの分割

- 空行で区切った行の塊を、1 ブロックにする。表、数式、引用は、空行を含まないので 1 ブロックになる。
- ブロックの markdown は、写し手が書いた markdown のまま残し、エスケープしない。
- 1,500 語を超えるユニットは、common.py の split_long で分ける。まず見出しの位置で分け、次に段落の境目で分ける。分けたユニットの ID は、元の ID の後に「#01」「#02」を付けたものである（r-2-part2#01 など）。

## バッチ

バッチは、18 本と同じく batch.py の make_batches で組む。1 バッチには、同じ規格の同じ種類のユニットだけを入れ、語数の合計を 4,000 語以内にする。1 規格の用語と定義のユニットは、全て 1 バッチに入れる。

ただし、用語と定義の語数の和が 4,000 語を超える規格では、用語と定義を原文の順に 2 個以上のバッチに分ける。2026-11-25 の時点で、次の 5 本がこれに当たる。

| 規格 | 用語と定義の語数 | バッチ |
|---|---:|---:|
| ISO/IEC/IEEE 12207 | 4,228 | 2 |
| ISO/IEC/IEEE 29119-1 | 5,179 | 2 |
| ISO/IEC/IEEE 24765 | 4,863 | 2 |
| ISO/IEC 22989 | 4,755 | 2 |
| ISO/PAS 8800 | 4,736 | 2 |

## 検査項目の確かめ方

- 語数は、各行から次の記号を除いて数える。waiso_units.py の md_words が除く記号と同じである。
  - 見出しの #
  - 行頭の箇条の -
  - エスケープの \
- 表の区切りの「|」と LaTeX の記号も、空白で区切られていれば 1 語に数える。この数え方は、ISO 286-2 の表の数え方と同じである。
- 検査項目「原文を全て含む」では、18 本と同じく、取り出した範囲（原文のファイルと種類の組）ごとに語数を比べる。
- profiles.py は、ファイルの空でない行が全て、ユニットの範囲か読まない行のどちらか一方だけに入ることも確かめる。どこにも入らない行か、二つの行き先を持つ行があれば、エラーを出して止まる。
- 検査項目「ファイルの対応」は、18 本と同じく、standards.py が確かめる。同じパスに書くユニットがあれば、standards.py は止まる。
- 二つの検査項目の結果は、[WAISO の規格の原文を分けた結果の一覧](../../docs/waiso/translation-unit-counts.md)の「切り分けの検査の結果」の節にある。
