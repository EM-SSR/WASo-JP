# cad-product-data-unicode の規則の表（PMI の等価な Unicode 文字列）

CAx-IF（CAx Implementor Forum）の推奨手順 CAx-IF Unicode String 1.0 から立てた規則の表である。表の形と記述の規則は [README.md](../README.md) にある。

製品データの規則は、4 個のファイルに分割した。一つの規格の規則は、一つのファイルにある。

- STEP のファイルの構文と形状の品質：[cad-product-data-step.md](cad-product-data-step.md)
- 形状とアセンブリーの検証用のプロパティー：[cad-product-data-gvp.md](cad-product-data-gvp.md)
- PMI（製品と製造の情報。Product and Manufacturing Information）の表現と表示、保存したビュー、PMI の検証用のプロパティー：[cad-product-data-pmi.md](cad-product-data-pmi.md)
- PMI の等価な Unicode 文字列：このファイル

## 規格と、規則を立てた範囲

| 規格 | 版 | 規則を立てた範囲 |
|---|---|---|
| CAx-IF Unicode String 1.0 | 1.0（2023-04-25） | 文字列を記載する実体と符号化（3.1）、キーワード（3.2）、規定していない記号（3.5）、区画の区切り文字（4.1）、公差記入枠（6.2） |

版は src/WAISO-harness/data/standards.tsv の版である。等価な Unicode 文字列は、PMI の内容を、キーワード、記号、区切り文字で記載した文字列である。送り手は、この文字列を、PMI の検証用のプロパティーとして STEP のファイルに記載する。対象の成果物は 3D モデルである。

## 規則を立てていない範囲

表面性状（箇条 7）と溶接（箇条 8）には、規則を立てていない。アドオン FreeCAD-WAISO が記載する PMI の型は、寸法、幾何公差、データムの 3 個である（[WAISO-Auth の cad/addon.md](../../../waiso-auth/cad/addon.md)）。

## 根拠にした資料と水準

CAx-IF が無料で公開した全文を和訳した（docs/md-ref/WAISO-JP/product-data/cax-if-unicode-string-1-0/）。全文の原文は、原文のユニットとして .work/units/waiso/units.jsonl にある。箇条の番号は、原文の目次で確認した。

規則の列には、根拠の箇条の原文の文を写した。写した文が規定の表現（shall、will など）を含む規則は、水準を本文にした。写した文が規定の表現を含まない規則（WS-38〜WS-42）は、水準を知識にした（README.md「記述の規則」）。その理由は、節「水準が知識の規則の資料」にある。

## 規則の表

| ID | 規格 | 箇条 | 水準 | 範囲 | 対象 | テスト | 規則 | パラメーター | 判定者 | 分野 | 重大 | 件数 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WS-38 | CAx-IF Unicode String 1.0 | 3.1 | 知識 | W' | 3D モデル | なし | In a STEP file, the equivalent Unicode string appears on the description attribute of the descriptive_representation_item entity. | なし | L | CAD | 0 | 3 |
| WS-39 | CAx-IF Unicode String 1.0 | 3.1 | 知識 | W' | 3D モデル | なし | The delimiters \X2\ and \X0\ are used to indicate that 23CA is a Unicode character. | なし | L | CAD | 0 | 3 |
| WS-40 | CAx-IF Unicode String 1.0 | 3.1 | 知識 | W' | 3D モデル | なし | Note that the backslashes for the \w delimiter are ‘escaped’ by having a preceding backslash before them. | なし | L | CAD | 0 | 3 |
| WS-41 | CAx-IF Unicode String 1.0 | 3.2 | 知識 | W' | 3D モデル | なし | These are the keywords for GD&T annotations, welds, and surface finishes. | なし | L | CAD | 0 | 3 |
| WS-42 | CAx-IF Unicode String 1.0 | 4.1 | 知識 | W' | 3D モデル | なし | The is always a compartment delimiter after a keyword. | なし | L | CAD | 0 | 3 |
| WS-43 | CAx-IF Unicode String 1.0 | 3.5 | 本文 | W' | 3D モデル | なし | If an annotation contains symbols which are not handled in this document, the unspecified symbols shall be replaced by a Unicode placeholder character, FFFD | なし | L | CAD | 0 | 3 |
| WS-44 | CAx-IF Unicode String 1.0 | 6.2 | 本文 | W' | 3D モデル | なし | Represents the start of a feature control frame. Each \w following FCF will denote the beginning of the next compartment of the feature control frame. | なし | L | CAD | 0 | 3 |

