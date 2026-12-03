# 規則の理由と出典

[rules.md](rules.md) の規則ごとに、理由と出典を記載する。出典の行は、リポジトリーの中のファイルの行番号である。調査の原文は docs/sources にあり、分類の方法は docs/sources/README.md にある。依頼は .work/society/request.md にある。

## 工程と成果物

### P-1

宇宙分野の標準 ECSS-E-ST-40C は、工程をレビューで区切り、レビューごとに提出するドキュメントを付属書 Q の表で決定している。成果物ごとの目次は、付属書 B〜T の DRD が決定する。米国防総省の MIL-STD-498 も、成果物ごとの内容を DID（Data Item Description）で決定する。工程の名前はレビューの名前にした。工程の境目が、成果物を確認する時点と一致するからである。

- docs/sources/standards/process/ecss-2025-e-st-40c-rev1-software.txt 1076〜1077 行「the SRR, PDR, CDR, QR, AR, and ORR」
- 同 1462〜1466 行「Annex Q shows, for each reviews, the documents」
- 同 11732 行「Table Q-1: Documents content at SRR」（Q-2、Q-6、Q-8、Q-9、Q-10 も同じ形）
- docs/sources/standards/process/dod-1994-mil-std-498.txt 69〜70 行「These DIDs describe the information required by this standard.」

### P-2

成果物の要否は、プロジェクトの特性で変わる。ECSS、MIL-STD-498、JAXA の JERG-0-049D は、プロジェクトの特性に合わせて標準を選択する手続き（テーラリング）を有する。除外の理由を記録すると、後でその判断を見直せる。

- ecss-2025-e-st-40c-rev1-software.txt 1478〜1489 行「4.4 Tailoring of this Standard」
- dod-1994-mil-std-498.txt 72〜74 行「meant to be tailored」
- docs/sources/standards/process/jaxa-2024-jerg-0-049d-software-dev-standard.txt 511〜513 行「プロジェクトの特性に応じて変更し」

### P-3

レビューは、そのレビューまでの成果物がそろったかを確認する時点である（P-1 の付属書 Q）。この規則は、現在の工程 $k^{*}$ を表示するために使用する。前の工程に戻る作業は、P-4 の「要更新」で扱う。Royce 1970 を一方通行のウォーターフォールの手本とする読み方は誤りで、Royce は 2 回作成することを勧めていた。Linus Torvalds は、設計を先に固める考え方そのものを批判している。

- docs/sources/originals/design-classics/larman-basili-2003-iterative-history.txt 71〜73 行「Many--incorrectly--view Royce’s paper as … the paragon of single-pass waterfall.」、83 行「Royce’s recommendation was to do it twice」
- docs/sources/originals/unix-linux/torvalds-2001-coding-style-non-issue.md 41〜43 行「the people who think you "design" software are seriously simplifying the issue」

### P-4

Parnas と Clements は、設計の過程を合理的に装うために、変更で無効になったドキュメントを全て修正することを条件にした。古いドキュメントは繰り返し報告された問題である。承認したときの内容のハッシュを保持し、変わったら「要更新」にすると、古くなったことを機械で検出できる。

- docs/sources/originals/design-classics/parnas-clements-1986-rational-design-fake-it.txt 371〜372 行「If a change is made, all documentation that is invalidated must be changed.」
- docs/sources/research/documentation/fraunhofer-2013-architecture-documentation-survey.txt 40〜42 行「architecture documentation is most frequently outdated」
- docs/sources/research/documentation/forward-lethbridge-2002-relevance-of-documentation.txt 236〜237 行「somewhat agreed (43%)」「strongly agreed (25%)」

## ディレクトリー

### D-1

WASo-JP の構成の規則 G-3 の値である。2 段の構造は、3 段以上の構造より探索が速かった。

- docs/society/formalization.md 40 行「ディレクトリーの深さは 2 階層を基準にする。」
- docs/society/survey/discourse-structure.md 224 行「2 段の構造（$8^2$、$4 \to 16$、$16 \to 32$）が 3 段以上の構造より速かった」

### D-2

探索が速かった 2 段の構造のうち、一段の幅が最も大きいものは 32 である。幅を 32 までにすると、同じディレクトリーにファイルを並べ続ける配置を検出できる。

- docs/society/survey/discourse-structure.md 222 行「$16 \to 32$ 36 秒」
- .work/society/request.md 59 行「同じディレクトリーにベタベタとファイルを並べ」

### D-3

README.md は、ディレクトリーの分類の方法と、どこを変えればよいかを保守者に伝える。WASo-JP の和訳の配置も、各ディレクトリーの README.md に内容の一覧を記載している。

- docs/translation/standard/layout.md 3 行「各ディレクトリーの README.md には、内容の一覧と原文との対応を書く。」

### D-4

構造化は、ある要素を分類して分割することである。内容のないディレクトリーは、分類する要素を有しない。

- .work/society/request.md 57 行「空のフォルダを作って装うのをやめてください。」

### D-5

