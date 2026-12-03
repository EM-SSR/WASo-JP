# waiso-for-docs のプロファイルの調査：技術ドキュメントの規格、テストのツール、Language Confusion

このトピックは、新しいプロファイル waiso-for-docs（WAISO-Docs）の要件に関わる。[依頼](../../../.work/waiso-auth/request-docs-mgmt-math.md)は、メモ書きの水準の内容を成果物にさせないことを求める。関わる要件の項目は、次の四つである。

- **作成するもの**：ドキュメントの分野のプロファイルを追加する。
- **規格**：ドキュメントの分野で使用する規格の集合 $\mathcal{S}'_{\text{Docs}}$ を選択する。
- **一般化**：プロファイル $\Pi_{\text{Docs}}$ を、ほかの分野と同じ形で記載する。
- **作業の順序**：ISO の英語の用語は無理に和訳しない。その上で、指定と違う言語が混ざる現象（Language Confusion）を防ぐ。

出典の記録は [docs-standards-evidence.md](evidence/docs-standards-evidence.md) にある。重なる WAISO の調査は [translation-terms.md](../../waiso/survey/translation-terms.md) である。ほかに重なる調査は、「参照するドキュメント」の節にある。

結論を先に記載する。ドキュメントの種類は、ISO/IEC/IEEE 15289 の 7 個の一般の型で記載できる。必要な項目は、ISO/IEC 専門業務用指針 第 2 部（以下、Directives Part 2）の表 2 で記載できる。メモ書きと成果物を区別する条件は、次の三つで式にできる（仮説）。

- 状態の項目
- 必要な項目の欠落
- レビューの記録

Language Confusion は、行と語の単位の合格率で測定できる。英語の用語は、用語集にある語と大文字を先頭に有する語を除いて計数する。ISO の規格のうち 13 本の価格は、iso.org がボットの検証を返したので、未確認である。

## 略語

| 略語 | 元の用語 |
|---|---|
| LLM | Large Language Model（大規模言語モデル）|
| OASIS | Organization for the Advancement of Structured Information Standards。構造化したドキュメントの形式などを規定する標準化団体 |
| DITA | Darwin Information Typing Architecture。OASIS の、トピック単位で記載する XML の形式 |
| TBX | TermBase eXchange。ISO 30042 の、用語集を交換する XML の形式 |
| qmd | Quarto の markdown のファイルの形式 |
| XML | Extensible Markup Language（タグで構造を記載するテキストの形式） |
| API、FAQ | Application Programming Interface、Frequently Asked Questions（よくある質問） |
| ICLR | International Conference on Learning Representations（機械学習の国際会議） |
| LCB | Language Confusion Benchmark（Language Confusion の評価のデータセット） |
| LPR、WPR | Line-level Pass Rate（行の単位の合格率）、Word-level Pass Rate（語の単位の合格率） |
| JSA、JISC | 日本規格協会、日本産業標準調査会 |
| CHF | Swiss franc（スイスフラン）。ISO と IEC の価格の単位 |
| CD、DIS、FDIS | Committee Draft（委員会原案）、Draft International Standard（国際規格案）、Final Draft International Standard（最終国際規格案） |
| SRR、ORR | System Requirements Review（システム要求レビュー）、Operational Readiness Review（運用準備レビュー） |
| WMT | Conference on Machine Translation（機械翻訳の国際会議） |
| SFT | Supervised Fine-Tuning（教師ありの微調整） |
| SW | Software（ソフトウェアの分野） |

## 範囲

このドキュメントは、次の五つを扱う。

- 技術ドキュメントの規格の版、価格、入手の手続
- 必要な項目と構造をテストする式とツール
- LLM によるドキュメントのレビューの精度
- 英語の用語の扱いと Language Confusion
- プロファイル $\Pi_{\text{Docs}}$ の要素の候補

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [request-docs-mgmt-math.md](../../../.work/waiso-auth/request-docs-mgmt-math.md) | 依頼 |
| [method.md](method.md) | 調査の方法、出典の記録、ドキュメントの形 |
| [docs-standards-evidence.md](evidence/docs-standards-evidence.md) | このドキュメントの出典の記録 |
| [formalization/tree.md](../formalization/tree.md) | プロファイルの組 $\Pi_d$ |
| [translation-terms.md](../../waiso/survey/translation-terms.md) | 重なる WAISO の調査。規定の表現形式、用語の項目 |
| [compliance-checking.md](compliance-checking.md) | 重なる Auth の調査。判定者の分類の方法 |
| [lexical-check.md](../../society/survey/lexical-check.md) | 重なる WASo-JP harness の調査。ジャーゴンの検出 |

