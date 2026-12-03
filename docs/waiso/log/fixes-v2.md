# 用語集と対応表の版 2 に合わせた訳文の修正の一覧

## 範囲

2026-11-21 に、[WAISO-JP の用語集](../../md-ref/WAISO-JP/glossary.md)と、規定の種類の[対応表](../../md-ref/WAISO-JP/forms.md)を版 2 にした。このファイルは、版 1 の時点の訳文のうち、版 2 の訳語や文末の形と違う箇所の一覧である。訳文は、用語集を書くライターとは別のライターが修正する。

ファイルは docs/md-ref/WAISO-JP/{群}/ からのパスで、行は 2026-11-21 の時点の行番号である。修正した後に、検査「訳語がそろう」をかけ直す。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [glossary.md](../../md-ref/WAISO-JP/glossary.md) | 用語集の索引と版 |
| [forms.md](../../md-ref/WAISO-JP/forms.md) | 規定の種類と文末の形の対応表 |
| [checks/terms.md](checks/terms.md) | 修正した後の検査「訳語がそろう」の結果 |
| [checks/v2-revision.md](checks/v2-revision.md) | 修正した作業の記録 |

## 用語集に追加した語の箇所

entity と tailored conformance は、既訳の訳語が JIS の訳語と違うので、JIS の訳語に修正する。leadless chip carrier は、外来語の語末の長音を付けるために修正する。

| 英語 | ファイル | 行 | 今の語 | 修正する語 |
|---|---|---:|---|---|
| entity | iso-29845/3.1.4.qmd | 7 | 実体 | エンティティー |
| entity | iso-iec-ieee-15288/3.11.qmd | 7 | 実体 | エンティティー |
| entity | iso-iec-ieee-15288/3.5.qmd | 9 | 実体 | エンティティー |
| entity | iso-iec-ieee-29148/3.1.2.qmd | 7 | 実体 | エンティティー |
| tailored conformance | iso-iec-ieee-15288/toc.qmd | 13 | テーラリングによる適合 | テーラリングされた適合 |
| tailored conformance | iso-iec-ieee-29148/toc.qmd | 15 | テーラリングによる適合 | テーラリングされた適合 |
| leadless chip carrier | ipc-7351/toc-02.qmd | 43 | リードレスチップキャリア | リードレスチップキャリアー |
| leadless chip carrier | ipc-7352/toc.qmd | 76 | リードレスチップキャリア | リードレスチップキャリアー |

ISO/IEC/IEEE 15288 の 3.5 の行は、出典を書いた注記の文である。この文は、元の定義の entity を system に置き換えたことを述べ、entity の訳語を引用符で引いている。そのため、引用符の中の「実体」も「エンティティー」に修正する。

ipc-7351/toc-01.qmd にも、「キャリア」が 30 か所ある（キャリアパッケージの形式、プラスチックチップキャリアなど）。これらの語は、記録では IPC-7351 にだけ出たので、用語集の表の外に置いた。訳文を修正するときに、同じく「キャリアー」にする。

## 訳語をそろえた語の箇所

規格の間で訳語が分かれた語を、一つの訳語にそろえた。次の箇所を、そろえた訳語に修正する。記録にない箇所も、同じ語を検索して加えた。

