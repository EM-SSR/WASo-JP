# WAISO の規格の和訳の手順

## 範囲

このドキュメントは、WAISO が使用する規格を和訳する手順を、COGA（W3C の Making Content Usable for People with Cognitive and Learning Disabilities）の和訳と比べて規定する。記号は [formalization.md](formalization.md) の「記号」の表にある。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [formalization.md](formalization.md) | 記号の表と、用語集の規則 |
| [generalization.md](generalization.md) | 要件ごとの帰結 |
| [decisions.md](decisions.md)、[WAISO-Auth の決定](../waiso-auth/decisions.md) | 訳す範囲の決定 |
| [docs/translation/standard/](../translation/standard/README.md) | COGA の和訳の手順 |
| [translation-unit-counts.md](translation-unit-counts.md) | 規格ごとのユニットの数と語数 |
| [tools/segment/README.md](../../tools/segment/README.md) | 原文をユニットとバッチに分割するスクリプト |
| [translation-docs-management-math.md](translation-docs-management-math.md) | ドキュメント（Docs）、マネジメント（MG）、数学（Math）の規格について、原文の範囲と、テストと規則が根拠にする節 |

## COGA の手順から変える点

和訳は、COGA の手順（[docs/translation/standard/](../translation/standard/README.md)）を次の点で変えて使用する（[generalization.md](generalization.md)「要件ごとの帰結」）。

| 点 | 規格の和訳 |
|---|---|
| ユニット | 箇条の番号で区切る。ユニットの ID は箇条の番号にする。18 本の規格で箇条の番号がない部分の ID は、この表の下に記載した |
| 範囲 | 2026-11-21 の決定（[決定](decisions.md) 8、9）で、無料で参照できる範囲を訳す。Docs、MG、Math の規格では、購入した本文からも原文のユニットを作成する。これらの規格の和訳は、既定では作成しない（WAISO-Auth の決定 64）。規格ごとの範囲は、次の 3 個の節にある。<br>・18 本の規格で発行元ごとに訳す範囲<br>・機械の規格と 3 分野の規格の訳す範囲<br>・Docs、MG、Math の規格の原文の範囲 |
| 順序 | $T$ と $V$ を先に作成して版を固定し、その後にユニットを訳す |
| 規定の種類 | 訳文の各文で、規定の種類（要求、推奨、許容、可能）を原文の文と同じにする：$\kappa(j(x)) = \kappa(x)$。$j(x)$ は原文の文 $x$ の訳文である |
| 用語の提供の方法 | ライターには、ユニットに出る語の項目 $T\vert_u$ だけを提供する |
| 形式 | 訳文は docs/md-ref/WAISO-JP/ に qmd（Quarto の Markdown）で置き、Quarto で描画する |

箇条の番号がない部分のユニットの ID は、次のとおりである。

| 部分 | ID |
|---|---|
| 目次 | toc |
| まえがきの変更点 | foreword-changes |
| IEC の販売ページの概要 | catalog-abstract |

3 分野の規格の、全文が無料の資料には、箇条の番号を有しない部分がある。例は、Web Content Accessibility Guidelines（WCAG）2.2 の abstract と、EBU R 128 の definitions である。その部分の ID は、[tools/segment/profile-standards.md](../../tools/segment/profile-standards.md) の表にある。

## 18 本の規格で発行元ごとに訳す範囲

発行元ごとに、訳す範囲は次のとおりである。

- ISO と ISO/IEC/IEEE の 5 本は、プレビューの次の部分を訳す。用語と定義は、プレビューに定義まで表示された項だけである。
  - 目次
  - まえがきの変更点。前の版を置き換えたことを記載した段落と、変更点の一覧を訳す。一覧がない規格では、変更点を記載した段落を訳す。ISO 29845 には、この部分の原文がない。
  - 適用範囲
  - 用語と定義
- IEC の 4 本は、販売ページの概要（適用範囲の要約）だけを訳す。無料プレビューの PDF は、配信元のサーバーが 403 を返したので取得できなかった（[documentation の README](../sources/standards/electronics/documentation/README.md)）。
- IPC の 9 本は、目次と、本文の最初の 1 ページにある箇条 1 を訳す。本文の 1 ページ目が箇条 1 の途中で切れる規格では、1 ページ目にある部分までを訳す。
- 日本語の原文がある JIS（日本産業規格）の規格（JIS C 0617 など）は、訳さない。その原文は、$T$ の訳語の根拠に使用する。

