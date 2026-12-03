# 2D 図面の検査の式

## 範囲

このドキュメントは、2D 図面の検査 drawing-dxf と drawing-ap242 の述語 $\psi_{\text{286}}$ と $\psi_{\text{2D=3D}}$ を規定する。2D 図面の 3 形式と、規則の判定者 $\eta$ は、[formalization.md](formalization.md)「2D 図面」の節にある。実装は src/WAISO-harness/waiso_for_cad/checks/drawing.py にある。

## 参照するドキュメント

- [decisions.md](../decisions.md)：決定 5、16、31、32
- [formalization.md](formalization.md)：CAD の検査の表と記号
- CAx-IF の PMI の推奨手順 4.1（docs/sources/standards/mechanical/product-data/caxif-2024-pmi-v41-ap242.txt）：8.4 節の表 18、7.2 節の表示と意味の結び付き、10.1.3.3 節と 10.2.3.3.1 節の等価な Unicode 文字列

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-24 | 初版。決定 31 と 32 を式にした |

## 略語

| 略語 | 元の用語 |
|---|---|
| DMIA | draughting_model_item_association。表示の注記と意味の PMI を結ぶ AP242 の実体 |
| PMI | Product and Manufacturing Information（製品と製造の情報） |

## 注記の取り出し

$\mathrm{rd}(x)$ は、値 $x$ を小数の 4 桁に丸めた値である。長さは mm、角度は度で読む。$\mathrm{Cls}(t)$ は、文字列 $t$ の中の公差クラスの多重集合である。公差クラスは、ISO 286 の基礎となる寸法許容差の記号（穴は A〜ZC、軸は a〜zc）と IT の等級の組で、基準寸法の数の後か、はめあいの「/」の後に書いたものである。ねじの M6 や半径の R5 は、記号と等級の形が公差クラスと同じなので、前の数がない文字列は取らない。

3D モデル $\delta_{\text{3D}}$ の意味の PMI からは、次の 2 個の多重集合を取る。

- $V(\delta_{\text{3D}})$：寸法の表現の 'nominal value' の値 $v$ の $\mathrm{rd}(v)$
- $C(\delta_{\text{3D}})$：limits_and_fits の form_variance と grade をつないだ文字列

DXF の 2D 図面 $\delta_{\text{2D}}$ からは、ezdxf で次の 2 個の多重集合を取る。

- $V(\delta_{\text{2D}})$：DIMENSION の実体の測定した値 $v$ の $\mathrm{rd}(v)$
- $C(\delta_{\text{2D}})$：DIMENSION の上書きの文字列、TEXT、MTEXT の文字列 $t$ の $\mathrm{Cls}(t)$ の和

DXF の相手の 3D モデル $\delta_{\text{3D}}$ は、qmd の YAML の欄 drawings で指す（決定 32）。drawings は、dxf と step のパスの組の列である。検査は、DXF と同じディレクトリーとその親の qmd を読む。組がないとき、規則の判定の値は情報不足になる。

## ψ_286

$\Theta_{286}$ は、規則のパラメーター classes に書く、ISO 286-2 の表にある公差クラスの集合である。パラメーターがないとき、規則の判定の値は情報不足になる。$U(\delta)$ は、AP242 のファイルの等価な Unicode 文字列の集合である。

```math
\psi_{\text{286}}(\delta) = \bigl(\mathrm{supp}\,C^{+}(\delta) \setminus \Theta_{286} \ne \emptyset\bigr), \qquad
C^{+}(\delta) = \begin{cases} C(\delta) & \delta \text{ が DXF} \\ C(\delta) + \sum_{u \in U(\delta)} \mathrm{Cls}(u) & \delta \text{ が AP242} \end{cases}
```

## ψ_2D=3D（DXF）

```math
\psi_{\text{2D=3D}}(\delta_{\text{2D}}) = \bigl(V(\delta_{\text{2D}}) \ne V(\delta_{\text{3D}})\bigr) \lor \bigl(C(\delta_{\text{2D}}) \ne C(\delta_{\text{3D}})\bigr)
```

所見は、多重度が違う値と公差クラスごとに 1 件である。

## ψ_2D=3D（AP242）

AP242 の表示の PMI は、ポリラインかテセレーションの図形で、文字を持たない（推奨手順 4.1 の 8.4 節）。そのため、決定 31 によって、表示と意味の結び付きと型を比べ、等価な Unicode 文字列があれば、その文字列も比べる。

- $S$：意味の PMI の集合。寸法（dimensional_location、dimensional_size、それらの下位の型）、幾何公差、datum_feature、placed_datum_target_feature である
- $A$：表示の注記（draughting_callout）の集合
- $L \subseteq S \times A$：DMIA が結ぶ組の集合
- $n(a)$：注記 $a$ の図形の集合の名前のうち、表 18 にあるものの集合
- $T(n)$：表 18 の名前 $n$ の表示が結び付いてよい、意味の PMI の型の集合。例えば、$T(\text{flatness}) = \{\text{flatness\_tolerance}\}$、$T(\text{angular dimension}) = \{\text{angular\_size}, \text{angular\_location}\}$ である。表は drawing.py の TABLE_18 にある
- $u(x)$：要素 $x$ に付いた 'equivalent unicode string' の値。ないとき $\bot$ である

```math
\begin{aligned}
\psi_{\text{2D=3D}} ={}& \bigl(\exists s \in S :\ \nexists a\ (s, a) \in L\bigr) \lor \bigl(\exists a \in A :\ n(a) \ne \emptyset \land \nexists s\ (s, a) \in L\bigr) \\
&\lor \bigl(\exists (s, a) \in L :\ n(a) \ne \emptyset \land \forall m \in n(a)\ T(m) \cap \mathrm{type}(s) = \emptyset\bigr) \\
&\lor \bigl(\exists (s, a) \in L :\ u(s) \ne \bot \land u(a) \ne \bot \land u(s) \ne u(a)\bigr)
\end{aligned}
```

所見の kind は、4 個の項の順に、表示がない、意味がない、型、文字列である。表 18 の名前のうち note、label、surface roughness、weld symbol、general note の注記は、意味の PMI と結ばないので、2 項目に入らない。

## 試験

src/WAISO-harness/tests/test_cad.py の DrawingChecks が、次の 3 点を確認する。

- NIST の CTC 01 では、23 個の注記が全て意味の PMI に結び付き、型も合う。表 18 の名前を 1 個書き換えると、kind が型の所見が出る
- 公差クラスの取り出しは、「Ø20 H7/g6、M6、R5」から H7 と g6 だけを取る
- CTC 01 の値で作った DXF（tests/fixtures/nist_ctc_01_drawing.dxf）は、$V$ と $C$ が 3D モデルと同じである