WS-42 の文の The is は、原文の誤記のまま写した。エディターは、STEP のファイルの DATA 節の descriptive_representation_item を、文字として参照する。

## 判定者、重大、件数の理由

| ID | 判定者の理由 | 重大の理由 | 件数の理由 |
|---|---|---|---|
| WS-38 | 実体の名前と属性は、DATA 節の文字として参照できる。 | なし | 違う実体に記載した文字列が多いと、[cad-drawing.md](cad-drawing.md) の WM-33 の比較から漏れる。 |
| WS-39 | 記号の符号化は、DATA 節の文字として参照できる。 | なし | 符号化の誤りが多いと、受け手は記号を誤読する。 |
| WS-40 | バックスラッシュの並びは、DATA 節の文字として参照できる。 | なし | エスケープの誤りが多いと、受け手は区画の区切りを誤読する。 |
| WS-41 | 文字列の先頭は、DATA 節の文字として参照できる。 | なし | キーワードのない文字列が多いと、受け手は PMI の型を抽出できない。 |
| WS-42 | キーワードの後の文字は、DATA 節の文字として参照できる。 | なし | 区切り文字のない文字列が多いと、受け手は区画を区別できない。 |
| WS-43 | 記号と 3.3 の表は、文字として比べられる。 | なし | 表にない符号が多いと、受け手の表示が送り手と変わる。 |
| WS-44 | 区画の順は、DATA 節の文字として参照できる。 | なし | 順の崩れた文字列が多いと、受け手は公差の値とデータムを取り違える。 |

## パラメーターの値と根拠

このファイルには、範囲が S の規則はない。

## 水準が知識の規則の資料

水準が知識の 5 規則の資料は、CAx-IF Unicode String 1.0 の全文の原文である。写した文は、どれも規定の表現を含まない。規則が求める内容は、写した文の前後の例と表にある。

| 規則 | 規則の列に写した文の場所 | 規則が求める内容の場所 |
|---|---|---|
| WS-38 | 3.1 の、例の後の段落 | 同じ段落の DESCRIPTIVE_REPRESENTATION_ITEM の例と、「unicode は小文字」の文 |
| WS-39 | 3.1 の、例の後の箇条書きの後の文 | 3.3 の記号の表 |
| WS-40 | 3.1 の、DESCRIPTIVE_REPRESENTATION_ITEM の例の後の注記 | 同じ注記の、X2 と X0 のバックスラッシュの扱い |
| WS-41 | 3.2 の 1 番目の文 | 3.2 のキーワードの表（DIM、FCF、DTM、TGT など） |
| WS-42 | 4.1 の 1 段落目の最後の文 | 4.1 の例（DIM\w、FCF\w） |

## 水準を見直す条件

このファイルの規則の資料は、全文の原文で、購入する本文はない。水準が知識の 5 規則は、例と表の内容を要求として扱うかの決定に従って、水準を見直す。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 記録なし | 最初の版。日付ごとの変更の記録はない |
| 2026-11-30 | 規則の列を、根拠の箇条の原文の文にした（WAISO-Auth の決定 76）。写した文が規定の表現を含まない WS-38〜WS-42 の水準を知識にした。節「水準が知識の規則の資料」を追加した。禁止の語を規定の語にした |
