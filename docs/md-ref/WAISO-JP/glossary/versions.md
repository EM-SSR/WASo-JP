# 用語集のバージョンごとの中身

このファイルは、[WAISO-JP の用語集](../glossary.md)の一部である。このファイルには、バージョンごとの次の 5 点を書く。

- 対象の語
- 訳語を選んだ理由
- 人間が決めた値
- 追記
- 変更点

バージョンの一覧と、訳語の選び方、列の意味は、glossary.md に書いた。バージョン 6 の中身は、[version-6.md](version-6.md) に分けた。

## 対象の語

### バージョン 1 の語

バージョン 1 の対象は、次の 6 本の規格の用語と定義のうち、無料のプレビューに定義まで表示された項目である。

- ISO 29845、ISO 7200、ISO/IEC/IEEE 15289、ISO/IEC/IEEE 15288、ISO/IEC/IEEE 29148 の箇条 3
- IPC-2152 の 1.4

IEC の 4 本（IEC 61082-1、IEC 60617、IEC 81346-1、IEC 81346-2）では、配信元のサーバーが無料のプレビューの PDF を返さなかった。そのため、用語と定義の原文がない。国際電気技術用語（International Electrotechnical Vocabulary、IEC 60050）の番号を付けた項目もない。

定義は、プレビューの外の項目を番号付きで参照している。参照された項目の語のうち、訳文に繰り返し出る語も表に入れた。その定義は読んでいないので、水準を「知識」にした。これらの項目では、定義の中の参照に使われた語を優先用語とし、種類を「優先」にした。ただし、15288 の 3.32 では、参照に product と work product の両方が使われている。そのため、work product の種類を仮に「許容」にした。複数の規格の番号を並べた行は、同じ概念として扱った。

### バージョン 2 で足した語

バージョン 2 では、和訳の記録から語を足した。記録は、docs/waiso/log/terms/ にある terms-*.json の 18 本である。和訳のライターは、用語集の外の語と訳語の組を、規格ごとにこの記録へ書いた。記録の項目は 1,589 個ある。英語の語を小文字にそろえて集めると、違う語は 1,357 個になった。

| 数えたもの | 語の数 |
|---|---:|
| 2 本以上の規格に出た語 | 177 |
| 2 本以上の規格に出た語のうち、規格の間で訳語が分かれた語 | 28 |
| 2 本以上の規格に出た語のうち、訳語が一つで、バージョン 1 にない語 | 148 |
| 1 本の規格の中だけで訳語が分かれた語 | 0 |

足したのは、次の 175 行である。

- 訳語が一つで、バージョン 1 にない語の 144 行。148 語のうち、次の 4 語は、ほかの語と同じ行にまとめた。
  - appendices は appendix の行に入れた。
  - generic requirements は general requirements の行に入れた。
  - foreign object debris (FOD) は foreign object debris、FOD の行に入れた。
  - requirements は、バージョン 1 の requirement の行で扱う。
- 訳語が分かれた 28 語のうち、バージョン 1 にない 27 語の 29 行。assembly と component は、使う箇所によって概念が違うので、概念ごとに行を分けた。
- 訳語が分かれた語のうち、バージョン 1 にある interface の、物の境目を指す行（interface（物の境目））。
- peel strength の行。記録では IPC-2221 にだけ出たが、IPC-6012 の訳文にも出る。和訳の検査で、バージョン 2 で扱うとした語である（docs/waiso/log/checks/review.md の review-39 の 4-1）。

### バージョン 3 で足した語

バージョン 3 では、機械（CAD、CAE）の規格の語の表を 6 本足した。足した表は、[glossary.md](../glossary.md) の冒頭の一覧にある drawing.md から product-data.md までの 6 本で、合わせて 417 行である。対象の規格と行の種類は、それぞれのファイルの冒頭の節に書いた。

### バージョン 4 で足した語

バージョン 4 では、同じ英語の語を概念ごとに分ける行を 3 行足した。次の 3 行である。

- gps.md の plane（幾何の平面）
- standard-structure.md の this document（CAx-IF の推奨手順）
- standard-structure.md の this document（FDA のガイダンス）

足した理由は、「バージョン 4 の変更点」の節に書いた。

### バージョン 5 で足した Design の語

バージョン 5 では、Design の規格と資料 28 本について、語の表を 4 本足した。28 本は、src/WAISO-harness/data/standards.tsv で、group の列が次の値の行である。

- web、ergonomics、color
- symbols、accessibility、audio