## 一般化した問題と結論

waiso-for-docs は、[formalization/tree.md](../formalization/tree.md) の組を出力する。

```math
\Pi_{\text{Docs}} = (\text{Docs},\ \mathrm{Fmt}_{\text{Docs}},\ Y_{\text{Docs}},\ K'_{\text{Docs}},\ \Phi_{\text{Docs}},\ \Delta_{\text{Docs}},\ \Theta^{0}_{\text{Docs}})
```

審査は、ドキュメント $\delta$ が成果物の条件を満たすかを決定する問題に一般化できる。LLM には、プログラムで決定されない規則だけを判定させる（compliance-checking「判定の分担の方法と、誤った指摘の抑え方」）。

1. **型と項目**：15289:2019 は、情報項目の一般の型を 7 個規定する（節「ドキュメントの種類と必要な項目」の表）。箇条 10 は、個別の 70 個の情報項目の内容を規定する。
2. **構造の規則**：Directives Part 2 は、細分箇条を 5 段までとする。1 個だけの細分箇条は禁じ、細分箇条の前に置く段落（hanging paragraph）は避けるとする。どれもプログラムで判定できる。
3. **成熟度**：ISO 7200 は、表題欄の項目の一つに「Document status」（5.3.8）を置く。WASo-organize-harness（以下、organize）は成熟度の列 $\mathcal{M}_\mu$ を有する。
4. **LLM のレビュー**：GPT-4 は、チェックリストの判定で 86.6 % 正しかった。誤りを追加した論文 13 本では、7 本で誤りを検出した。
5. **Language Confusion**：Command R Base に例を 5 個示した条件では、全ての行が正しい言語である応答の割合が、86.2 % から 99.0 % に上がった。

## 規格の一覧

ISO の規格の版と段階は、ISO のオープンデータ（2026-11-25 更新）で 2026-11-28 に確認した。段階の番号は、ISO の 4 桁の値（60.60 は発行）である。iso.org の規格のページは、2026-11-28 にボットの検証の画面を返した。そのため、価格は以前の調査で確認した値だけを記載する。

| 群 | 規格 | 版、ページ | 段階 | 価格（確認日） |
|---|---|---|---|---|
| 構成と内容 | ISO/IEC/IEEE 15289 | 第 4 版 2019、73 | 90.92。DIS（第 5 版）が 40.00 | CHF 204（11-21） |
| 構成と内容 | ISO/IEC/IEEE 26511 | 第 2 版 2018、77 | 90.92。CD が進行中 | 未確認 |
| 構成と内容 | ISO/IEC/IEEE 26512 | 第 3 版 2026-08、24 | 60.60 | 未確認 |
| 構成と内容 | ISO/IEC/IEEE 26513 | 第 1 版 2017、40 | 90.92。第 2 版が 60.00 | 未確認 |
| 構成と内容 | ISO/IEC/IEEE 26514、26515 | 2022、64。2018、22 | 60.60、90.93 | CHF 204、135（11-24） |
| 構成と内容 | IEC/IEEE 82079-1 | 第 2.0 版 2019-05、130 | 安定日 2026。第 3 版が CD | CHF 380（11-28） |
| 文の書き方 | ISO 24495-1 | 第 1 版 2023、14 | 60.60 | 未確認 |
| 文の書き方 | ASD-STE100 | Issue 9、2025-01 | 有効 | 申込みで無料 |
| 文の書き方 | Directives Part 2 | 第 9 版 2021 | 有効 | 本文を公開 |
| 文の書き方 | JIS Z 8301 | 2019、150 | 2024-06-20 確認 | 7,590 円（11-28） |
| 構成と参照 | ISO 2145、214、7144 | 1978、1976、1986 | 90.93 | 未確認 |
| 構成と参照 | ISO 690 | 第 4 版 2021、160 | 90.60 | 未確認 |
| 構成と参照 | ISO 999 | 第 2 版 1996、47 | 90.92。FDIS が 50.00 | 未確認 |
| 用語 | ISO 704、1087 | 2022、80。2019、38 | 60.60、90.93 | 未確認 |
| 用語 | ISO 10241-1、30042 | 2011、57。2019、43 | 90.93、90.92 | 未確認 |
| 形式 | DocBook 5.2 | OASIS Standard 2024-02-06 | 有効 | 本文を公開 |
| 形式 | DITA 1.3 | 承認済みの正誤を含む OASIS Standard 2018-06-19 | 有効。2.0 の公開先は 404 | 本文を公開 |
| 形式 | S1000D | Issue 6 | 有効 | 規約に同意して入手 |
| 形式 | Diátaxis | Web サイト | なし | 本文を公開 |

