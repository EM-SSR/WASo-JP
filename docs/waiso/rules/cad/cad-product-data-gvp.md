# cad-product-data-gvp の規則の表（形状とアセンブリーの検証用のプロパティー）

CAx-IF（CAx Implementor Forum）の推奨手順 CAx-IF GVP 4.6 から立てた規則の表である。GVP は、形状の検証用のプロパティー（Geometric Validation Properties）である。表の形と記述の規則は [README.md](../README.md) にある。

製品データの規則は、4 個のファイルに分割した。一つの規格の規則は、一つのファイルにある。

- STEP のファイルの構文と形状の品質：[cad-product-data-step.md](cad-product-data-step.md)
- 形状とアセンブリーの検証用のプロパティー：このファイル
- PMI（製品と製造の情報。Product and Manufacturing Information）の表現と表示、保存したビュー、PMI の検証用のプロパティー：[cad-product-data-pmi.md](cad-product-data-pmi.md)
- PMI の等価な Unicode 文字列：[cad-product-data-unicode.md](cad-product-data-unicode.md)

## 規格と、規則を立てた範囲

| 規格 | 版 | 規則を立てた範囲 |
|---|---|---|
| CAx-IF GVP 4.6 | 4.6（2023-04-21） | 単位の定義（4.3）、形状の水準の検証用のプロパティー（4.5）、評価のしきい値（4.13.1、4.13.3）、子の数（7.1） |

版は src/WAISO-harness/data/standards.tsv の版である。

## GVP の比べ方と対象の成果物

送り手は、体積や重心の値を STEP のファイルに記載する。受け手は、自分で再計算した値を、送り手の値と比べる。対象の成果物は、どの規則も 3D モデルである。3D モデルは、アドオン FreeCAD-WAISO が出力する STEP AP242 のファイルである（[WAISO-Auth の cad/formalization.md](../../../waiso-auth/cad/formalization.md)「成果物の形式」）。

## 規則を立てていない範囲

次の範囲には、規則を立てていない。

- 4.2 の規則。送り手は、部品の水準の値を、見える 3D の要素だけから計算する。どの要素から計算したかは、STEP のファイルからは判定できない。
- 次の検証用のプロパティー。これらの値を再計算するテストはない。
  - サーフェスと曲線と点の検証用のプロパティー（4.8〜4.10）
  - バウンディングボックス（4.11）
  - 拡張の検証用のプロパティー（箇条 5）
  - 点群（箇条 6）
  - 仮想のソリッドの重心（7.2）

## 根拠にした資料と水準

CAx-IF が無料で公開した全文の原文は、原文のユニットとして .work/units/waiso/units.jsonl にある。訳文は docs/md-ref/WAISO-JP/product-data/cax-if-gvp-4-6/ にある。箇条の番号は、原文の目次で確認した。

規則の列には、根拠の箇条の原文の文を写した。写した文が規定の表現（shall、must、will など）を含む規則は、水準を本文にした。写した文が規定の表現を含まない規則（WS-14、WS-15）は、水準を知識にした（README.md「記述の規則」）。その理由は、節「水準が知識の規則の資料」にある。

## 規則の表

| ID | 規格 | 箇条 | 水準 | 範囲 | 対象 | テスト | 規則 | パラメーター | 判定者 | 分野 | 重大 | 件数 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WS-12 | CAx-IF GVP 4.6 | 4.5 | 本文 | W' | 3D モデル | なし | Every CAD system supporting validation properties on export shall attach them at the part/product level. | なし | L | CAD | 1 | なし |
| WS-13 | CAx-IF GVP 4.6 | 4.3 | 本文 | W' | 3D モデル | なし | Each of these requires a correct definition of the applied unit of measure in the STEP file. | なし | L | CAD | 1 | なし |
| WS-14 | CAx-IF GVP 4.6 | 4.13.3 | 知識 | S | 3D モデル | gvp-mass | The values below provide examples of well-proven thresholds used in industry processes. | {"kinds": ["volume"], "limit": 0.005} | P | CAD | 1 | なし |
| WS-15 | CAx-IF GVP 4.6 | 4.13.3 | 知識 | S | 3D モデル | gvp-mass | The values below provide examples of well-proven thresholds used in industry processes. | {"kinds": ["area"], "limit": 0.005} | P | CAD | 1 | なし |
| WS-16 | CAx-IF GVP 4.6 | 4.13.1 | 本文 | S | 3D モデル | gvp-centroid | Parts with a space diagonal below 20 mm must be checked with the absolute value, as the scaled Centroid deviation is no longer meaningful due to rounding errors caused by the model accuracy. | {"relative": 0.001, "absolute": 0.02, "size": 20} | P | CAD | 1 | なし |
| WS-17 | CAx-IF GVP 4.6 | 7.1 | 本文 | W' | 3D モデル | なし | Where a PRODUCT_DEFINITION entity is used as RELATING_PRODUCT_DEFINITION by one or more NEXT_ASSEMBLY_USAGE_OCCURRENCE entities, it will have a PROPERTY_DEFINITION for which the name will be “assembly validation property”. | なし | L | CAD | 0 | なし |
| WS-18 | CAx-IF GVP 4.6 | 7.1 | 本文 | S | 3D モデル | gvp-assembly | The value defined will represent the number of NEXT_ASSEMBLY_USAGE_OCCURRENCE entities for which the RELATING_PRODUCT_DEFINITION is the PRODUCT_DEFINITION for which the property is defined | {} | P | CAD | 1 | なし |
| WS-19 | CAx-IF GVP 4.6 | 7.1 | 本文 | W' | 3D モデル | なし | Note: The value of INTEGER_REPRESENTATION_ITEM has to be written as a REAL number, i.e., with trailing decimal point. | なし | L | CAD | 0 | 3 |