足した表は、[glossary.md](../glossary.md) の冒頭の一覧にある design/ の 4 本（222 行）である。

語のソースは、次の二つである。

- .work/units/waiso/units.jsonl の、Design の規格の用語と定義のユニット（kind が terms のユニット）
- WCAG 2.2 の用語集（Glossary）の項。WCAG 2.2 のユニットのうち、ID が glossary- で始まる 17 個である。

訳語は、JIS の訳語を優先した。ただし、Design の規格に対応する JIS の本文は、読めていない。根拠の列に「JIS Z 8113 の訳語に合わせた」のように書いた行には、JIS が使う訳語を知識で当て、根拠を「新規」にした。照らし方は、[design/rules.md](design/rules.md) に書いた。WCAG 2.2 の語には、ウェブアクセシビリティ基盤委員会（WAIC）による訳の用語集の訳語を使った。

既にある表の語と同じ概念の語は、既にある行の「概念の番号」の列に、Design の規格の箇条を足した。既にある訳文で別の意味に使われていた 12 行の英語には、括弧を付けた（design/rules.md の「英語の列の括弧」の節）。

### バージョン 5 で足した Software の語

バージョン 5 では、Software の規格 17 本について、語の表を 7 本足した。17 本は、src/WAISO-harness/data/standards.tsv で、group の列が sw- で始まる行である。足した表は、[software/README.md](software/README.md) に挙げた 7 本（425 行）である。

語のソースは、.work/units/waiso/units.jsonl の、Software の規格の用語と定義のユニット（kind が terms のユニット）である。ISO/IEC/IEEE 24765 のユニットは、WAISO が使う用語の項だけである（WAISO-Auth の[決定](../../../waiso-auth/decisions.md) 48）。ISO/IEC/IEEE 16326 は、用語と定義を挙げていない。

訳語は、JIS の訳語を優先した。テストとレビューの語には、JSTQB（日本ソフトウェアテスト資格認定委員会。Japan Software Testing Qualifications Board）の用語集の訳語を当てた。JIS の本文も JSTQB の用語集も読めていないので、根拠を「新規」にした。照らし方は、[software/rules.md](software/rules.md) に書いた。

既にある表の語と同じ概念の語は、既にある行の「概念の番号」の列に、Software の規格の箇条を足した。足した行は、「バージョン 5 の変更点」の節に書いた。

### バージョン 5 で足した Neuralware の語

Neuralware の規格の語の表は、[neuralware/](neuralware/README.md) にある。対象の規格、語のソース、訳語の選び方は、[neuralware/rules.md](neuralware/rules.md) に書いた。

## バージョンごとに決めた値と変更点

### バージョン 2 で選んだ訳語の理由

interface は、バージョン 1 では ISO/IEC/IEEE 15288 の 3.19 の行だけで、訳語は「インターフェース」だけであった。IPC の規格では、interface が物と物の境目を指す箇所を 2 か所確かめた。IPC-2152 の 1.4.8（Convection）では固体と流体の境目、IPC-6012 の目次の図 3-49 では穴壁と穴埋め材料の境目である。これを「インターフェース」と訳すと、システムの境界と取り違える。既訳の 2 本は「界面」と訳していて、熱と材料の分野でも「界面」を使う。そこで、物の境目の意味の行を足した。

delamination は、「デラミネーション」にし、「剝離」にしない。理由は次の三つである。

- 既訳の 3 本（IPC-6012、IPC J-STD-001、IPC-A-610）が、どれも「デラミネーション」と訳している。
- IPC J-STD-001 の目次の 9.1.5（Land/Conductor Separation）の既訳は、separation を「剝離」と訳した。delamination も「剝離」にすると、IPC の二つの不具合が同じ訳語になる。
- 「デラミネーション」は、プリント配線板の技術者に通じる片仮名の語である（決定 10 の 2）。

積層板の層の間が離れる意味を表す訳語には、「層間剝離」もある。JIS C 5603 の本文を読めば、JIS の訳語を確かめられる。JIS の訳語が「層間剝離」で、JIS の概念が IPC の delamination と同じなら、決定 10 の 1 に従って訳語を変える。

