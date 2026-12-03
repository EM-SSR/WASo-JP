# cad-product-data-step の規則の表（STEP のファイルの構文と形状の品質）

製品データの規格 ISO 10303 の 3 本から立てた規則の表である。表の形と記述の規則は [README.md](../README.md) にある。

製品データの規則は、4 個のファイルに分割した。一つの規格の規則は、一つのファイルにある。

- STEP のファイルの構文と形状の品質：このファイル
- 形状とアセンブリーの検証用のプロパティー：[cad-product-data-gvp.md](cad-product-data-gvp.md)
- PMI（製品と製造の情報。Product and Manufacturing Information）の表現と表示、保存したビュー、PMI の検証用のプロパティー：[cad-product-data-pmi.md](cad-product-data-pmi.md)
- PMI の等価な Unicode 文字列：[cad-product-data-unicode.md](cad-product-data-unicode.md)

## 規格と、規則を立てた範囲

このファイルは、次の 3 本から立てた規則を有する。版は src/WAISO-harness/data/standards.tsv の版である。

| 規格 | 版 | 規則を立てた範囲 |
|---|---|---|
| ISO 10303-21 | 2016（第 3 版） | 交換構造の構文 |
| ISO 10303-242 | 2025（第 4 版） | ファイルのスキーマ |
| ISO 10303-59 | 2022（第 4 版） | 形状の構造と形状の品質 |

対象の成果物は、どの規則も 3D モデルである。3D モデルは、アドオン FreeCAD-WAISO が出力する STEP AP242 のファイルである（[WAISO-Auth の cad/formalization.md](../../../waiso-auth/cad/formalization.md)「成果物の形式」）。

## 規則を立てていない範囲

次の範囲には、規則を立てていない。

- ISO 10303-21 のアンカー、参照、署名のセクションと、圧縮した交換構造。FreeCAD 1.1.4 の STEP の出力は、これらを使用しない。
- テスト freecad-check。今の実装（src/WAISO-harness/waiso_for_cad/checks/shape.py）では、freecad-check は brep と同じ結果の行から指摘を作成する。両方に規則を立てると、一つの誤りが 2 件の指摘になるので、brep だけに規則を立てた。

## 根拠にした資料と水準

WAISO は、ISO 10303-21、242、59 の 3 本の本文を購入していない。根拠は、ISO が販売ページに載せた概要の原文と、その訳文である（docs/md-ref/WAISO-JP/product-data/iso-10303-21/ などのディレクトリー）。概要は、原文のユニットとして .work/units/waiso/units.jsonl にある。概要には箇条の番号がないので、箇条の列は「全体」にした。

規則の列には、概要の文を写した。写した文は、規則の主題を示す文である。概要の文は規定の表現を含まないので、どの規則も水準は知識である（README.md「記述の規則」）。水準が知識の規則の所見は、懸念事項になる。規則の列に写した文の場所は、節「水準が知識の規則の資料」にある。

## 規則の表

SFA は、NIST（米国国立標準技術研究所）の STEP File Analyzer and Viewer である。BOP（Boolean OPeration）は、FreeCAD の Part CheckGeometry が実行するブール演算のテストである。