## 機械の規格と 3 分野の規格の訳す範囲

機械の規格と、3 分野（デザイン、ソフトウェア、ニューラルウェア）の規格と資料の訳す範囲は、次のとおりである。

- 機械の規格では、tools/segment/mechanical.py がユニットにした部分を訳す。分割の方法は、[tools/segment/README.md](../../tools/segment/README.md) の「機械の規格」の節にある。ユニットにした部分は、原文の形ごとに次のとおりである。
  - PDF の全文（NASA-STD-7009B、FDA の 2 本、CAx-IF の 4 本）：全文を訳す。NASA-STD-7009B の全文と、FDA の 2 本の全文を訳すことは、[WAISO-Auth の決定](../waiso-auth/decisions.md)の 25 で決定した。
  - ISO のプレビュー：上の ISO の 5 本と同じ部分
  - ISO 10303 の 3 本のカタログのページ：Abstract の節
  - ASME と NAFEMS の販売ページと、ASME の目次だけの PDF：概要と目次
- 3 分野の規格と資料は、[WAISO-Auth の決定](../waiso-auth/decisions.md)の 48 の範囲を訳す。有料の ISO の規格では、上の ISO の 5 本と同じ部分を訳す。全文が無料の資料では、次の部分を訳す。
  - 目次
  - 適用範囲
  - 用語と定義
  - 検査と規則が根拠にする節

## Docs、MG、Math の規格の原文の範囲

ドキュメント（Docs）、マネジメント（MG）、数学（Math）の 3 個のプロファイルの規格（[WAISO-Auth の決定](../waiso-auth/decisions.md) 49〜52、66）では、次の部分を原文のユニットにする。

- 目次
- 適用範囲
- 用語と定義
- 検査と規則が根拠にする節

根拠にする節の一覧と、ユニットにしない規格と節は、[Docs、MG、Math の規格の原文の範囲](translation-docs-management-math.md)にある。和訳は、既定では作成しない（決定 64）。決定 52 で購入した本文のユニットは、docs/md-ref/WAISO-JP/{群}/{規格}/ に置く（決定 64）。

## 訳文と用語集のディレクトリー構成

訳文は、規格ごとのディレクトリーに、1 ユニットを 1 ファイルで置く。ファイル名はユニットの ID である。

```
docs/md-ref/WAISO-JP/
├─ _quarto.yml                 Quarto の設定
├─ glossary.md                 用語集 T の索引（対象の語、訳語の選び方、列の意味、バージョン）
├─ glossary/                   用語集 T の表（バージョン 2 から主題ごとに分けた。一覧は glossary.md）
├─ forms.md                    規定の種類と文末の形の対応表 V
└─ {群}/{規格}/                群（standards.tsv の group）ごとの、規格ごとの訳文
   ├─ toc.qmd                  目次
   ├─ foreword-changes.qmd     まえがきの変更点
   ├─ 1.qmd                    適用範囲
   ├─ 3.1.1.qmd                用語と定義の 1 項目
   ├─ catalog-abstract.qmd     IEC の販売ページの概要
   └─ 3.1.1.en.md              購入した本文の原文のユニット
```

- {規格} は、規格の ID を英小文字とハイフンにしたものである（ISO/IEC/IEEE 15288 なら iso-iec-ieee-15288）。{群} は、src/WAISO-harness/data/standards.tsv の group の列の値（document、pcb、drawing など）である。
- 1,500 語を超えたので複数に分割したユニット（toc#01 など）は、ID の「#」を「-」にしたファイル名（toc-01.qmd）にする。分割したユニットのためにディレクトリーは増やさない。
- {規格} の直下の要素が 32 個を超えるときは（構造の規則 D-2）、訳文を次のディレクトリーに分け、各ディレクトリーに README.md を置く。
  - 表紙と目次：front-matter/
  - 箇条 N：clause-N/
  - 附属書 X：annex-x/