vertical fill は、「垂直充塡」にした。平成 22 年の常用漢字表は、「充塡」の 2 字目を通用字体にしたので、tools/check/lint.py はこの字を指摘しない。既訳では、IPC J-STD-001 の訳文が「垂直充塡」と訳し、IPC-A-610 の訳文が「垂直方向のはんだ上がり」と訳した。J-STD-001 の図 5-19 は、カップ端子と中空円筒端子に、はんだを満たした量を示す。はんだが穴を上る意味の「はんだ上がり」は、カップを満たす場合に合わない。「充塡」は、穴とカップのどちらにも使える。

peel strength は、既訳の 2 本の「ピール強度」にした。レビューでは、JIS の訳語として「引きはがし強さ」が挙がった。ただし、どの JIS のどの箇所の語かを確かめていない。決定 10 の 1 は、JIS の本文で概念を照らしてから JIS の訳語を使うとする。そこで、JIS の本文を読んでいない delamination と同じく、既訳の語を使った。JIS の本文で概念が同じと確かめたら、JIS の訳語に変える。

### バージョン 2 で人間が決めた値

人間は、2026-11-21 にバージョン 2 を承認した。注記で使う may の文末の形も、同じ日に決めた。その形は、[forms.md](../forms.md) の「版」の節に書いた。バージョン 2 の案の選択と違うのは、organization の扱いだけである。案は docs/waiso/glossary-v2.md に書き、承認の後に消した。

人間が決めた値は、次のとおりである。

| 語 | 決めた値 |
|---|---|
| delamination | 「デラミネーション」にする |
| printed board | 「プリント配線板」にする。根拠を JIS C 5603:1993 の 104 と 105 にする |
| entity | 既訳の「実体」を、JIS X 0170:2025 の序文の『エンティティ』に長音を付けた「エンティティー」に直す |
| equipment | ISO/IEC/IEEE 29148 の 3.1.8 にある「機器」を、「装置」に直す |
| component | 概念で「部品」と「コンポーネント」を使い分ける |
| organization | 検査「訳語がそろう」の規則には、例外を足さない。機関の名前の箇所は、docs/waiso/log/terms/ のログに、和訳の例外として書く。この扱いを注記に書く |

### バージョン 2 の追記

メインエージェントは、2026-11-21 に、4 語の略語について、元の用語をバージョン 2 の用語集に示すと決めた。3 語は元の用語の行を足し、TH は既にある行の注記に略語を書いた。この 4 語は、訳文のレビュー review-63 の 2-1 から 2-4 で、元の用語を示すよう指摘された語である。訳文は原文のとおり略語で書き、元の用語を用語集に書く（[v2-revision.md](../../../waiso/log/checks/v2-revision.md) の「用語集の注記の案」の節）。

| 略語 | 変えた行 | ファイル |
|---|---|---|
| ESD | electrostatic discharge（静電気放電）の行を足した | [glossary/assembly.md](assembly.md) |
| SMD | surface mount device（表面実装部品）の行を足した | [glossary/pcb.md](pcb.md) |
| TH | through-hole（スルーホール）の行の注記に、略語を書いた | [glossary/pcb.md](pcb.md) |
| ECAD | electronic computer-aided design（電子回路の設計支援）の行を足した | [glossary/documents.md](documents.md) |

足した 3 行の英語の列には、略語ではなく元の用語を書いた。略語は注記に書いた。tools/check/terms.py は、英語の列の語が原文にあり、訳語が訳文にない箇所を外れとして出す。英語の列に略語を書くと、原文のとおり略語だけで書いた訳文の箇所が外れになる。

### バージョン 2 の、バージョン 1 からの変更点

- 175 行を足した。足した語は「バージョン 2 で足した語」の節に書いた。
- 次の 4 行を直した。訳語を変えた行はない。
  - interface：ISO/IEC/IEEE の規格の interface をこの行で訳し、物の境目を指す interface は新しい行の「界面」で訳すと、注記に書いた。
  - organization：機関の名前の箇所の扱いを、注記に書いた。
  - printed board、PB：根拠を「新規」から JIS C 5603:1993 の 104 と 105 に変え、注記に略さない形を選んだ理由を書いた。
  - context of use：equipment の訳語を「装置」にしたので、注記の「機器」を「装置」に直した。
- バージョン 1 の「定義を読んでいない用語」の表の行は、printed board を pcb.md に、ほかの行を lifecycle.md に移した。
- バージョン 1 の時点の訳文でバージョン 2 の訳語と違う箇所を、[docs/waiso/log/fixes-v2.md](../../../waiso/log/fixes-v2.md) に書いた。

### バージョン 3 の変更点