| ID | 規格 | 箇条 | 水準 | 範囲 | 対象 | テスト | 規則 | パラメーター | 判定者 | 分野 | 重大 | 件数 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WS-1 | ISO 10303-21 | 全体 | 知識 | S | 3D モデル | step-syntax | ISO 10303-21:2016 specifies an exchange format that allows product data described in the EXPRESS language to be transferred from one computer system to another. | {"kinds": ["error"]} | P | CAD | 1 | なし |
| WS-2 | ISO 10303-21 | 全体 | 知識 | S | 3D モデル | step-syntax | ISO 10303-21:2016 specifies an exchange format that allows product data described in the EXPRESS language to be transferred from one computer system to another. | {"kinds": ["warning"]} | P | CAD | 0 | 3 |
| WS-3 | ISO 10303-242 | 全体 | 知識 | S | 3D モデル | step-syntax | This document specifies the application protocol for Managed model based 3d engineering. | {"kinds": ["schema"]} | P | CAD | 1 | なし |
| WS-4 | ISO 10303-59 | 全体 | 知識 | S | 3D モデル | brep | representation of quality criteria associated to corresponding measurement requirements and assessment specifications for three-dimensional product shape data; | {} | P | CAD | 1 | なし |
| WS-5 | ISO 10303-59 | 全体 | 知識 | S | 3D モデル | freecad-bop | representation of quality criteria associated to corresponding measurement requirements and assessment specifications for three-dimensional product shape data; | {"kinds": ["ArgumentTypeMode", "SelfInterMode", "RebuildFaceMode", "CurveOnSurfaceMode"]} | P | CAD | 1 | なし |
| WS-6 | ISO 10303-59 | 全体 | 知識 | S | 3D モデル | freecad-bop | representation of quality criteria associated to corresponding measurement requirements and assessment specifications for three-dimensional product shape data; | {"kinds": ["SmallEdgeMode", "TangentMode", "MergeVertexMode", "MergeEdgeMode", "ContinuityMode"]} | P | CAD | 0 | 3 |
| WS-7 | ISO 10303-59 | 全体 | 知識 | S | 3D モデル | geom-quality | This document provides a means to select appropriate criteria along with required thresholds. | {"thresholds": {"G-CU-TI": 0.02}} | P | CAD | 0 | 3 |
| WS-8 | ISO 10303-59 | 全体 | 知識 | S | 3D モデル | geom-quality | This document provides a means to select appropriate criteria along with required thresholds. | {"thresholds": {"G-SU-TI": 0.2}} | P | CAD | 0 | 3 |
| WS-9 | ISO 10303-59 | 全体 | 知識 | S | 3D モデル | geom-quality | This document provides a means to select appropriate criteria along with required thresholds. | {"thresholds": {"G-SU-CR": 0.5}} | P | CAD | 0 | 3 |
| WS-10 | ISO 10303-59 | 全体 | 知識 | S | 3D モデル | geom-quality | This document provides a means to select appropriate criteria along with required thresholds. | {"thresholds": {"G-FA-EG": 0.02}} | P | CAD | 0 | 3 |
| WS-11 | ISO 10303-59 | 全体 | 知識 | S | 3D モデル | geom-quality | This document provides a means to select appropriate criteria along with required thresholds. | {"thresholds": {"G-ED-FG": 2}} | P | CAD | 0 | 3 |

規則の列が同じ規則は、パラメーターの kinds か thresholds で、担当する指摘を区別する。

## 判定者、重大、件数の理由

| ID | 判定者の理由 | 重大の理由 | 件数の理由 |
|---|---|---|---|
| WS-1 | なし | 構文の誤りがあると、受け手のシステムはファイルを読み込めないか、実体を落として読み込む。 | なし |
| WS-2 | なし | なし | 警告が多いと、受け手のシステムごとに解釈が変わる箇所が増える。 |
| WS-3 | なし | 受け手は、AP242 でないスキーマのファイルから、意味を有する PMI を読み込めない。 | なし |
| WS-4 | なし | 誤りの状態の部分形状は、受け手のシステムで別の形状に修正されるか、読み込みから漏れる。 | なし |
| WS-5 | なし | 自己交差や曲面から離れた曲線があると、受け手はブール演算とメッシュの生成に失敗し、形状を同じに使用できない。 | なし |
| WS-6 | なし | なし | 小さい辺や併合の誤りが多いと、受け手は修正に手間が掛かり、形状の誤りを見落としやすい。 |
| WS-7 | なし | なし | 短い辺が多いと、受け手の CAD とメッシュの生成で形状の誤りが起きやすい。 |
| WS-8 | なし | なし | 小さい面が多いと、受け手の CAD とメッシュの生成で形状の誤りが起きやすい。 |
| WS-9 | なし | なし | 小さい曲率半径の面が多いと、オフセットや工具の経路の計算で誤りが起きやすい。 |
| WS-10 | なし | なし | 公差の大きい辺が多いと、受け手のシステムで面の隙間が空きやすい。 |
| WS-11 | なし | なし | ノットの区間が 2 個以上ある辺が多いと、受け手のシステムでの読み込みと修正の計算量が増える。 |

## パラメーターの値と根拠

### WS-1〜WS-3 の kinds

step-syntax は、SFA が構文のテストで出力する行の重さ（error、warning）と、FILE_SCHEMA を判定した結果（schema）を、指摘の種類にする（src/WAISO-harness/waiso_for_cad/checks/README.md）。3 規則は、それぞれ 1 種類を担当する。

### WS-5、WS-6 の kinds

freecad-bop の 9 モードを、2 規則に分割した。WS-5 の 4 モードは、形状が閉じたソリッドとして成り立たない誤りである。WS-6 の 5 モードは、形状は成り立つが、受け手での修正が必要な誤りである。モードの名前は、cad/formalization.md の「3D モデル」の節の表による。

