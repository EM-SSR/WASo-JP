# コンテクストの連結の調査：作業のログ

docs/society/survey/context-order.md を書いた作業の経緯である。指示は docs/society/prompts/surveyor.md と docs/society/prompts/topics/context-order.md にある。

## 資料の取得と読んだ範囲

arXiv の論文は curl で PDF を取り、PyMuPDF でテキストにした。読んだのは要旨、序論、主張に使った節と表である。表の値が崩れたページ（IHEval の Figure 2 と Table 2、POSIX の Definition 3.3）は、ページを画像にして値を確かめた。

| 範囲 | 資料 |
|---|---|
| 本文 | Leviathan ら 2025（本文は 3 ページ。全て読んだ） |
| 本文の一部 | Zhao ら、Lu ら、Chen ら、Zeng ら、Liu ら（Instruction Position）、Levy ら、Hsieh ら、Venkateswaran & Contractor、Zheng ら（Step-Back）、Sclar ら、He ら、Chatterjee ら（POSIX）、Atil ら、Zhang ら（PASTA）、Dillitzer ら、Geng ら、Zhang ら（IHEval）、Wallace ら、Hines ら、Mei ら、Anthropic のプロンプトのドキュメント、Claude Code のフック、メモリー、ベストプラクティス、サブエージェントのドキュメント |

Anthropic の長いコンテクストのページ（long-context-tips）は、現在は "Prompting best practices" の「Long context prompting」に統合されている。WebFetch で取得し、統合先のページを出典にした。Claude Code のドキュメントは、code.claude.com の .md 版を curl で取得した。

既存の調査で扱った研究（Lost in the Middle、GSM-IC、Context Rot、Anthropic の2つの記事、Zheng ら 2023）は、読み直さずにファイルと節を示して参照した。

## 検索した語

- Order Matters position bias multi-constraint instruction following
- Prompt Repetition Improves Non-Reasoning LLMs
- capitalization uppercase emphasis prompt instruction following
- XML tags versus markdown delimiters prompt structure

XML タグと markdown の見出しを比較した論文は、検索結果に出なかった。出てきたのは実務の記事とフォーラムの投稿で、ドキュメントの出典には使っていない。

## 書いたときの判断

- Zhao らと Lu らの会議名は、取得した PDF の中で確かめられなかったので、年だけを書いた。Sclar ら、PASTA（ICLR 2024）と Zeng ら（Findings of ACL 2025）は、PDF の表記と ACL Anthology で確かめた。
- 初稿は 15,977 字で、上限の 1.4 万字を超えた。抽象から具体への順序の節を最初の節に入れ、後の節の出典の一覧では前の節にある資料を名前で示し、13,935 字にした。レビューでの修正の後は 13,892 字である。
- lint は 12 件を出した。「最も」「尤」「上」と助詞の重複を言い換え、出典の行を「出典は次のとおりである。」にして、0 件にした。

## レビュー

各回の指摘と対応は r{k}-{category}.json と r{k}-actions.json にある。4 回とも、全ての指摘を修正した。反論はしていないので、判定エージェントは起動していない。

| 回 | 基本 | 表記 | 用語 | 文と構成 | 計 |
|---|---:|---:|---:|---:|---:|
| 1 | 25 | 18 | 12 | 43 | 98 |
| 2 | 7 | 4 | 4 | 17 | 32 |
| 3 | 7 | 1 | 4 | 15 | 27 |
| 4 | 3 | 8 | 4 | 19 | 34 |

4 回目の $E_4$ は 34 件で、全て修正してメインエージェントに渡す。修正の確認は、docs/translation/standard/review.md の「終了条件」のとおりメインエージェントが行う。

- 分量の上限のため、修正の途中で次の記述を本文から外した。Hsieh ら（Found in the Middle）の行、Venkateswaran & Contractor の WildJailbreak の行、Levy らの 0.92 から 0.68 の値、PASTA の表の `“”` の行、サブエージェントの初めのコンテクストの箇条、要件との対応の「コンテクストの表示と編集」の行。evidence.md には出典の行を残している。
- 1 回目の基本のレビューは、ほかの 3 体より先に対応した。2 回目以降は 4 体の結果がそろってから対応した。
- Python で書き出したファイルの改行が CRLF になっていたので、最後に LF にそろえた。
