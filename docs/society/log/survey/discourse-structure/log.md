# 文章のまとまりとファイルの分け方の調査：作業のログ

docs/society/survey/discourse-structure.md を書いた作業の経緯である。指示は docs/society/prompts/surveyor.md と docs/society/prompts/topics/discourse-structure.md にある。

## 資料の取得と読んだ範囲

ACL Anthology、arXiv、J-STAGE の論文は curl で PDF を取り、PyMuPDF でテキストにした。表の値が崩れたページ（TextTiling の Table 1、Coh-Metrix の式 (3) と式 (4)、MQ の式、API ドキュメントの問題の Table II と Table V）は、ページを画像にして値を確かめた。Larson & Czerwinski の PDF はスキャンした画像で、Materials と Results のページを画像で読んだ。

| 範囲 | 資料 |
|---|---|
| 本文 | 「公用文作成の考え方」の解説 Ⅲ-2 と Ⅲ-4 |
| 本文の一部 | Morris & Hirst、Graesser ら（Coh-Metrix）、Grosz ら、Barzilay & Lapata、Lai & Tetreault、Shen ら、Zhang ら（DECOR）、Maimon & Tsarfaty、横野・奥村、岸本ら、Hearst、Pevzner & Hearst、Koshorek ら、DITA 1.3、Horn 2001、Diátaxis、Chen ら（Dense X Retrieval）、Parnas、Mitchell & Mancoridis、Gall ら、Schumacher ら、Khan ら、Zaphiris、Larson & Czerwinski、Fabbri ら、Liu ら（G-Eval）、Naismith ら、Zhang ら（書式の偏り） |
| 読んだが最終版で使っていない | RST のウェブサイト（Mann と Taboada）、Harman ら 2005（MQ の定義。後に Mitchell & Mancoridis 2006 の原典に替えた） |
| 二次引用 | McNamara ら 1996（Graesser らによる）、Miller 1981（Zaphiris による）、Lanza & Marinescu の規則（Figueiredo の講義資料による） |
| 既存の調査 | 宮田ら 2012（Official-ASIC-jp の 01）、Chen ら 2024 の R-GSM（context-order.md） |

取得できなかった資料は次のとおりである。

- McNamara ら 1996、DeStefano & LeFevre 2007：出版社のページは 403 を返し、Semantic Scholar と OpenAlex の要旨は出版社の意向で空だった。McNamara らは Coh-Metrix の論文の記述を二次引用にした。DeStefano & LeFevre は問いの表に入れた。
- Mann & Thompson 1988、Stevens ら 1974、Mancoridis ら 1998、Marinescu 2004、Miller 1981：無料の本文が見つからなかった。RST は Mann と Taboada のウェブサイトを読んだ。MQ は、初めに Harman ら 2005 の定義を使い、後に Mitchell & Mancoridis 2006 の本文（Drexel 大学の公開 PDF）で原典の式を確かめて替えた。God Class の規則は講義資料と Schumacher らの記述を使った。
- 岸本ら 2020 の LREC の論文（2020.lrec-1.145）は英語の PDTB を扱っていた。日本語の談話関係は、自然言語処理 27 巻 4 号の岸本らの論文を読んだ。

## 検索した語

- Evaluating Document Coherence Modelling intruder sentence
- large language models discourse coherence evaluation GCDC
- DECOR incoherence detection、CoheSentia incremental coherence
- God Class detection precision recall
- API documentation smells bloated fragmented
- depth breadth tradeoff hierarchical menus、Larson Czerwinski web page design
- format bias reward models bold lists

万有引力の例え（関係の強さと距離の二乗）を式にした研究は、検索結果に出なかった。距離で重みを付ける式は Coh-Metrix の $1/d$ を使った。

## 書いたときの判断

- 初稿は 13,041 字で、上限の 1.4 万字に収まった。
- 横野・奥村の表14 の無作為の並べ替えの値と、Barzilay & Lapata の値は、コーパスも言語も違う。本文では両方の数値を並べ、比べた条件を書いた。
- DECOR の表の「GPT-4」は、脚注 2 により GPT-4o と書いた。
- lint は 3 件を出した。助詞「に」の重複2件と形式名詞「上」を言い換え、0 件にした。

## レビュー

各回の指摘と対応は r{k}-{category}.json と r{k}-actions.json にある。

| 回 | 基本 | 表記 | 用語 | 文と構成 | 計 | 対応 |
|---|---:|---:|---:|---:|---:|---|
| 1 | 14 | 23 | 14 | 34 | 85 | 全て修正 |
| 2 | 14 | 8 | 15 | 17 | 54 | 全て修正 |
| 3 | 9 | 3 | 10 | 10 | 32 | 全て修正 |
| 4 | 14 | 3 | 8 | 10 | 35 | 全て修正。一覧は r4-check.md |

- 1回目の文と構成の「だった」の指摘は、反論を考えた。Ⅲ-1-ウ の解説は公用文で「であった」を使うと書いているので、指摘は正しいと判断し、全て「であった」に直した。判定エージェントは起動していない。
- 指摘に応じて説明を加えると、字数が上限の 1.4 万字を超えた。RST の行、Dense X Retrieval の Recall@20 の文、LLM の指摘の適合率の文、F_β の式、Wiki-50 の値、Chroma の実験の文、Coh-Metrix の相関の問いを外して収めた。最終版は 13,988 字である。
- 各回の後に lint をかけ、0 件にした。lint の形式名詞の規則（「方」を仮名に）と表記のレビュー（「ほう」を漢字に）がぶつかった箇所は、文を言い換えた。