| 英語 | ファイル | 行 | 今の語 | 修正する語 |
|---|---|---:|---|---|
| terms and definitions | ipc-2611/toc.qmd | 15 | 用語と定義 | 用語及び定義 |
| terms and definitions | ipc-2612/toc.qmd | 10 | 用語と定義 | 用語及び定義 |
| terms and definitions | ipc-7351/toc-01.qmd | 10 | 用語と定義 | 用語及び定義 |
| terms and definitions | ipc-7352/toc.qmd | 7 | 用語と定義 | 用語及び定義 |
| terms and definitions | ipc-a-610/toc-01.qmd | 22 | 用語と定義 | 用語及び定義 |
| introduction | ipc-2152/toc-01.qmd | 33 | はじめに | 序文 |
| blistering | ipc-a-610/toc-03.qmd | 9 | 膨れ | ブリスター |
| blistering | ipc-a-610/toc-03.qmd | 23 | 膨れ | ブリスター |
| blistering | ipc-a-610/toc-03.qmd | 24 | 膨れ | ブリスター |
| blistering | ipc-a-610/toc-03.qmd | 25 | 膨れ | ブリスター |
| blistering | ipc-a-610/toc-03.qmd | 48 | 膨れ | ブリスター |
| pb-free | ipc-6012/toc-01.qmd | 59 | Pb フリー | 鉛フリー |
| presentation | ipc-2221/1.3.qmd | 3 | 表し方 | 表記 |
| presentation | ipc-2221/toc-01.qmd | 6 | 表し方 | 表記 |
| presentation | ipc-2611/toc.qmd | 7 | 表し方 | 表記 |
| acceptance requirements | ipc-j-std-001/toc-01.qmd | 47 | 受入れの要件 | 受入れ要件 |
| burns | ipc-a-610/toc-03.qmd | 13 | 焼け | 焼損 |
| center and lateral terminations | ipc-a-610/toc-02.qmd | 35 | 中央と側方の端子 | 中央の端子と側面の端子 |
| center and lateral terminations | ipc-a-610/toc-02.qmd | 36 | 中央と側方の端子 | 中央の端子と側面の端子 |
| center and lateral terminations | ipc-a-610/toc-02.qmd | 37 | 中央と側方の端子 | 中央の端子と側面の端子 |
| center and lateral terminations | ipc-a-610/toc-02.qmd | 47 | 中央と側方の端子 | 中央の端子と側面の端子 |
| center and lateral terminations | ipc-a-610/toc-03.qmd | 101 | 中央と側方の端子 | 中央の端子と側面の端子 |
| depanelization | ipc-a-610/toc-03.qmd | 15 | 分割 | パネルからの分割 |
| engineering documentation | ipc-a-610/toc-01.qmd | 36 | エンジニアリングドキュメンテーション | 技術ドキュメンテーション |
| equipment | iso-iec-ieee-29148/3.1.8.qmd | 7 | 機器 | 装置 |
| flared flange | ipc-a-610/toc-01.qmd | 122 | フレアードフランジ | フレアフランジ |
| flat unformed leads | ipc-j-std-001/toc-01.qmd | 228 | 成形しない平らなリード | 成形していないフラットリード |
| flat unformed leads | ipc-j-std-001/toc-02.qmd | 76 | 成形しない平らなリード | 成形していないフラットリード |
| flat unformed leads | ipc-j-std-001/toc-02.qmd | 112 | 成形しない平らなリード | 成形していないフラットリード |
| hole obstruction | ipc-a-610/toc-01.qmd | 181 | 穴の塞がり | 穴の閉塞 |
| in-process validator | ipc-7351/toc-01.qmd | 252 | 工程内のバリデーター | 工程内バリデーター |
| nonwetting | ipc-6012/toc-01.qmd | 118 | ノンウェッティング | 不ぬれ |
| profile tolerancing | ipc-7352/toc.qmd | 82 | プロファイル公差 | 輪郭による公差設定 |
| solder destination side | ipc-j-std-001/toc-01.qmd | 36 | はんだの到達側 | はんだ到達側 |
| solder source side | ipc-j-std-001/toc-01.qmd | 37 | はんだの供給側 | はんだ供給側 |
| technically revised | iso-7200/foreword-changes.qmd | 3 | 技術的な内容を改訂した | 技術的に改訂した |
| tempered leads | ipc-j-std-001/toc-01.qmd | 40 | 焼き戻ししたリード | 焼き戻したリード |
| training | iso-iec-ieee-15289/toc.qmd | 108 | トレーニング | 教育訓練 |
| training | iso-iec-ieee-15289/toc.qmd | 109 | トレーニング | 教育訓練 |
| vertical fill | ipc-a-610/toc-01.qmd | 201 | 垂直方向のはんだ上がり | 垂直充塡 |
| wrapped terminals | ipc-j-std-001/toc-01.qmd | 227 | 巻付け端子 | 巻き付けた端子 |
| wrapped terminals | ipc-j-std-001/toc-02.qmd | 75 | 巻付け端子 | 巻き付けた端子 |
| wrapped terminals | ipc-j-std-001/toc-02.qmd | 108 | 巻付け端子 | 巻き付けた端子 |
| wrapped terminals | ipc-j-std-001/toc-02.qmd | 109 | 巻付け端子 | 巻き付けた端子 |
| wrapped terminals | ipc-j-std-001/toc-02.qmd | 110 | 巻付け端子 | 巻き付けた端子 |
| wrapped terminals | ipc-j-std-001/toc-02.qmd | 111 | 巻付け端子 | 巻き付けた端子 |
| zero component orientations | ipc-7352/toc.qmd | 62 | 部品のゼロ方向 | 部品のゼロ回転の向き |

assembly と component は、使う箇所によって概念が違うので、概念ごとに行を分けた。既訳は概念ごとに訳し分けているので、この 2 語では訳文を修正しない。

## terms/ のログに例外として書く箇所

次の箇所は、訳文を修正しない。検査「訳語がそろう」で外れとして出るので、docs/waiso/log/terms/{群}/terms-{規格}.json に例外として書く。{群} は、規格の standards.tsv の group の値である。

| 英語 | 箇所 | 訳文の語 | 理由 |
|---|---|---|---|
| organization | IPC-2611 の目次 2.3（ipc-2611/toc.qmd） | 国際標準化機構 | 機関の名前の一部なので、機関が使う日本語の名前で訳す |
| interface | IPC-2152 の 1.4.8（ipc-2152/1.4.8.qmd） | 界面 | 物と物の境目を指すので、interface（物の境目）の行で訳す |
| interface | IPC-6012 の目次 図 3-49（ipc-6012/toc-01.qmd の 263 行） | 界面 | 同上 |

## 注記の may の箇所