入手の手続で分類すると、次のとおりである。

- **本文が無料**：Directives Part 2、DocBook 5.2、DITA 1.3、Diátaxis、S1000D（利用規約への同意が必要である。）
- **0 円で手続が必要な規格**：ASD-STE100（申込みのフォーム）。ISO/IEC/IEEE 24765 は ISO の販売サイトで CHF 0 である（[software-standards.md](software-standards.md)「規格の一覧」）。

ASD-STE100 の配布元は、個別の利用の許可を与えないと告知する。告知は、内容を使用する者が自分の判断と責任で使用するとする。

JIS は 2 本だけ確認した。JIS Z 8301:2019 は JSA のページで確認した。JIS X 0171:2020 は、15289:2017 に一致（IDT）で対応する（[purchase.md](../../sources/standards/purchase.md)、2026-11-21）。現行の 15289:2019 は、その次の版である。JISC は HTTP 502 を返した。この調査では、途中から JSA の Web サイトに接続できなくなった。ほかの JIS は未確認である。

- 本文を参照したもの：Directives Part 2:2021（6.4、22.3）、DocBook 5.2 の表紙
- 本文の一部を参照したもの：15289:2019 と 26514:2022 の試し読み（目次、箇条 1〜3）
- 書誌と要旨を参照したもの：
  - ISO のオープンデータにある 17 本の書誌
  - IEC の 82079-1 のページ、JSA の JIS Z 8301 のページ
  - ASD-STE100 の配布のページ、OASIS と S1000D のページ

## ドキュメントの種類と必要な項目

この節の結論は、必須の項目の欠落と箇条の構造を、プログラムで判定できることである。

型の集合は、出典で次の三通りに分かれる。

| 出典 | 型 |
|---|---|
| 15289:2019 の箇条 7 | 記述、計画、方針、手順、報告、要求、仕様（ほかに箇条 9 の記録） |
| 26514:2022 の箇条 8 | 概念、手順の指示、参照、トラブルシューティング、エラーメッセージ、API、FAQ |
| Diátaxis | チュートリアル、ハウツーガイド、参照、説明 |

Directives Part 2 の表 2 は、規格の大きな区分ごとに、必須、任意、条件付を規定する。必須の区分は次の五つである。

- 題名
- まえがき
- 適用範囲
- 引用規格
- 用語と定義

型 $y$ の必須の項目の集合を $R(y)$、$\delta$ の見出しの集合を $S(\delta)$ と記載する。欠落は次の集合で数えられる（仮説）。

```math
\mathrm{miss}(\delta) = R(y(\delta)) \setminus S(\delta)
```

22.3 の規則は、見出しの木 $H(\delta)$ の述語になる。記号の意味は次のとおりである。

- $\mathrm{depth}(h)$：細分の段の数
- $\mathrm{ch}(h)$：細分箇条の集合
- $\mathrm{hang}(h)$：細分箇条の前にある段落の数

```math
\psi_{\mathrm{num}}(\delta) \iff \forall h \in H(\delta):\ \mathrm{depth}(h) \le 5 \ \land\ \lvert \mathrm{ch}(h) \rvert \ne 1 \ \land\ \bigl(\mathrm{ch}(h) = \emptyset \lor \mathrm{hang}(h) = 0\bigr)
```

箇条 5 の下の 5.1.1.1.1.1 は、細分の 5 段目である。

まとめると、規格の起草の規則は、欠落と構造を、プログラムが判定できる形に規定する。15289 が各型に規定する一般の内容（7.2〜7.8）は、試し読みの範囲外にあるので参照していない。

## メモ書きと成果物を区別する条件

この節の結論は、成果物の条件を、式 $\mathrm{deliv}(\delta)$ でプログラムが判定できることである。