人間は、2026-11-24 に、管理 GUI でバージョン 3 を承認した（依頼 3）。足した語は、「バージョン 3 で足した語」の節に書いた。

### バージョン 4 の変更点

人間は、2026-11-24 に、用語集をバージョン 4 に上げることを承認した。バージョン 4 では、次の 5 行を変えた。訳語を変えた行はない。

| ファイル | 行 | 変えた点 |
|---|---|---|
| [glossary/pcb.md](pcb.md) | plane（プリント配線板の層）｜プレーン | 英語に括弧を足した。注記に、幾何の平面の訳し方を書いた |
| [glossary/gps.md](gps.md) | plane（幾何の平面）｜平面 | 行を足した |
| [glossary/standard-structure.md](standard-structure.md) | this document（規格）｜この規格 | 英語に括弧を足した |
| [glossary/standard-structure.md](standard-structure.md) | this document（CAx-IF の推奨手順）｜この推奨手順 | 行を足した |
| [glossary/standard-structure.md](standard-structure.md) | this document（FDA のガイダンス）｜このガイダンス | 行を足した |

変えた理由は、次のとおりである。

- GPS の規格（ISO 1101、ISO 5459、ISO 14405-1）、製図の規格、CAx-IF の推奨手順は、plane を幾何の平面の意味で使う。既訳の訳文は、これを「平面」と訳した。バージョン 3 の plane の行は、プリント配線板の導体の層を指す「プレーン」の 1 行だけであった。
- CAx-IF の推奨手順と FDA のガイダンスの this document は、その推奨手順やガイダンス自体を指す。既訳の訳文は、「この推奨手順」「このガイダンス」と訳した。バージョン 3 の this document の行は、規格自体を指す「この規格」の 1 行だけであった。
- バージョン 3 では、検査「訳語がそろう」が、これらの箇所を外れとして出した。和訳のライターは、その箇所を docs/waiso/log/terms/ のログに例外として書いた。

tools/check/terms.py は、同じ英語の行のどれかの訳語が訳文にあれば、当たりとする。括弧の付いた行しかない語は調べない。バージョン 4 では、plane と this document の行には、どれも括弧が付いている。そのため、検査はこの 2 語を調べない。訳語が概念に合うかは、レビューで確かめる。

バージョン 4 で外れでなくなった例外の行には、ログの reason に「用語集のバージョン 4 で、例外は要らなくなった」と書き足した。行は消していない。書き足した行は 118 行である。52 本の規格の外れの数は、合わせて 1,014 件から 897 件になった。

### バージョン 5 の変更点

バージョン 5 は、2026-11-26 に、人間が承認した。バージョン 5 では、次の点を変えた。訳語を変えた行はない。

- Design の規格の語の表 4 本（222 行）と、4 本に共通の決め方を書いた design/rules.md を足した。足した語は、「バージョン 5 で足した Design の語」の節に書いた。
- 冒頭の一覧の documents.md のセルから、this document の 3 行の内訳を除いた。内訳は、standard-structure.md にある。
- 既にある次の 9 行の「概念の番号」の列に、Design の規格の箇条を足した。定義が既にある行と違う規格では、注記にその定義を書いた。

| ファイル | 行 | 足した規格 |
|---|---|---|
| [glossary/lifecycle.md](lifecycle.md) | attribute｜属性 | ISO 9241-112、ISO/IEC 11581-10 |
| [glossary/lifecycle.md](lifecycle.md) | context of use｜利用状況 | ISO 9241-110、112、210、ISO/IEC Guide 71 |
| [glossary/lifecycle.md](lifecycle.md) | service｜サービス | ISO 9241-11 |
| [glossary/lifecycle.md](lifecycle.md) | stakeholder｜利害関係者 | ISO 9241-11、210 |
| [glossary/lifecycle.md](lifecycle.md) | system｜システム | ISO 9241-11、ISO/IEC Guide 71 |
| [glossary/lifecycle.md](lifecycle.md) | task｜タスク | ISO 9241-11、110、210 |
| [glossary/lifecycle.md](lifecycle.md) | user｜ユーザー | ISO 9241-11、110、112、210、ISO/IEC Guide 71 |
| [glossary/documents.md](documents.md) | graphical symbol｜図記号 | ISO 22727 |
| [glossary/simulation-nasa.md](simulation-nasa.md) | risk｜リスク | ISO 3864-2 |

この 9 行の水準は変えていない。水準が「知識」の 6 行（service、stakeholder、system、task、user、graphical symbol）では、既にある規格の定義を読んでいないので、「知識」のままにした。