対応表の版 2 で、注記の中の may と、起こり得ることを表す may は、可能の「…ことがある」「…場合がある」で訳すことにした。版 1 の対応表では、注記の may も許容の形で訳すとしていた。注記（NOTE、Note n to entry）の may を、許容の形（…してもよい、…してよい、…差し支えない）で訳した箇所を訳文で探し、可能の形に修正する。

## 追加の箇所

版 2 に合わせて訳文を修正した後に、検査「訳語がそろう」と訳文のレビューで、この一覧にない箇所が見付かった。メインエージェントが 2026-11-21 に、これらの箇所も版 2 の訳語に修正すると決めた。次の表の箇所は、全て修正した。行は、YAML のヘッダーを追加する前の行番号である。

### 検査とレビューで見付かった箇所

| 英語 | ファイル | 行 | 今の語 | 修正する語 | 見付けた方法 |
|---|---|---:|---|---|---|
| terms and definitions | ipc-6012/toc-01.qmd | 21 | 用語と定義 | 用語及び定義 | 検査、review-60 の 1-3 |
| terms and definitions | ipc-j-std-001/toc-01.qmd | 21 | 用語と定義 | 用語及び定義 | 検査、review-60 の 1-4 |
| presentation | ipc-6012/toc-01.qmd | 28 | 表し方 | 表記 | 検査、review-60 の 1-5 |
| Pb-free | ipc-2221/toc-01.qmd | 97 | Pb フリー | 鉛フリー | 検査、review-60 の 1-1 |
| Pb-free | ipc-7352/toc.qmd | 40 | Pb フリー | 鉛フリー | 検査、review-60 の 1-2 |
| IEEE notices and abstract | iso-iec-ieee-15288/toc.qmd | 108 | IEEE の注意事項と要約 | IEEE の注意事項及び要約 | 検査、review-60 の 1-7 |
| center and lateral terminations | ipc-a-610/toc-03.qmd | 99 | 中央／側方の端子 | 中央の端子／側面の端子 | review-60 の 1-6 |
| appendices | iso-iec-ieee-29148/toc.qmd | 274 | 付録 | 附属書 | review-60 の 1-8 |
| this document | iec-81346-1/catalog-abstract.qmd | 13 | このドキュメント | この規格 | 検査 |
| this document | ipc-2152/1.qmd | 5 | このドキュメント | この規格 | 検査 |
| this document | ipc-2152/1.1.qmd | 5 | このドキュメント | この規格 | 検査 |
| this document | ipc-7351/1.qmd | 5 | このドキュメント | この規格 | 検査 |
| this document | ipc-7352/1.qmd | 5 | このドキュメント | この規格 | 検査 |
| this document | ipc-a-610/1.2.qmd | 5、7 | このドキュメント | この規格 | 検査 |
| this document | iso-29845/3.qmd | 5 | このドキュメント | この規格 | 検査 |
| this document | iso-7200/3.qmd | 5 | このドキュメント | この規格 | 検査 |
| this document | ipc-2612/1.1.qmd | 5 | このドキュメント | この規格 | 検索 |
| this document | ipc-a-610/1.1.qmd | 7、11、13 | このドキュメント | この規格 | 検索 |
| this document | ipc-j-std-001/1.1.qmd | 5、7 | このドキュメント | この規格 | 検索 |
| this document | ipc-j-std-001/1.2.qmd | 5 | このドキュメント | この規格 | 検索 |
| equipment | iso-29845/1.qmd | 5 | 機器 | 装置 | 検査 |
| generic requirements | ipc-2611/1.qmd | 5 | 一般的な要件 | 一般要件 | 検査 |
| version | iso-iec-ieee-15289/3.1.12.qmd | 13 | 版 | バージョン | 検査 |

- 「検索」の 4 ファイルは、検査で外れとして出なかった。同じファイルに「この規格」（this standard の訳語）があり、terms.py が、this document の訳語があると判定したためである。「このドキュメント」で訳文を検索し、原文が this document か the document である箇所を全て修正した。
- ipc-7352/toc.qmd の 40 行目では、同じ見出しにある「Pb はんだ」も「鉛はんだ」に修正した。

### メインエージェントが概念を決めた箇所

| 英語 | ファイル | 行 | 今の語 | 修正する語 | 決めたこと |
|---|---|---:|---|---|---|
| stress relief | ipc-2221/toc-01.qmd | 223 | 応力の緩和 | ストレスリリーフ | IPC-2221 の 8.1.11 は、リードを曲げて応力を逃がす形を指す |
| tolerancing | ipc-2221/toc-02.qmd | 100 | プリント配線板の端の公差の指定 | プリント配線板の端の公差設定 | 用語集の「公差設定」を使う |
| castellated terminations | ipc-7352/toc.qmd | 115 | 凹形／キャスタレーションの端子 | 凹形端子／キャスタレーション端子 | 二つの端子に分けて訳す |

IPC-A-610 の目次の表 8-16（ipc-a-610/toc-03.qmd の 114 行、Dimensional Criteria – BTC）は、原文が略語だけなので、訳文を修正しない。BTC は、底面端子部品（bottom termination component）の略語である。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-29 | 変更の履歴の節を追加した。範囲と参照するドキュメントの節を追加した |
