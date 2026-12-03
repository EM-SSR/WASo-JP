# 状態の可視化と管理 GUI の調査：作業のログ

docs/society/survey/visualization.md を書いた作業の経緯である。指示は docs/society/prompts/surveyor.md と docs/society/prompts/topics/visualization.md にある。

## 資料の取得と読んだ範囲

arXiv の論文と公開の PDF は curl で取り、PyMuPDF でテキストにした。読んだのは要旨、序論、主張に使った節と表である。Web のドキュメントは、markdown 版（.md）を curl で取るか、WebFetch で読んだ。mermaid は npm の最新版 12.3.0 のタグのソースで、OpenTelemetry の生成 AI の規約は semantic-conventions-genai のコミット e6658f1 で読んだ。要旨は、取得できた論文の PDF か、OpenAlex と Crossref の API で読んだ。

| 範囲 | 資料 |
|---|---|
| 本文 | Langfuse "Agent Graphs" |
| 本文の一部 | UML 2.5.1 §14、StateFlow、Magentic-One、mermaid 12.3.0（config.schema.yaml、flowchart.md、stateDiagram.md）、LangGraph（Visualize your graph、Interrupts、Use time-travel）、LangSmith Studio、XES（xes-standard.org、About XES）、van der Aalst ら（p169）、Purchase 1997、Yoghourdjian ら、Archambault & Purchase 2013、Fatemi ら、Herbst ら、GraphOmni、OpenTelemetry（GenAI のエージェントのスパン、Traces）、LangSmith の Observability concepts、Langfuse（データモデル、observation の種類）、OpenInference、AG-UI（events、state、subagents）、AgentOps、PROV-DM、Anthropic の記事、Kobsa 2004、AgentLens、AgentCoord、Magentic-UI、He ら、AGDebugger、AutoGen Studio、Shneiderman 1996、ISA-101 の目次と序文、Amershi ら、Horvitz、Nielsen、Vicente & Rasmussen、Brooke、NASA-TLX |
| 要旨 | Harel 1988、Ghoniem ら、Archambault ら 2011、Johnson & Shneiderman、Sugiyama & Misue、Jacquez & Simon、Endsley 1995a、1995b、Endsley の SAGAT の報告（NTRS）、Mercado ら |

最後の版のドキュメントの出典の一覧は、本文の一部 37 件、要旨 8 件である。字数の上限に合わせるため、レビューの途中で次の資料を本文から外した。記録は evidence.md に残している。

- Langfuse "Agent Graphs"、Purchase 1997、GraphOmni、Archambault ら 2011、AutoGen Studio、Endsley 1995a
- LangSmith Studio は読んだが、本文では LangGraph の Interrupts と Use time-travel を使った。

## 取得できなかった資料

- Harel 1987（Statecharts）：Elsevier と Edinburgh の PDF が取得できなかった。Semantic Scholar では要旨が出版社によって伏せられていた。UML 2.5.1 の §14 で、ステートチャートを基にした状態機械を読んだ。
- Ghoniem ら 2004 の本文：HAL と著者のページが取得できなかった。OpenAlex で要旨を読んだ。
- XES の規格の本文：IEEE の Task Force の PDF のホストの名前が引けなかった。トレースの説明は Task Force のページで読んだ。
- ANSI/ISA-101.01-2015 の本文：有料の規格である。公開の目次と序文で、表示の階層の節と Level 1〜4 の図の名前を確かめた。各 Level の中身の説明は業界の記事にあり、二次資料のため出典から外した。
- Endsley 1995 の本文、Chen ら 2014 の SAT の報告書（DTIC）、Sierra ら 2018（Wiley）：取得できなかった。
- Shneiderman 1983、Misue ら 1995、Herman ら 2000、BPMN 2.0：要旨か本文を読む時間を、ほかの資料に回した。メンタルマップの定義は Archambault & Purchase 2013 で読んだ。

## 検索した語

- LLM graph understanding serialization format comparison mermaid JSON edge list GraphML
- ANSI/ISA-101.01-2015 display hierarchy level
- XES standard log trace event extension
- van der Aalst workflow mining complete log
- Ghoniem Fekete Castagliola node-link matrix readability
- Endsley situation awareness theory、SAGAT

mermaid のテキストと JSON をそのまま比べた研究は、検索結果に出なかった。グラフの書式を比べた研究（Fatemi ら、Herbst ら、GraphOmni）を使い、問いの表に入れた。

## 書いたときの判断

- 解釈の候補 B の収支の式は、Jacquez & Simon の要旨の「局所の物質収支」を、作業の単位に置き換えた仮説である。ドキュメントでは、置き換えであることを本文に書いた。
- サブエージェントの呼出しを submachine State に、PROV-DM の各要素をファイル、コンテクスト、依頼に当てはめる対応は、出典の定義から導いた仮説として断定の形で書いた。
- 初稿は 15,066 字だった。出典の一覧の長い URL を短い正規の URL に替え、各節の文を詰めて 14,000 字にした。
- lint は 3 件を出した。「に」の重複、「々」、「冪」である。文を組み替え、「冪等」を「べき等」にして 0 件にした。

## レビュー

各回の指摘と対応は r{k}-{category}.json と r{k}-actions.json にある。反論の判定は r{k}-rebuttal-{n}.json にある。

| 回 | 基本 | 表記 | 用語 | 文と構成 | 計 | 修正 | 反論（判定） |
|---|---:|---:|---:|---:|---:|---:|---|
| 1 | 22 | 13 | 9 | 25 | 69 | 67 | 2（どちらも認める） |
| 2 | 13 | 1 | 4 | 16 | 34 | 32 | 2（どちらも認める） |
| 3 | 5 | 3 | 10 | 12 | 30 | 28 | 2（どちらも認める） |
| 4 | 0 | 3 | 4 | 6 | 13 | 12 | 1（認める） |

4回目でも $E_4$ に 12 件が残ったので、12 件を直した。メインエージェントには、この 12 件の修正を確かめてもらう。

- 基本の観点の指摘の多くは、出典の記録にない主張だった。読んだ資料に根拠があるものは、evidence.md に行を足して直した。根拠がないものは、訳文の文を出典の記録の範囲に合わせた。
- 指摘を直すと字数が増えるため、各回で文を詰めた。最後の版は 13,997 字である。
- lint は各回の修正の後にかけ、0 件にした。

### 用語集の注記の案

反論が認められた指摘の説明を、注記の案として残す。

| 語 | 注記の案 | 指摘の回 |
|---|---|---|
| ケース（XES） | プロセスマイニングで、一つのプロセスの1回の実行（1件の依頼や注文など）。トレースはケースごとのイベントの列である | 1、2、3 |
| エージェントの透明性 | エージェントが自分の推奨や判断の根拠を、操作者にどこまで示すか。Mercado らはこれを3段階に変えた。各段階の中身は論文の本文で確かめる | 1、2、3、4 |