- 箇条 N のディレクトリーの直下の要素も 32 個を超えるときは、細分箇条 N.M ごとの clause-N-M/ に分割する。細分箇条を有しない用語の項が並ぶときは、項の番号の範囲ごとの clause-N-entries-a-b/ に分割する。ASD-STE100 の Part 1 は、節 N ごとの section-N/ に分割する。分割の方法の詳細は、[tools/segment/docs-management-math-standards.md](../../tools/segment/docs-management-math-standards.md) にある。
- FDA-2013-D-1530 の箇条は、ローマ数字の節（I、II など）と付録（Appendix）である。箇条 N と附属書 X の形に該当しないので、例外として、本文の節を sections/、付録を appendices/ に分割した。
- ユニットの原文は .work/units/waiso/ にある。原文のファイルの名前は、拡張子が .md である点を除いて訳文と同じである。
- 決定 52 で購入した本文のユニットの原文は、訳文と同じ {群}/{規格}/ のディレクトリーにある（決定 64）。ファイルの名前は、訳文の名前の拡張子 .qmd を .en.md にしたものである。Quarto は .md のファイルも HTML に描画するので、訳文の HTML と名前が重ならないように、拡張子を .en.md にした。

## 訳文のファイルの先頭のヘッダー

訳文の qmd の先頭には、pagetitle を記載した YAML のヘッダーを置く。pagetitle は「規格の名前 箇条の番号と見出し」で、HTML の題名になる。ユニットの ID などを記載した HTML コメントは、ヘッダーの後に置く。

## 作業の順序

1. tools/segment/standards.py で、原文をユニットとバッチに分割する。
2. 用語集 $T$ を作成する。用語集を作成するサブエージェントが、用語と定義のバッチから項目を取り出し、formalization.md の「用語集」の規則で訳語を選択する。standards.py は、1 規格の用語と定義のユニットを 1 バッチにまとめる。ただし、用語と定義が 4,000 語を超える規格では、2 個以上のバッチに分割する。18 本の用語と定義は、6 バッチ（82 ユニット）である。機械の規格と 3 分野の規格の用語と定義のバッチも、同じ手順で使用する。IEC の 4 本は用語と定義を入手していないので、$T$ に IEC の規格の項目は入らない。
3. 対応表 $V$ を作成する。$T$ とは別のサブエージェントが、ISO/IEC Directives Part 2 の箇条 7 と JIS Z 8301 の形から作成する（[先行研究](survey/translation-terms.md)の「規定の表現形式の対応」）。2 と 3 は、同時に進めてよい。
4. $T$ と $V$ をレビューし、$T$ のバージョンと $V$ の版を固定する。固定した後に、$T$ のバージョンか $V$ の版を上げるのは、人間が承認する操作である（$H_{\mathrm{ap}}$）。
5. バッチごとに訳す。ライターには、ユニットに出る語の項目 $T\vert_u$ と、$V$ を提供する。レビューは、COGA と同じ手順で行う（[レビュー](../translation/standard/review.md)）。
6. 訳文を docs/md-ref/WAISO-JP/ に置き、「検査」の節の項目を確認する。

## ユニットの数と語数

規格ごとのユニットの数、語数、バッチの数は、[WAISO の規格の原文を分割した結果の一覧](translation-unit-counts.md)にある。次の 5 個の表がある。

- 18 本の規格
- 機械の規格
- デザインの規格
- ソフトウェアの規格
- ニューラルウェアの規格と資料

Docs、MG、Math の規格の 3 個の表は、[Docs、MG、Math の規格の原文を分割した結果の一覧](translation-unit-counts-docs-management-math.md)にある。

## 検査

COGA の和訳のテストの項目（[和訳の手順の定式化](../translation/standard/formalization.md)の「テストの項目」）を、規格の和訳に合わせて書き換え、規定の種類の項目を追加する。記号は次のとおりである。

- $U(s)$：規格 $s$ のユニットの列
- $R(s)$：$s$ の無料の原文から取り出した範囲
- $\lvert u \rvert$：ユニット $u$ の原文の語数
- $j(u)$：$u$ の訳文

