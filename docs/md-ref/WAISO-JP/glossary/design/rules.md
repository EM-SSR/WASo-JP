# Design の用語の表の決め方

このファイルには、Design の 4 本の表に共通する決め方を書く。用語集の全体の決め方は、[WAISO-JP の用語集](../../glossary.md)に書いた。

## 表のファイル

Design の 28 本の規格と資料の用語は、4 本の表のファイルに分けた。表のファイルは、[README.md](README.md) に挙げた。

## 行の水準

用語と定義のユニット（.work/units/waiso/units.jsonl の kind が terms のユニット）に、定義まで出た用語の行は、水準を「無料」にした。題名や適用範囲から足した、定義を読んでいない用語の行は、水準を「知識」にした。

## 英語の列の括弧

英語の列の括弧は、[drawing.md](../drawing.md) と同じく、ほかの規格で別の意味でも使う英語に付けた。括弧の中は、概念を区別するための説明である。tools/check/terms.py は、括弧の付いた英語を原文から探さない。

次の 12 行の英語は、既にある規格の訳文で、別の意味でも使われていた。例えば、米国食品医薬品局（FDA）のガイダンスの effectiveness は医療機器の有効性を、modality は画像診断の方式を指す。括弧がないと、terms.py は、既にある訳文に 43 件の外れを出した。そのため、この 12 行の英語に括弧を付けた。

- [ergonomics.md](ergonomics.md)：effectiveness、satisfaction、goal、accessibility、modality、medium と media、highlighting、prototype、function description、selection
- [color-symbols.md](color-symbols.md)：hazard、determinant

用語集のバージョン 6 では、次の 7 行の英語に括弧を付けた。label と list は、用語集のほかのファイルに、同じ英語の別の概念の行がある。ほかの 5 行は、括弧がないと、terms.py が既にある訳文に 24 件の外れを出した語である。外れの多くは、訳文がその語を別の意味に使った箇所である。

- [ergonomics.md](ergonomics.md)：label（ユーザーインターフェース要素の見出し）、list（表示の項目の並び）、legibility（文字か記号を識別できる能力）、table（並べて示したデータ）、translation（アイコンの言語の版）、variations（アイコンの表現の変え方）
- [color-symbols.md](color-symbols.md)：target audience（製品安全ラベルの対象者）

## JIS の訳語の確かめ方

訳語は、WAISO の[決定](../../../../waiso/decisions.md) 10 で選んだ。JIS の訳語がある語では、JIS の訳語を優先した。

対応する JIS は、確認できていない。2026-11-24 の調査では、日本規格協会（JSA）と日本産業標準調査会（JISC）のサイトに接続できなかった（[design-standards.md](../../../../waiso-auth/survey/design-standards.md)）。そのため、根拠の列に「JIS Z 8521 の訳語に合わせた」のように書いた行には、その JIS で使われている訳語を、知識で当てた。JIS の本文とは照らしていないので、根拠を「新規」にした。JIS の本文を読んだら、訳語と概念を照らし直す。

## WCAG 2.2 の訳語

WCAG 2.2 の用語は、ウェブアクセシビリティ基盤委員会（WAIC）による WCAG 2.2 の訳の、用語集の見出し語を使った。COGA（W3C の Making Content Usable for People with Cognitive and Learning Disabilities）の用語集（[docs/md-ref/glossary.md](../../../glossary.md)）と同じ選び方である。WAIC の訳語は、2026-11-25 に https://waic.jp/translations/WCAG22/ の用語集で読んだ。外来語の語末の長音は、WASo-JP の表記（[review.md](../../../../translation/standard/review.md) の「ルール」の表）に合わせて付けた。WCAG 2.0 を基にした JIS X 8341-3:2016 の訳語は、確認していない。