ISO 7200 は、表題欄の項目の一つに「Document status」（5.3.8）を置く。この項目の値は試し読みの外にある。organize は、成果物の成熟度を $\mathcal{M}_\mu = (\text{Initial}, \text{Preliminary}, \text{Baseline}, \text{Updated}, \text{Final})$ の順に進める。26511 の要旨は、管理者の活動に次の二つを挙げる。

- 情報のレビューと試験
- 品質の評価と、工程の成熟度の評価

成果物の条件を、次の三つから式に置く（仮説）。

- ISO 7200 の状態
- organize の成熟度
- 26511 のレビュー

記号の意味は次のとおりである。

- $\mu^{*}(\delta, k)$：レビュー $k$ で求める成熟度
- $k^{*}$：今の工程を完了するレビュー（[review.md](../formalization/review.md)「成熟度で変わる判定者」の $k^{*}_d$）
- $\mathrm{rev}(\delta)$：レビューの記録の集合

```math
\mathrm{deliv}(\delta) \iff \mu(\delta) \succeq \mu^{*}(\delta, k^{*}) \ \land\ \mathrm{miss}(\delta) = \emptyset \ \land\ \mathrm{rev}(\delta) \ne \emptyset
```

メモ書きは、$\mathrm{deliv}(\delta)$ が偽になるドキュメントである。3 個の項は、どれもプログラムで判定できる。

## プログラムで測定できる量とツール

この節の結論は二つある。文の形とリンクは、既存のツールで判定できる。和文の読みやすさの式には、しきい値がない。

| 量 | 式か条件 | しきい値の候補と出典 | ツール（ライセンス、版） |
|---|---|---|---|
| 文の長さ | 1 文の文字数 | 100 文字（厳しくするなら 90） | textlint 16.1.3、preset-ja-technical-writing 12.1.0（MIT） |
| 読点の数 | 1 文の読点 | 3 | 同上 |
| 漢字の連続 | 連続する漢字の数 | 6 | 同上 |
| 和文の読みやすさ | $X$（次の式） | 出典にしきい値なし | jReadability |
| 英文の読みやすさ | Flesch–Kincaid の学年 | 8 は Vale のドキュメントの例 | Vale 3.29.0（MIT） |
| リンク | 切れたリンクの数 | 0（仮説） | lychee 0.24.2（Apache-2.0） |
| 箇条の構造 | $\psi_{\mathrm{num}}$ | Directives 22.3 | 未確認 |

Lee の式（日本語教育のための 6 段階）と、Vale の例の式は、次のとおりである。

```math
X = -0.056\,\bar\ell - 0.126\,r_{\text{漢語}} - 0.042\,r_{\text{和語}} - 0.145\,r_{\text{動詞}} - 0.044\,r_{\text{助詞}} + 11.724, \qquad
\mathrm{FK} = 0.39\,\frac{\text{words}}{\text{sentences}} + 11.8\,\frac{\text{syllables}}{\text{words}} - 15.59
```

$\bar\ell$ は平均文長、$r$ は語の比率である。$X$ の決定係数は $R^2 = 0.896$ であった。用語の一貫性は、$\delta$ に出る原語の集合 $T_\delta$ と、原語 $t$ に割り当てた訳語の集合 $J_\delta(t)$ で数えられる（仮説）。WMT の一貫性の指標も、0〜1 で同じ向きの値をとる（[translation-terms.md](../../waiso/survey/translation-terms.md)「用語集を与えた LLM の翻訳」）。

```math
\mathrm{cons}(\delta) = \frac{\lvert \{\, t \in T_\delta : \lvert J_\delta(t) \rvert = 1 \,\} \rvert}{\lvert T_\delta \rvert}
```

まとめると、文の形とリンクは、既存のツールの値で判定できる。箇条の構造を判定するツールは、まだ確認していない。和文の読みやすさの式には、出典のしきい値がない。英文の 8 は、Vale のドキュメントにある例の値である。