エディターは、STEP のファイルの DATA 節の実体を文字として参照する。

## 判定者、重大、件数の理由

| ID | 判定者の理由 | 重大の理由 | 件数の理由 |
|---|---|---|---|
| WS-12 | GVP の有無は、DATA 節の PROPERTY_DEFINITION の名前を参照すれば分かる。 | GVP がないと、認証官は、WS-14〜WS-16 で形状を同じに読み込めたかを審査できない。 | なし |
| WS-13 | 単位の実体は、DATA 節の文字として参照できる。 | 単位がないと、認証官は、GVP の値の大きさを決定できず、形状を同じに読み込めたかを審査できない。 | なし |
| WS-14 | なし | 体積の差は、受け手が送り手と違う形状を読み込んだことを示す。 | なし |
| WS-15 | なし | 表面積の差は、面の欠けか余分な面を示す。 | なし |
| WS-16 | なし | 重心の差は、形状の欠けか位置の誤りを示す。 | なし |
| WS-17 | 子の数のプロパティーの有無は、DATA 節の実体として参照できる。 | なし | なし |
| WS-18 | なし | 子の数の違いは、アセンブリーの構成部品が欠けたか増えたことを示す。 | なし |
| WS-19 | 値の記述の形式は、DATA 節の文字として参照できる。 | なし | アセンブリーのノードが多いと、記述の形式の誤りが何箇所にも発生する。 |

## パラメーターの値と根拠

### WS-14〜WS-16 の値

値は、4.13.3 の図 13 にある、産業の生産環境のしきい値である。

- 体積と表面積：0.5 %。gvp-mass の limit は比なので、0.005 と記載した。
- 重心：0.02 mm と、サイズが 20 mm を超えるときの比 0.1 %。サイズは、4.13.1 が規定するバウンディングボックスの空間対角線の長さである。

gvp-centroid は、対角線がちょうど 20 mm のとき、比で判定する（src/WAISO-harness/waiso_for_cad/checks/shape.py）。図 13 の「20 mm を超えるとき」とは、この 1 点だけが違う。対角線が 20 mm のとき、比の判定の許容値（20 mm の 0.1 %）と絶対値の判定の許容値は、どちらも 0.02 mm である。

### WS-18 のパラメーター

gvp-assembly は、パラメーターを使用しない。

## 水準が知識の規則の資料

水準が知識の 2 規則の資料は、CAx-IF GVP 4.6 の全文の原文である。規則の列に写した文は、次の場所にある。

| 規則 | 規則の列に写した文の場所 | 知識にした理由 |
|---|---|---|
| WS-14、WS-15 | 4.13.3 の 2 段落目の 1 番目の文 | 文は、図 13 の値を、産業で使用されるしきい値の例として示す。規定の表現を含まない。 |

## 水準を見直す条件

このファイルの規則の資料は、全文の原文で、購入する本文はない。水準が知識の 2 規則（WS-14、WS-15）は、4.13.3 の値の表の文で、規定の表現を含まない。規定の表現の形に requires と has to を追加したので、WS-13 と WS-19 の水準は本文である（src/WAISO-harness/waiso/quotes.py の PROVISION）。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 記録なし | 最初の版。日付ごとの変更の記録はない |
| 2026-11-30 | 規則の列を、根拠の箇条の原文の文にした（WAISO-Auth の決定 76）。WS-12 の箇条を 4.5 に、WS-16 の箇条を 4.13.1 にした。写した文が規定の表現を含まない WS-13〜WS-15、WS-19 の水準を知識にした。節「水準が知識の規則の資料」を追加した。禁止の語を規定の語にした |
| 2026-11-30 | 規定の表現の形に requires と has to を追加した（src/WAISO-harness/waiso/quotes.py）ので、WS-13 と WS-19 の水準を本文にした |