terms.py で 52 本の規格の訳文を調べると、外れは 897 件から 892 件になる。operation と presentation では、Design の行の訳語「操作」と「提示」も当たりになるので、5 件が減る。

Software の規格では、次の点を変えた。訳語を変えた行はない。

- Software の規格の語の表 7 本（425 行）と、7 本に共通の決め方を書いた software/rules.md を、glossary/software/ に足した。足した語は、「バージョン 5 で足した Software の語」の節に書いた。
- 既にある次の 52 行の「概念の番号」の列に、Software の規格の箇条を足した。

| ファイル | 行 |
|---|---|
| [lifecycle.md](lifecycle.md) | acquirer、acquisition、activity、agreement、architecture、artefact、audit、baseline、concept of operations、concern、configuration item、customer、design、design characteristics、enabling system、environment、interface、iteration、life cycle、operational concept、organization、process、product、recursion、requirement、service、stage、stakeholder、supplier、system、system element、system-of-interest、task、user、validation、verification、configuration management、work product（38 行） |
| [information-items.md](information-items.md) | information item、information product、document、specification |
| [simulation.md](simulation.md) | quality management |
| [simulation-nasa.md](simulation-nasa.md) | risk、regression testing、subject matter expert |
| [documents.md](documents.md) | documentation |
| [design/ergonomics.md](design/ergonomics.md) | accessibility（人々が使える度合い）、action（ユーザーの行動）、icon、user interface、usability |

- documentation.md に、ISO/IEC/IEEE 26514 の caution（ユーザー向け情報の注意喚起）の行を足した。standard-structure.md の caution の行は、IPC の規格の行である。
- simulation-nasa.md の subject matter expert の行の英語に、ISO/IEC/IEEE 26514 の書き方の subject-matter expert を足した。
- lifecycle.md と information-items.md の行に足した箇条の定義の違いは、それぞれの行の注記に書いた。Software の箇条を足すと、lifecycle.md は、Markdown のファイルの字数の上限に近づいた。上限は、docs/organize/rules.md の F-1 の 14,000 字である。そのため、lifecycle.md の次の 2 か所の注記を短くした。
  - interface の行から、例の文（IPC-7351 の 1.2 の graphical user interface）を除いた。
  - concept of operations の行の注記から、ANSI/AIAA G-043B の注記 1 の扱いを述べた 1 文を除いた。

terms.py で 52 本の規格の訳文を調べると、Software の表を足す前と同じく、外れは 892 件である。括弧を付ける前の Software の表では、外れは 1,221 件に増えた。外れが増えた 58 語の行では、英語に括弧を付けた。増えた外れは 329 件である。括弧の付け方は、[software/rules.md](software/rules.md) の「英語の列の括弧」の節に書いた。

バージョン 5 では、用語集のファイルの構成も、次のとおり変えた。

- Neuralware の規格の箇条も足すと、lifecycle.md は 15,359 字になり、Markdown のファイルの字数の上限（docs/organize/rules.md の F-1。14,000 字）を超えた。そのため、ISO/IEC/IEEE 15289 の語の 21 行を、lifecycle.md から [information-items.md](information-items.md) に分けた。glossary/README.md の「1 本のファイルが 14,000 字を超えたら、規格の単位でファイルを分ける」に従った。分けた後の lifecycle.md は、57 行である。ほかのファイルからこの 21 行への参照は、information-items.md に直した。
- Design の 5 本のファイル（design-rules.md と 4 本の表）を、glossary/design/ に移した。Software と Neuralware の表と、分け方をそろえた。ファイル名から design- を除き、ほかのファイルからの参照を直した。
- glossary.md の「対象の語」と「バージョン」の節の詳しい中身を、このファイルに移した。glossary.md が 14,000 字に近いためである。
- documents.md の「規格、推奨手順、ガイダンスの構成の語」の節の 35 行を、[standard-structure.md](standard-structure.md) に分けた。documents.md は、ドキュメントと線図の語の 32 行になった。1 本のファイルに一つの主題を書く規則（docs/organize/rules.md の G-1）に従った。このファイルのバージョン 4 の変更点の表でも、移した行は standard-structure.md を指す。ほかのファイルからこの 35 行への参照は、standard-structure.md に直した。

## バージョン 6

バージョン 6 の対象の語と変更点は、[version-6.md](version-6.md) に書いた。バージョン 6 は、人間の承認を待っている。