- 本文を参照したもの：[textlint のプリセットの README](https://github.com/textlint-ja/textlint-rule-preset-ja-technical-writing)、[Vale の metric](https://vale.sh/docs/checks/metric)
- 本文の一部を参照したもの：[Lee の科研費の報告書](https://kaken.nii.ac.jp/en/file/KAKENHI-PROJECT-25370573/25370573seika.pdf)（研究成果の概要）
- 書誌と要旨を参照したもの：GitHub の各ツールのリリースとライセンス

## LLM によるドキュメントのレビューの精度

この節の結論は二つある。LLM は、答えの定まった質問で高い正解率を示した。抄録の優劣の判定では、10 組のうち 6 組で誤った。

| 研究 | 設定 | 結果 |
|---|---|---|
| Liang ら 2024 | GPT-4 が論文の講評に記載した指摘と、人の査読者の指摘の重なり | Nature 系 15 誌（3,096 本）で 30.85 %、ICLR（1,709 本）で 39.23 %。人と人では 28.58 % と 35.25 % |
| Liu・Shah 2023 | GPT-4 に論文の誤りとチェックリストを判定させた | 誤りを追加した 13 本のうち 7 本で発見。チェックリストの 119 組で正解率 86.6 %。抄録の対 10 組のうち 6 組で優劣を誤った |

Liu・Shah によると、誤りを探す具体的な質問で指示すると、レビューを記載させる指示よりも成績が良かった。

まとめると、LLM は、答えが定まった質問（チェックリストの質問）の判定で、86.6 % の正解率を示した。抄録の優劣の判定では、10 組のうち 6 組で誤った。

- 本文の一部を参照したもの：[Liang ら](https://arxiv.org/abs/2310.01783)（要旨）、[Liu・Shah](https://arxiv.org/abs/2306.00622)（要旨と 1 章）

## 英語の用語と Language Confusion

この節の結論は二つある。Language Confusion は、合格率で測定できる。また、例示などで減る。

Marchisio ら（2024）は、15 言語で LCB を作成した。行は fastText で言語を判定し、語は英語の辞書で判定する。応答の集合 $R$、行の誤りを含む応答 $E_L$、語の誤りを含む応答 $E_W$ で、合格率は次のとおりである。

```math
\mathrm{LPR} = \frac{\lvert R \setminus E_L \rvert}{\lvert R \rvert}, \qquad
\mathrm{WPR} = \frac{\lvert (R \setminus E_L) \setminus E_W \rvert}{\lvert R \setminus E_L \rvert}
```

LCB は、自然な混在の誤検出を避けるため、大文字を先頭に有する語を、語の判定の辞書から外した。論文は、日本語のユーザーが英語の頭字語（AI など）を使用する例を挙げる。

| 条件 | 結果 |
|---|---|
| 単言語、Command と GPT | LPR 98.6〜99.3 % |
| 単言語、Llama 2、3 と Mistral | LPR 48.3〜73.0 % |
| 言語を指定する文をプロンプトの中に埋め込む（Command R） | LPR 69 %。独立した指示では約 85 % |
| 温度 $T = 1$（Command R、単言語） | WPR の平均 83.5 %、日本語 72.0 % |
| Command R Base に 5-shot | LPR は単言語 86.2 → 99.0 %、言語をまたぐ生成 1.1 → 95.0 % |
| 多言語のデータ 10 % を混ぜた SFT（Command R Base） | 単言語の LPR 86.2 → 98.3 % |

公用文作成の考え方（2022）は、外来語を次の四通りに扱う。

- 日本語に十分定着した語は、そのまま使用する。
- 日常の漢語や和語に言い換える。
- 言い換えにくい語には、説明を付ける。
- 定着する途上の語は、使い方を工夫する。

LCB の語の判定と、外来語の扱いから、用語集 $G$ にない小文字の英単語を計数するテストを置く（仮説）。$D_{\mathrm{en}}$ は英語の辞書である。

```math
E(\delta) = \{\, w \in \mathrm{words}(\delta) : w \in D_{\mathrm{en}},\ w \text{ は小文字で始まる},\ w \notin G \,\}, \qquad
\psi_{\mathrm{LC}}(\delta) \iff E(\delta) = \emptyset
```

まとめると、Language Confusion は次の三つで減った。

- 言語の指示を、独立した文で与える
- 例を 5 個示す（5-shot）
- 多言語のデータを混ぜて SFT をする

ISO の用語は $G$ に登録して残せる。

- 本文を参照したもの：[Marchisio ら](https://arxiv.org/abs/2406.20052)（2、3、6 章）、[公用文作成の考え方](../../sources/standards/document-structure/bunkacho-2022-koyobun-kangaekata.pdf)（Ⅱ の 3）

## プロファイルの要素への対応

| 要素 | 候補（仮説） | 根拠 |
|---|---|---|
| $\mathrm{Fmt}_{\text{Docs}}$ | qmd、markdown、TBX の用語集 | 依頼の qmd、ISO 30042 |
| $Y_{\text{Docs}}$ | 15289 の 7 個の型と記録 | 15289 の箇条 7、9 |
| $K'_{\text{Docs}}$ | missing、numbering、sentence、link、terms、language_confusion | 前の節の式とツール |
| $\Phi_{\text{Docs}}$ | SRR〜ORR（ほかの分野と同じ列） | [決定 14、39](../decisions.md) |
| $\Delta_{\text{Docs}}$ | 15289 の箇条 10 の 70 個の情報項目 | 15289 の目次 |
| $\Theta^{0}_{\text{Docs}}$ | 細分の段 $\le 5$、文 $\le 100$ 字、読点 $\le 3$、切れたリンク 0、$\lvert\mathrm{miss}\rvert = 0$、$\lvert E \rvert = 0$ | Directives、textlint |

既にある Auth の型と検査との重なりは、次のとおりである。

- $Y_0 = \{\text{ドキュメント},\ \text{要求仕様}\}$ は全ての分野の型である。15289 の「仕様」と「要求」は、要求仕様と重なる。
- $K_0$ の doctype は、ISO 29845 でドキュメントの型を検査する。titleblock は、ISO 7200 で表題欄の項目を検査する。Document status の項目の検査は、titleblock に追加できる（仮説）。
- SW の $Y_{\text{SW}}$（設計ドキュメント、試験計画など）は、15289 の型の個別の項目である。したがって、Docs の型と SW の型は重なる。$Y_d \cap Y_{d'} = \emptyset$ を保つには、Docs の検査を全ての分野のドキュメントに適用する形が必要である（仮説）。

## 要件との対応

| 要件の項目 | 一般化した問題 | その問題を扱った研究の結果 |
|---|---|---|
| 作成するもの（メモ書きを成果物にしない） | $\mathrm{deliv}(\delta)$ を判定する | 状態の欄、必須の項目、レビューの記録が規格にある |
| 規格 | $\mathcal{S}'_{\text{Docs}}$ を選択する | 本文が無料の規格は 5 本。0 円で手続が必要な規格は 2 本 |
| 一般化（$K'$、$\Theta^{0}$） | プログラムで判定する量としきい値 | 構造は Directives、文の形は textlint にしきい値がある |
| 一般化（判定者の分類の方法） | LLM に任せる範囲 | チェックリストの質問で 86.6 %。抄録の優劣は 10 組のうち 6 組で誤った |
| 作業の順序（英語の用語） | Language Confusion を測定し、減らす | 5-shot で LPR 99.0 %。辞書は大文字の語を外す |

## これから確認する点

| 確認する点 | 手掛かり | 今分かっている範囲 |
|---|---|---|
| ISO の規格の価格と、CHF 0 の規格はどれか | iso.org の規格のページ | ボットの検証で開けなかった |
| 対応する JIS と、対応の種類 | JSA と JISC の詳細ページ | JIS Z 8301 と JIS X 0171 だけ確認した |
| 15289 が 7 個の型に規定する一般の内容は何か | 15289 の 7.2〜7.8（CHF 204） | 型の名前だけを参照した |
| ISO 7200 の Document status の値は何か | 7200 の 5.3.8 | 項目の名前だけを参照した |
| Docs の型を、SW などの型とどう区別するか（ユーザーが決定する。） | tree.md の型の分離、$E_\Pi$ | 15289 の型は SW の項目を含む |
| 和文の読みやすさのしきい値をどこに置くか | jReadability の 6 段階 | 式の値だけで、技術ドキュメントの基準はない |
| 和文の技術ドキュメントで $E(\delta)$ の誤検出はどれだけか | LCB の辞書と用語集 $G$ | LCB の日本語は会話の応答で測定した |
| LLM がドキュメントをレビューするとき、規格の要求ごとに再現率と適合率はどれだけか | Liu・Shah のチェックリストの手順 | 論文の査読で測定した値だけがある |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-28 | 最初の版 |
| 2026-11-30 | 節「変更の履歴」を、ほかの調査の報告と同じく、最後に移した |