名前を確認すれば内容が分かると、ディレクトリーを開かずに目的のファイルを選べる。内閣府のガイドラインの共有フォルダの例は、名前の頭に番号を付けて順を決定している。このハーネスでは、順は README.md の一覧で示し、名前は内容を表す語にする。

- docs/translation/standard/layout.md 3 行「ファイル名を見れば原文のどこに該当するかが分かるようにしている。」
- docs/sources/standards/document-structure/cao-gyosei-bunsho-kanri-guideline.txt 734 行「01_総務係」

### D-6

内閣府のガイドラインは、行政機関のドキュメントを、事務と事業の性質で系統的に分類させ、分類の意義を検索と思考の整理に置いている。

- cao-gyosei-bunsho-kanri-guideline.txt 412〜414 行「系統的（三段階の階層構造）に分類」
- 同 480〜482 行は、検索の手段として行政機関のドキュメントを分類することが、職員の思考の整理と事務の整理に役立つと述べる。

## ファイル

### F-1

WASo-JP の構成の規則 G-2 の値である。

- docs/society/formalization.md 39 行「しきい値は 14,000 字と見出し 40 個である。」

### F-2

NASA（米国航空宇宙局）の JPL（ジェット推進研究所）の Holzmann は、1 枚の紙に印刷できる長さとして、関数を約 60 行までにした。Linux の規約も、関数が長くなることを病名に例えて戒めている。

- docs/sources/standards/coding/holzmann-2006-power-of-ten.txt 100〜102 行「no more than about 60 lines of code per function」
- docs/sources/standards/coding/linux-coding-style.md 334〜335 行「function-growth-hormone-imbalance syndrome」

### F-3

WASo-JP の構成の規則 G-1 である。

- docs/society/formalization.md 38 行「1 ファイルに一つの主題を書く。」

## コメント

### C-1

Linus Torvalds は、行の後ろのコメントが必要であるコードは関数を分割すべきだと述べた。文を変えるたびに、行の後ろのコメントの位置を移動することになるからである。Linux の規約は、コメントを関数の頭に置かせる。

- docs/sources/originals/unix-linux/torvalds-2001-re-coding-style.md 33〜35 行「Write comments before your function.」
- linux-coding-style.md 610〜613 行「put the comments at the head of the function」

### C-2

Linux の規約は、コメントの書きすぎを危険とする。コメントは、説明するコードより短くできる。

- linux-coding-style.md 601 行「there is also a danger of over-commenting」
- .work/society/request.md 61 行「Hello World にすら但し書きを 100 行くらい書きそう」

### C-3

コンパイラーはコメントを参照せず、コメントはコードほどそろって更新されない。どうやるかはコードが正確に示す。

- linux-coding-style.md 606 行「tell WHAT your code does, not HOW」
- docs/sources/standards/coding/cpp-core-guidelines.md 21522〜21524 行「Comments are not updated as consistently as code.」

### C-4

コメントの読み手は、後でコードを修正する保守者である。

- .work/society/request.md 60〜61 行「保守者から見て極めて有用な記述」「「私はやりましたアピール」は絶対に禁止です」

## 名前

### N-1

型はコンパイラーが知っており、名前に型を記載すると読み手が混乱する。

- linux-coding-style.md 324〜326 行「Hungarian notation) is asinine」

### N-2

グローバルな関数と変数には、内容の分かる名前が必要である。単語の名前は、1 文字と省略形の名前より平均で 19% 速く理解された。

- linux-coding-style.md 319〜322 行「GLOBAL variables … need to have descriptive names」
- docs/sources/research/naming-readability/hofmeister-2017-shorter-identifier-names.txt 19〜20 行「words lead to, on … average, 19% faster comprehension」

### N-3

ほかの人も触るコードを修正するときは、周りのコードに合わせる。

- docs/sources/originals/unix-linux/torvalds-2007-re-coding-style.md 59 行「it had better match the code around it.」

### N-4

単語の名前は理解が速かった。ただし、Linux の規約と Pike は、ループの添え字のような変数に短い名前を勧める。この食い違いは、変数を使用する範囲の長さで区別して扱った。判定はエディターが行う。

- hofmeister-2017-shorter-identifier-names.txt 19〜20 行
- linux-coding-style.md 328〜330 行「it should probably be called ``i``」
- docs/sources/originals/unix-linux/pike-1989-notes-on-programming-in-c.md 17〜18 行「Isn't MaximumValueUntilOverflow a better name than maxval? I don't think so.」

## コンテクストファイル

### A-1

コンテクストファイルの指示は、コーディングエージェントによく守られた。一方、リポジトリーの概要は役に立たず、推論のコストを増やした。AGENTS.md の書式も、README.md を人間向け、AGENTS.md をエージェント向けに区別している。

- docs/sources/research/agent-context-files/arxiv-2602.11988-evaluating-agents-md.txt 31〜33 行「repository overviews … are not helpful」
- docs/sources/research/agent-context-files/agents-md-format.md 31〜33 行「README.md files are for humans」