### WS-7〜WS-11 の thresholds

しきい値は、PTC Creo の GeomIntegrityCHECK の既定の値である（[WAISO-Auth の決定](../../../waiso-auth/decisions.md) 9）。値とコードは、cad/formalization.md の「3D モデル」の節の $\psi_q$ の式から取った。コードは、SASIG（Strategic Automotive product data Standards Industry Group）の PDQ（Product Data Quality）のコードである。

| 規則 | コード | 測度 | $\theta_q$ | 違反 |
|---|---|---|---|---|
| WS-7 | G-CU-TI | 辺の長さ | 0.020 mm | $m \le \theta_q$ |
| WS-8 | G-SU-TI | 面の、パラメーターの方向ごとの広がりの最小 | 0.200 mm | $m \le \theta_q$ |
| WS-9 | G-SU-CR | 面の主曲率半径の最小 | 0.500 mm | $m \le \theta_q$ |
| WS-10 | G-FA-EG | 辺の公差 | 0.020 mm | $m \ge \theta_q$ |
| WS-11 | G-ED-FG | BSpline の各辺が有するノットの区間の数 | 2 | $m \ge \theta_q$ |

Creo の G-SU-TI は、一つのパラメーターの方向の広がりが値より小さい面とパッチを報告する（[PTC の Surface Checks](https://support.ptc.com/help/creo/creo_pma/usascii/model_analysis/modelcheck/Surface_Checks.html)）。テストは、この広がりを、面の中央のパラメーターの線（iso 曲線）の長さで測定する（waiso_for_cad/checks/README.md「形状の測度」）。ISO 10303-59 の small_area_surface は、面積を基準にする。G-SU-TI は、パラメーターの方向の広がりを基準にする。二つの基準の関係は、本文で確認する点である（WS-7〜WS-11 の確認する点）。

## 水準が知識の規則の資料

規則の列に写した文は、ISO の販売ページの概要（docs/md-ref/WAISO-JP/product-data/ の規格ごとのディレクトリーの catalog-abstract.qmd の原文）にある。

| 規則 | 規格 | 規則の列に写した文の場所 |
|---|---|---|
| WS-1、WS-2 | ISO 10303-21 | 概要の 1 番目の文 |
| WS-3 | ISO 10303-242 | 概要の 1 番目の文 |
| WS-4〜WS-6 | ISO 10303-59 | 概要の、適用範囲に入る項目の 6 番目 |
| WS-7〜WS-11 | ISO 10303-59 | 概要の NOTE 3 の 2 番目の文 |

WS-7〜WS-11 の文は、語 required を含む。この語は、しきい値を形容する語で、規格のユーザーへの要求を表さない。そのため、水準を知識にした。

## 要求の内容と本文で確認する点

規則が求める内容は、次の表の点を本文で確認して決定する。確認した後に、規則の列を要求の文に替え、水準を本文にする。

| ID | 照らす箇条 | 確認する点 |
|---|---|---|
| WS-1、WS-2 | ISO 10303-21 の構文の規則 | SFA の構文のテストが出力する誤りと警告が、ISO 10303-21 の構文の規則に該当するか。STEP のファイルに、構文の誤りと警告がないことを求めるか |
| WS-3 | ISO 10303-242 のスキーマの名前を規定する箇条 | ヘッダーの FILE_SCHEMA が AP242 のスキーマを指すことを求めるか。AP242 の第 4 版のスキーマの名前と、FILE_SCHEMA に記載する形。前の版のスキーマの名前を、AP242 として受け入れるか |
| WS-4〜WS-6 | ISO 10303-59 の形状の品質基準 | BRepCheck_Analyzer の誤りの状態と、BOP の 9 モードが、どの品質基準に該当するか。基準のない状態とモードがあるか |
| WS-7〜WS-11 | ISO 10303-59 の形状の品質基準と、しきい値の型 | 辺の長さ、面の広がり、主曲率半径、辺の公差、ノットの区間の数の 5 個の測度の定義と、しきい値の等号の扱い。G-ED-FG の測度が、BSpline の各辺が有するノットの区間の数に該当するか |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 記録なし | 最初の版。日付ごとの変更の記録はない |
| 2026-11-30 | 規則の列を、販売ページの概要の原文の文にし、WS-1 と WS-2 の水準を知識にした（WAISO-Auth の決定 76）。節「水準が知識の規則の資料」を追加し、節「要求の内容と本文で確認する点」を一つの表にした。禁止の語を規定の語にした |