| 項目 | 式 | 確認の方法 |
|---|---|---|
| 原文を全て含む | $\forall s \in \mathcal{S}:\ \sum_{u \in U(s)} \lvert u \rvert = \lvert R(s) \rvert$ | standards.py が、取り出した範囲ごとに語数を比べる |
| 形が同じ | $\forall u:\ n_{\mathrm{par}}(j(u)) = n_{\mathrm{par}}(u),\ n_{\mathrm{item}}(j(u)) = n_{\mathrm{item}}(u),\ n_{\mathrm{note}}(j(u)) = n_{\mathrm{note}}(u)$ | 段落、箇条、注記と例の数を計数する。注記と例は、行頭が NOTE、Note、EXAMPLE のどれかを先頭に有する段落である。目次では、項目の数を箇条の数として比べる |
| 訳語がそろう | $\forall t \in T,\ \forall u:\ \mathrm{en}(t) \in u \Rightarrow \mathrm{ja}(t) \in j(u)$ | 用語ごとに検索し、例外はログと照らす |
| 規定の種類が同じ | $\forall u,\ \forall x \in u:\ \kappa(j(x)) = \kappa(x)$ | 原文の文を、$V$ が規定の種類ごとに挙げた助動詞（shall、should、may、can）で分け、訳文の文末を $V$ の形と照らす |
| レビューが済んでいる | $\forall u:\ E_{k^{*}}(u) = \emptyset$、又は $E_4(u)$ の全件をメインエージェントが確認したログがある | ログを参照する |
| 原文の写しが正しい | $\forall u:\ \mathrm{norm}(u) = \mathrm{norm}(\text{原文の PDF かページの該当箇所})$ | IPC の PDF から抜き出した文字には、崩れ（U+FFFD、「!%>」）がある。崩れを除いた箇所と目次の項目の区切りを、PDF の画像と照らす |
| ファイルの対応 | $u \mapsto (\text{訳文のファイル},\ \text{原文のファイルと行の範囲})$ が単射で、全ての $u$ がどれかのファイルに入る | standards.py が、同じパスに記載するユニットがあれば停止する。原文の行は、units.jsonl の source の列で引く |

COGA のテストの項目「書き起こしが正しい」は、レビューのルールに使用する「公用文作成の考え方」の書き起こしを確認する項目である。規格の和訳のレビューも、同じ書き起こしを使用する。この書き起こしは、COGA の和訳で確認済みである。そのため、規格の和訳ではこの項目を再確認しない。代わりに、規格の原文の写しを確認する項目「原文の写しが正しい」を置いた。

tools/check/terms.py は、項目「訳語がそろう」を確認する。terms.py は、訳文のファイル名をユニットの ID として、原文と訳文を組にする。訳文を front-matter/ などのディレクトリーに分割したときも、同じく組にする。`--glossary` に glossary.md を指定すると、terms.py は、glossary.md からリンクした glossary/ の表も参照する。

項目「原文を全て含む」と「ファイルの対応」は、和訳の前に tools/segment/standards.py の実行で確認した。その結果は、[WAISO の規格の原文を分割した結果の一覧](translation-unit-counts.md)の「切り分けのテストの結果」の節にある。

## 訳語の外れを例外として記載する手順

用語集の訳語で訳さない箇所は、テスト「訳語がそろう」で外れとして出る。例えば、機関の名前の一部に出る Organization は、用語集が organization に割り当てた訳語「組織」で訳さず、その機関が使用する日本語の名前で訳す（[glossary/lifecycle.md](../md-ref/WAISO-JP/glossary/lifecycle.md) の organization の行）。IPC-2611 の目次 2.3（原文は International Organization of Standardization）は、「国際標準化機構」と訳したので、外れとして出る。

このような箇所では、検査の規則を変えずに、次の手順で扱う。

1. 和訳のライターは、外れの箇所を、docs/waiso/log/terms/{群}/terms-{規格}.json に例外として記載する。{群} は、規格の standards.tsv の group の値である。ログのパスと訳文のディレクトリーで、{群} と {規格} は同じ値である。例外の項目には、次のキーを記載する。
   - en：英語
   - ja：訳語
   - unit：ユニットの ID
   - exception：true
   - reason：理由
2. テスト「訳語がそろう」は、terms.py が出力した外れを、このログの例外と照らす。ログに例外として記載した箇所は、外れとして扱わない。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-29 | 変更の履歴の節を追加した。範囲と参照するドキュメントの節を追加した |
| 2026-11-29 | 節「Docs、MG、Math の規格の原文の範囲」を追加した。表「COGA の手順から変える点」の範囲の行に、この節を追加した。根拠にする節の一覧を、translation-docs-management-math.md に置いた。ディレクトリー構成に、購入した本文の原文のユニット（.en.md）を追加した。レビューの指摘に従い、節「訳文のファイルの書き方」の題名を「訳文のファイルの先頭のヘッダー」にし、ログのパスの {群} と {規格} を指す文を修正した |
| 2026-11-29 | 節「ユニットの数と語数」に、Docs、MG、Math の規格の表を置いたファイル translation-unit-counts-docs-management-math.md を追加した。レビューの指摘に従い、用語集 $T$ の改訂を「バージョン」、対応表 $V$ の改訂を「版」と区別して記述した。原文のユニットと和訳の既定を記載した範囲の行の文を、2 文に分割した |
