---
name: waiso
description: WAISO の規格のデータを読む。規格の一覧で、規格の版と、対応する日本産業規格（JIS）を確認するときに使う。規格の和訳を読むときにも使う。訳語を用語集で確認するときにも使う。規則の表を読むとき、規則の表に行を追加するときにも使う。規格同士の対応を確認するときにも使う。成果物の審査の手順は、スキル waiso-auth にある。分野ごとの手順は、スキル waiso-for-docs、waiso-for-pcb、waiso-for-cad、waiso-for-design、waiso-for-software、waiso-for-neuralware、waiso-for-management、waiso-for-math にある。
---

# WAISO の規格のデータを読み、規則の表に行を追加する手順

waiso は、WAISO-Auth の依存の木の根である。waiso は、次の規格のデータを持つ。

- 規格の一覧
- 規格の和訳
- 用語集と、規定の種類と文末の形の対応表
- 規則の表
- 規格同士の対応

成果物の審査の手順は、スキル waiso-auth にある。分野ごとの手順は、スキル waiso-for-docs、waiso-for-pcb、waiso-for-cad、waiso-for-design、waiso-for-software、waiso-for-neuralware、waiso-for-management、waiso-for-math にある。

パスは全て、WASo-JP のリポジトリーのルートからの相対パスである。設計の理由は、次のファイルにある。

- docs/waiso/README.md：規格のデータの設計の一覧
- docs/waiso/formalization.md：規格、用語集、規則、規格同士の対応の式
- docs/waiso-auth/formalization/tree.md の「waiso が出すデータと規則の表の行」：waiso がほかの部分に出すデータの型

実装は src/WAISO-harness/waiso にある。サブエージェントは、src/WAISO-harness のファイルを変えない。

## 規格の一覧

1. `waiso_standards()` を呼ぶ。結果には、規格ごとに次の値がある。
   - 群
   - 版
   - 対応する JIS と、対応の種類
   - 無料で入手した原文の数
   - 水準ごとの規則の数（知識／無料／本文）
2. 一覧のソースは、src/WAISO-harness/data/standards.tsv である。無料で入手した原文は、docs/sources/standards/ の下にある。

規格の群は、次の表の分野に属する。分野 0 の規格は、全ての分野で共有する（docs/waiso-auth/decisions.md の決定 15）。

| 群 | 分野 |
|---|---|
| ドキュメントと工程 | 0 |
| 電気技術のドキュメント | PCB |
| プリント基板と組立て | PCB |
| 機械製図 | CAD |
| 製品の幾何特性仕様（GPS） | CAD |
| 製品データ（STEP） | CAD |
| 解析の検証と妥当性確認 | CAD |

規則と用語の水準は、根拠の箇条をどの原文で読んだかを表す。

| 水準 | 根拠の箇条を読んだ原文 |
|---|---|
| 本文 | 規格の本文。CAD では、無料で公開された本文も入る |
| 無料 | 無料で入手した目次、適用範囲、用語と定義 |
| 知識 | なし |

## 規格の和訳

1. 訳文は、docs/md-ref/WAISO-JP/{群}/{規格}/ にある。{群} は、規格の一覧の群（document、electrotechnical、pcb、drawing、gps、product-data、simulation）である。ディレクトリーの名前は、規格の ID を英小文字とハイフンにしたものである（ISO/IEC/IEEE 15288 なら iso-iec-ieee-15288）。
2. 各ディレクトリーの README.md で、訳文のファイルの一覧を読む。1 個のファイルは、1 個のユニットの訳文である。

   | ファイル | ユニット |
   |---|---|
   | toc.qmd | 目次 |
   | foreword-changes.qmd | まえがきの変更点 |
   | 1.qmd、3.1.1.qmd など | 箇条の番号を持つユニット |
   | catalog-abstract.qmd | IEC の販売ページの概要 |
   | toc-01.qmd など | 1,500 語を超えたので複数に分割したユニット |

3. HTML で読むときは、リポジトリーのルートで「quarto render docs/md-ref/WAISO-JP」を実行する。HTML は .work/quarto/WAISO-JP/ に出る。

和訳の手順と、訳す範囲は、docs/waiso/translation.md にある。ユニットの原文は、.work/units/waiso/ にある。

## 用語集と対応表

1. docs/md-ref/WAISO-JP/glossary.md を読む。このファイルは、用語集の索引である。次のことを書いている。
   - 用語集の版
   - 主題ごとの表のファイルの一覧
   - 訳語の選択の方法
   - 列の意味
2. 索引の表から、主題の表のファイル（docs/md-ref/WAISO-JP/glossary/ の下）を選択し、英語の用語の行を探す。行の列の意味は、glossary.md の「列の意味」にある。
3. 規定の種類（要求、推奨、許容、可能）と、日本語の文末の形の対応は、docs/md-ref/WAISO-JP/forms.md にある。

用語集と対応表の版を上げるのは、人間が承認する操作である。

## 規則の表

1. 規則の表は、docs/waiso/rules/ の .md のファイルにある。ファイルの一覧と、規格の群は、docs/waiso/rules/README.md の「ファイルの一覧」にある。
2. 表の列の意味を、docs/waiso/rules/README.md の「表の形」で確認する。列は 13 個あり、判定者、分野、重大、件数の 4 列は WAISO-Auth で追加した列である。
3. 規則の承認の状態は、表に書かない。状態は waiso-auth が持つ。状態は `waiso_rules(standard, state)` で読む（スキル waiso-auth）。
4. 表に行を追加するときは、docs/waiso/rules/column-values.md（判定者、分野、重大、件数の決定の方法）と、docs/waiso/rules/README.md の「記述の規則」に従う。規則の文は、規格の原文の文をそのまま写す。言い換え、要約、独自の要素の追加をしない。水準が本文か無料の規則で、文が原文のユニットに含まれないと、レビューの強いルールが差し戻す。

表の行が変わると、その規則の状態は「要確認」に戻る。人間が管理 GUI（ブラウザーで開く管理システムの GUI）で再承認するまで、その規則は審査に使われない。

## 規格同士の対応

規格同士の対応は、ある規格の概念が、別の規格かツールのどの概念に当たるかを記録する。1 件の対応の組の形は、docs/waiso/formalization.md の「規格同士の対応」にある。

JIS の訳語の概念と、IEC と ISO の最新版の概念との違いは、用語集の表の「注記」の列にある。JIS との対応の種類（一致を表す IDT（identical）、修正を表す MOD（modified）、古い版、なし）は、`waiso_standards()` の結果にある。
