# 作業の記録：エージェントの組織と通信

調査のドキュメント docs/society/survey/organization.md を書いた経緯を記録する。

## 2026-11-16 調査

### 読んだ資料と読んだ範囲

| 資料 | 取得の方法 | 読んだ範囲 |
|---|---|---|
| Kim ら 2025（arXiv 2512.08296） | arXiv の PDF、PyMuPDF | 要旨、§1、§3.1、Table 2、§4.1、Figure 2、Table 5、§4.4 |
| Cemri ら 2025 MAST（2503.13657） | 同上 | 要旨、§1、Figure 1、§3 |
| MetaGPT（2308.00352） | 同上 | §3.1、§3.2、§4.2、Table 1、Table 3 |
| ChatDev（2307.07924） | 同上 | §1〜§4、Table 1〜4 |
| AutoGen（2308.08155） | 同上 | §2、§3 A5 |
| CAMEL（2303.17760） | 同上 | 要旨、§1、§3、§4 の課題の節 |
| Generative Agents（2304.03442） | 同上 | 要旨、§7 の情報の広がり |
| NLSOM（2305.17066） | 同上 | 要旨、§1、§2.1、Table 3 |
| Han・Zhang 2025 LbMAS（2507.01701） | 同上 | 要旨、§2〜§4、Table 1、3〜5 |
| Salemi ら 2025（2510.01285） | 同上 | 要旨、§1、§3、§4.1、§4.2、Table 1 |
| Huang ら 2025（2408.00989） | 同上 | 要旨、§1、§4 の構造の比較、§5、Table 3 |
| Eugster ら 2003 | プリンストン大学の授業ページの PDF | §2、Table I、§4 の見出し |
| Gelernter 1985 | ノースカロライナ大学の授業ページの PDF | §2.1、§2.3 |
| Smith 1980 | 著者のサイトの PDF（WebFetch が保存したもの） | 要旨、§I、§III の告知と入札の節（PDF p.1〜3） |
| Finin ら 1994 KQML | UMBC の PDF と HTML 版 | §The KQML Language、§KQML Routers、§KQML Facilitators |
| FIPA SC00061G、SC00037J | fipa.org は Cloudflare の 403 で取得できず、授業ページの写しを使った | SC00061G は §1〜§2 と Table 1。SC00037J は §3 の一覧、§3.11、§3.14、§3.17 |
| A2A の仕様 1.0.0 | WebFetch | §4.1.1〜§4.1.7 |
| MCP の仕様（Tools、版 2026-07-28） | WebFetch | ページの全体 |
| AMELI（Esteva ら 2004） | IIIA-CSIC の PDF | 全6ページ |
| Noriega ら 2013（Dagstuhl Follow-Ups Vol. 4） | 著者のページの PDF | §1、§5.1 |
| Artikis・Sergot・Pitt（Imperial の技術報告 DTR06-5） | Imperial College の PDF | §1、§2.1 |
| Boella ら 2006 | ORBilu の preprint | §1、§2 |
| Horling・Lesser 2004 | maxapress の PDF | §2 の特徴の段落、§7 |
| Dorigo・Birattari 2007（Scholarpedia） | curl | 定義と「Properties of a Swarm Intelligence System」 |
| OpenAI Swarm の README | WebFetch | 説明、二つの抽象、状態の扱い |
| Stojanovska ら（NeurIPS 2026） | NeurIPS の会議ページ | 要旨 |
| GPTSwarm（2402.16823） | arXiv の API | 要旨 |

### 取得できなかった資料

- Nii 1986（AI Magazine）：ojs.aaai.org がボット対策のページを返した。Han・Zhang と Salemi らの記述を二次引用にした。
- Grossi ら 2007（Ubi Lex, Ibi Poena）：OpenAlex で closed と表示された。Noriega らの参考文献 [37] の記述を二次引用にした。
- Jones・Sergot 1993：Noriega らと Artikis らの記述を二次引用にした。
- Artikis・Pitt 2001：2ページの短報で、本文の写しが見つからなかった。同じ研究の続きである DTR06-5 を読んだ。
- Bonabeau ら 1999（書籍）と Minsky 1986（書籍）：Scholarpedia と NLSOM の記述を二次引用にした。

### 探して見つからなかったもの

- 階層の深さを段階的に変えた LLM の比較
- リードエージェントが自分で作業する割合を変えた比較
- 工程ごとの分担と、知識やルールごとの分担を、同じタスクで比べた研究
- タプルスペースを LLM のマルチエージェントシステムで比べた研究
- 送り先ごとにルールの集合を変えて検査する例

### 判断したこと

- Salemi らの master-slave は、主エージェントがサブエージェントを名前で直接呼ぶ。これを「通信」の要件の、直接の送信の側に当てた。
- ChatDev と MetaGPT は、互いを基準にして逆の順位を出している。両方の数値を載せた。
- Kim らの $A_e^{\mathrm{trace}}$ の主効果は、回帰では有意でなかった（$\hat\beta = 0.014$、$p = 0.658$）。ドキュメントには Table 5 の値だけを載せた。

## 2026-11-16 レビュー

| 回 | 指摘の件数（基本、表記、用語、文と構成） | 反論と判定 | 修正した件数 |
|---|---|---|---|
| 1 | 80（27、17、11、25） | 文と構成の「まとめると」（Ⅲ-4-イ）に反論し、認められた | 79 |
| 2 | 48（14、8、7、19） | 見出しの「エージェント・ソサエティ」（Ⅰ-3）に反論し、却下された。見出しをかぎ括弧の引用にした | 48 |
| 3 | 32（6、4、8、14） | なし | 32 |
| 4 | 26（4、4、7、11） | なし | 26 |

4回目でも指摘が残ったので、全て直し、r4-check.md に一覧を書いた。修正前の版は、スクラッチパッドの org-scripts/organization.r3.md にある。

分量を 1.4万字以内に保つため、レビューの途中で次の記述を削った。evidence.md の対応する行は残した。

- Linda（Gelernter 1985）の操作とタプルの残り方
- GPTSwarm の要旨
- Generative Agents の 25 体の町
- AutoGen の役割の表の行、publish-subscribe の宛先の表の行
- Kim らの、黒板は構造化したメッセージを前提にするという一文
