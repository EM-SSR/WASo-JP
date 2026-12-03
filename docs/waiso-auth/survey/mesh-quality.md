# メッシュの要素品質の測度としきい値の調査

## 範囲

このトピックは、WAISO-Auth の要件のうち「一般化」の項目と、[決定 21](../decisions.md) に関わる。規則 mesh-quality は、要素品質の測度 $m_t(e)$ を、要素の種類 $\kappa$ と測度 $t$ ごとのしきい値と比べる。対象の形式は、CalculiX の inp と frd、VTK である（決定 28）。この調査は、次の三つの候補を出典と共に挙げる。

- 測度の集合 $\mathcal{K}_{\text{mesh}}$
- 各測度の式
- しきい値 $\theta^{\mathrm{lo}}_{\kappa,t}$ と $\theta^{\mathrm{hi}}_{\kappa,t}$。決定 9 の $\theta_q$ と同じく、規則のパラメーターになる

## 参照するドキュメント

- [method.md](method.md)：調査の手順とドキュメントの形
- [mesh-quality-evidence.md](evidence/mesh-quality-evidence.md)：出典の記録と作業の経緯
- [cad/formalization.md](../cad/formalization.md)「メッシュ」の節：規則の述語
- [cae-standards.md](cae-standards.md)（解の検証の GCI）と [cad-model-checking.md](cad-model-checking.md)（規則の述語としきい値）：重なる調査

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-24 | 初版。版、ライセンス、公式ページの内容は、この日に確認した |
| 2026-11-28 | 最後の節の題名を「これから確認する点」に修正した |
| 2026-11-30 | 構造の規則 F-1 の字数の最大値を超えたので、節「これから確認する点」を [mesh-quality-open-points.md](mesh-quality-open-points.md) に分割した。語彙を分野の標準の用語に修正した |

## 略語

| 略語 | 元の用語 |
|---|---|
| ccx | CalculiX CrunchiX（ソルバー） |
| cgx | CalculiX GraphiX（プリプロセッサーとポストプロセッサー） |
| MAPDL | Ansys Mechanical APDL |
| GCI | Grid Convergence Index（格子収束指数） |
| VTK | Visualization Toolkit |
| FEM | Finite Element Method（有限要素法） |
| Verdict 3 月版 | Sandia の報告 SAND2007-1751（2007 年 3 月） |
| Verdict 4 月版 | Verdict Library Reference Manual SAND2007-2853（2007 年 4 月） |
| CFD | Computational Fluid Dynamics（数値流体力学） |
| MHD | Magnetohydrodynamics（磁気流体力学） |
| SICN、SIGE | Signed Inverse Condition Number、Signed Inverse Gradient Error。Gmsh の測度 |
| Disto、minSJ | Gmsh の測度。ヤコビアン比の逆数と、正規化ヤコビアンの最小 |
| NAFEMS | National Agency for Finite Element Methods and Standards。有限要素法の国際団体 |
| JBIR、ASPR、MCA | cgx の測度。ヤコビアン比（Jacobian ratio）、アスペクト比（aspect ratio）、最大の角（maximum corner angle） |

## 一般化した問題と結論

規則 mesh-quality の述語は、cad/formalization.md の次の式である。

```math
\psi_{\text{mesh},\kappa,t} = \Bigl(\min_{\kappa(e) = \kappa} m_t(e) < \theta^{\mathrm{lo}}_{\kappa,t}\Bigr) \lor \Bigl(\max_{\kappa(e) = \kappa} m_t(e) > \theta^{\mathrm{hi}}_{\kappa,t}\Bigr) \quad (t \in \mathcal{K}_{\text{mesh}})
```

この調査は、問題を次のように言い換える。節点の座標から決定される要素ごとの実数 $m_t(e)$ を選択し、出典ごとに区間 $[\theta^{\mathrm{lo}}, \theta^{\mathrm{hi}}]$ を一つ写す。結論は次の五つである。

1. Verdict のマニュアルは、線形の要素の 4 種の形（三角形、四角形、四面体、六面体）について、測度の式と許容の範囲を規定する。VTK の vtkMeshQuality と PyVista は、Verdict を呼んで測度を計算する。
2. ヤコビアンの測度は 2 種ある。正規化ヤコビアン（scaled Jacobian）は、角のヤコビアン（ヤコビ行列の行列式）を辺の長さの積で割った値である。この測度は Verdict が規定する。ヤコビアン比は、標本点のヤコビアンの最大を最小で割った値である。この測度は MAPDL と cgx が使用し、Gmsh はその逆数を使用する。2 次要素で中間節点がずれた程度は、ヤコビアン比で測定する。
3. しきい値は出典ごとに違う。名前が同じ測度でも、式が違う。Verdict の値は「よい要素の範囲」である。MAPDL の値は警告と誤りの値、Abaqus/CAE の値は要素を強調して示す値である。例えば三角形のアスペクト比の最大値は、Verdict で 1.3、MAPDL の警告で 20 である。
4. ヤコビアンが負になる要素を、ccx は扱えず、Gmsh はもつれた要素とする。ccx が確認するのは積分点、Gmsh が確認するのは SICN と SIGE の符号である。
5. 要素の品質と解の誤差の関係は、方程式と解に依存する。Lowrie ら（2011）の試験では、ゆがみは収束の次数を保ち、誤差を増やした。GCI の手順は、格子を系統的に細分することを求める。

## 形式と要素の種類

$\kappa$ は、次の表の 10 種である。frd の型の番号は、cgx 2.24 のマニュアル（10 節）による。VTK の番号は vtkCellType.h による。はりの要素（B31、B32）は、品質の測度の対象から外す。ccx は、既定でシェルとはりの要素を frd の中で立体の要素に展開する（cad/formalization.md）。展開した frd では、シェルの行は立体の行の型になる。

| $\kappa$ | inp の要素（ccx） | frd の型 | VTK の型 | Verdict の測度 |
|---|---|---|---|---|
| 三角形 3 節点 | S3、M3D3、CPS3、CPE3、CAX3 | 7 | 5 | 全ての三角形の測度 |
| 三角形 6 節点 | S6、M3D6、CPS6、CPE6、CAX6 | 8 | 22 | 正規化ヤコビアンなど一部。ほかは角の 3 節点で計算 |
| 四角形 4 節点 | S4、S4R、M3D4、CPS4 など | 9 | 9 | 全ての四角形の測度 |
| 四角形 8 節点 | S8、S8R、M3D8、CPS8 など | 10 | 23 | 面積と distortion。ほかは角の節点で計算 |
| 四面体 4 節点 | C3D4 | 3 | 10 | 全ての四面体の測度 |
| 四面体 10 節点 | C3D10、C3D10T | 6 | 24 | 正規化ヤコビアン、ヤコビアン、distortion など |
| 六面体 8 節点 | C3D8、C3D8R、C3D8I | 1 | 12 | 全ての六面体の測度 |
| 六面体 20 節点 | C3D20、C3D20R | 4 | 25 | distortion と体積。ほかは角の節点で計算 |
| 三角柱 6 節点 | C3D6 | 2 | 13 | 正規化ヤコビアン、辺の比など（Verdict 1.3 以降） |
| 三角柱 15 節点 | C3D15 | 5 | 26 | なし。角の節点で計算 |

「角の節点で計算」は、vtkMeshQuality の LinearApproximation の設定で、2 次の要素を線形の要素として扱う計算である。

まとめると、ccx の立体とシェルの 10 種は、全て VTK の型に対応する。Verdict の測度は、三角柱 15 節点を除く 9 種にある。2 次要素の許容の範囲は、Verdict のマニュアルに表がない。

出典は次のとおりである。

- 本文を参照したもの：cgx 2.24 のマニュアル（10 節）、ccx 2.24 のマニュアル（6.2 節）
- 本文の一部を参照したもの：vtkMeshQuality.h と vtkCellType.h（VTK のソース）

## 測度の式

### Knupp の代数的な測度

Knupp（2001）は、測度をヤコビ行列から作成する。$A$ は節点に付く辺のベクトルを列に有する行列、$W$ は理想の参照要素の同じ行列である。単体（三角形と四面体）の要素では、$T = AW^{-1}$ はどの節点で計算しても同じになる。$|\cdot|$ はフロベニウスノルム、$n$ は空間の次元である。

```math
\operatorname{cond}(T) = |T|\,|T^{-1}|, \qquad f_{\text{shape}} = \frac{n}{\operatorname{cond}(T)} \in [0, 1], \qquad f_{\text{size}} = \min\Bigl(\tau, \frac{1}{\tau}\Bigr),\ \tau = \det T
```

$f_{\text{shape}} = 1$ は $T$ が回転と拡大だけのとき、$f_{\text{shape}} = 0$ は退化した要素のときである。四角形と六面体は角ごとに $T_k$ を作成し、$\min_k n/\operatorname{cond}(T_k)$ を取る（命題 14.1）。Knupp（2001）は、しきい値を示さない。

### Verdict の測度

記号は次のとおりである。

- $L_i$：辺の長さ。$A$：面積
- $J$：符号付きのヤコビアン
- $r$：内接円か内接球の半径
- $\alpha_k$：角 $k$ のヤコビアン

$\lambda_{\max}$ は次の 5 個の値の最大である。4 個は、四面体の頂点ごとに、頂点に付く 3 辺の長さを掛けた値である。残りの 1 個は $J$ である。

```math
q^{\text{tri}}_{\text{AR}} = \frac{L_{\max}}{2\sqrt{3}\,r}, \qquad
q^{\text{quad}}_{\text{AR}} = \frac{L_{\max}\sum_{i=0}^{3} L_i}{4A}, \qquad
q^{\text{tet}}_{\text{AR}} = \frac{L_{\max}}{2\sqrt{6}\,r}, \qquad
q_{\text{ER}} = \frac{L_{\max}}{L_{\min}}
```

```math
q^{\text{tri}}_{\text{SJ}} = \frac{2}{\sqrt{3}} \frac{J}{\max_{i<j} L_i L_j}, \qquad
q^{\text{quad}}_{\text{SJ}} = \min_{k} \frac{\alpha_k}{L_k L_{k-1}}, \qquad
q^{\text{tet}}_{\text{SJ}} = \frac{\sqrt{2}\,J}{\lambda_{\max}}, \qquad
q^{\text{hex}}_{\text{SJ}} = \min_{i \in \{0,\dots,8\}} \det \hat A_i
```

AR はアスペクト比、ER は辺の比、SJ は正規化ヤコビアンである。$\hat A_i$ は、六面体の 8 個の角と中心でヤコビ行列を作成し、列を単位ベクトルにした行列である。どの測度も、理想の形（正多角形、正四面体、立方体）で 1 になる。

角とスキューの測度は、次のとおりである。$\hat n_{i1}$ と $\hat n_{i2}$ は、辺 $i$ を挟む 2 面の単位法線である。$\hat X_j$ は、要素の主軸の単位ベクトルである。$\theta_e$ は理想の角を表す（三角形 60°、四角形 90°）。

```math
q^{\text{tet}}_{\text{dihedral}} = \min_{i} \frac{180^\circ}{\pi} \arccos(\hat n_{i1} \cdot \hat n_{i2}), \qquad
q^{\text{quad}}_{\text{skew}} = |\hat X_1 \cdot \hat X_2|, \qquad
q^{\text{hex}}_{\text{skew}} = \max_{i<j} |\hat X_i \cdot \hat X_j|
```

```math
q_{\text{eqskew}} = \max\Bigl(\frac{\theta_{\max} - \theta_e}{180^\circ - \theta_e},\ \frac{\theta_e - \theta_{\min}}{\theta_e}\Bigr), \qquad
q^{\text{quad}}_{\text{warp}} = \bigl(\min\{\hat n_0 \cdot \hat n_2,\ \hat n_1 \cdot \hat n_3\}\bigr)^3
```

$q_{\text{eqskew}}$ は等角スキューで、Ansys Meshing の normalized equiangular skewness と同じ変数を使用する。式は Verdict の現行のコードから写した。$q^{\text{quad}}_{\text{warp}}$ は四角形の反りで、$\hat n_k$ は角 $k$ の単位法線である。平らな四角形で 1 になる。Verdict 4 月版の本文は $1 - \min\{\cdot\}$ の形で記載し、正方形の値を 0 とする。この本文の式は、同じ表の許容の範囲 [0.3, 1] と合わない。

### ソルバーとメッシャーの測度

ヤコビアン比は、標本点 $\xi_s$ のヤコビアン $J(\xi_s)$ の比である。

```math
R_J = \frac{\max_s J(\xi_s)}{\min_s J(\xi_s)}, \qquad
\text{Disto} = \frac{\min_s J(\xi_s)}{\max_s J(\xi_s)} = R_J^{-1}
```

標本点は出典ごとに違う。

- MAPDL：10 節点の四面体は角の節点（LSTET,ON では積分点）、20 節点の六面体は全ての節点と中心。最大と最小の符号が違うと $R_J = -100$ にする。
- cgx の JBIR：積分点。he8、he20、te10 が対象である。
- Gmsh の Disto：要素の全体での最小と最大。

そのほかの測度は、次のとおりである。

| 測度 | 式 | 出典 |
|---|---|---|
| 形状係数 | 三角形 $A/A_{\text{opt}}$、四面体 $V/V_{\text{opt}}$。$A_{\text{opt}}$ は外接円が同じ正三角形の面積、$V_{\text{opt}}$ は外接球が同じ正四面体の体積 | Abaqus/CAE |
| 四面体の品質 $Q$ | $\frac{\sqrt{6}}{12} \frac{L_{\max} \sum S}{3V}$。$r = 3V/\sum S$ を代入すると $q^{\text{tet}}_{\text{AR}}$ と同じ | ccx（10.13 節）、cgx の eprop |
| 品質 | 三角形と四面体は最長辺と $r$ の比、六面体は内接する四面体の最悪の値。正三角形などで 1 | code_aster の MACR_INFO_MAIL |
| 潰れの度合い | $L_{\min}/L_{\max}$ | code_aster の LIRE_MAILLAGE |
| 反りの係数 | 角の高さの差 $2h$ を、投影した面積の平方根で割った値 | MAPDL |
| gamma | 内接球と外接球の半径の比（Gmsh の FAQ）。オプションの説明は「vol/sum_face/max_edge」 | Gmsh |

まとめると、アスペクト比の式は、出典によって次のように違う。

- 内接円か内接球の半径を使用する：Verdict の三角形と四面体、ccx、code_aster
- 辺の長さの和と面積を使用する：Verdict の四角形
- 最長辺と最短辺の比を使用する：Abaqus/CAE。Verdict の辺の比に該当する
- 角の角度から作成する：MAPDL

出典は次のとおりである。

- 本文を参照したもの：Verdict 3 月版と 4 月版（4〜7 章）、Knupp 2001（4〜14 節）、ccx 2.24 のマニュアル（10.13 節）、cgx 2.24 のマニュアル（9.30、9.31 節）
- 本文の一部を参照したもの：MAPDL Theory Reference 2026 R1（12.1 節）、Abaqus/CAE User's Guide 2016（17.6.1 節）、code_aster U4.21.01 と U7.03.02、Gmsh 4.15.2 のリファレンスマニュアル（FAQ とオプション）、Verdict のソース（V_QuadMetric.cpp、V_TetMetric.cpp）

## 出典ごとのしきい値

次の表は、出典ごとのしきい値である。「許容」は Verdict の acceptable range、「警告」と「誤り」はソルバーの既定の値である。値が出典で違うときは、両方を列挙する。

| 測度 | 要素 | 出典 | 値 | 種類 |
|---|---|---|---|---|
| アスペクト比 | 三角形、四角形 | Verdict 4 月版 4.2、5.2 節 | [1, 1.3] | 許容 |
| アスペクト比 | 四面体 | Verdict 4 月版 6.6 節 | [1, 3] | 許容 |
| アスペクト比（角の角度） | 三角形、四角形、立体の面 | MAPDL 表 12.1 | 20 / $10^6$ | 警告 / 誤り |
| アスペクト比（辺の比） | 全て | Abaqus/CAE 表 17–2 | 10 を超える | 強調 |
| 辺の比 | 三角形、四角形 | Verdict 4 月版 4.6、5.5 節 | [1, 1.3] | 許容 |
| 辺の比 | 四面体 | Verdict 4 月版 6.1 節 | [1, 3] | 許容 |
| 辺の比 | 六面体 | Verdict 4 月版 7.4 節 | 範囲の値なし | なし |
| 正規化ヤコビアン | 三角形 | Verdict 4 月版 4.9 節 | [0.5, $2/\sqrt{3}$] | 許容 |
| 正規化ヤコビアン | 四角形 | Verdict 4 月版 5.15 節 | [0.3, 1] | 許容 |
| 正規化ヤコビアン | 四面体 | Verdict 4 月版 6.14 節 / 3 月版 6.13 節 | [0.5, 1] / [0.5, $\sqrt{2}/2$] | 許容 |
| 正規化ヤコビアン | 六面体 | Verdict 4 月版 7.11 節 | [0.5, 1] | 許容 |
| ヤコビアン比 | 線形の三角形と四面体を除く全て | MAPDL 表 12.4 | 30 / 1,000。積分点では 10 / 40 | 警告 / 誤り |
| ヤコビアン | 四面体、六面体 | cgx 7.2.2 節 | 少なくとも 1 個の積分点で負 | ccx が扱えない |
| 最小二面角 | 四面体 | Verdict 4 月版 6.11 節 | [40°, 70.53°] | 許容 |
| 最小の角、最大の角 | 三角形 | Verdict 4 月版 4.8、4.7 節 | [30°, 60°]、[60°, 90°] | 許容 |
| 最小の角、最大の角 | 四角形 | Verdict 4 月版 5.11、5.8 節 | [45°, 90°]、[90°, 135°] | 許容 |
| 面の角 | 三角形、四面体 | Abaqus/CAE 表 17–2 | 5° 未満、170° を超える | 強調 |
| 面の角 | 四角形、六面体、三角柱 | Abaqus/CAE 表 17–2 | 10° 未満、160° を超える | 強調 |
| 最大の角 | 三角形 | MAPDL 表 12.3 | 165° / 179.9° | 警告 / 誤り |
| 最大の角 | 四角形（中間節点なし、あり） | MAPDL 表 12.3 | 155° / 179.9°、165° / 179.9° | 警告 / 誤り |
| スキュー | 四角形 | Verdict 4 月版 / 3 月版 5.20 節 | [0, 0.5] / [0.5, 1] | 許容 |
| スキュー | 六面体 | Verdict 4 月版 7.16 節 | [0, 0.5] | 許容 |
| 等角スキュー | 全ての面とセル | Ansys Meshing | 0.9 以上 1 未満は bad (sliver)、1 は degenerate | 区分 |
| 平行の偏り | 四角形（中間節点なし、あり） | MAPDL 表 12.2 | 70° / 150°、100° / 170° | 警告 / 誤り |
| 反り | 四角形 | Verdict 4 月版 / 3 月版 5.23 節 | [0.3, 1] / [0, 0.7] | 許容 |
| 反りの係数 | シェル（SHELL181 型）、立体の四角形の面 | MAPDL 表 12.5 | 1 / 5、0.2 / 0.4 | 警告 / 誤り |
| 形状係数 | 三角形、四面体 | Abaqus/CAE 表 17–2 | 0.01 未満、0.0001 未満 | 強調 |
| 潰れの度合い | 全て | code_aster U4.21.01 | 0.001 | 警報 |
| 品質 | 三角形、四角形、四面体、六面体 | code_aster U7.03.02 | 100、1,000、100,000 を超えると懸念 | 目安 |

Verdict の 3 月版と 4 月版は、四角形のスキューと反りで、範囲の向きが逆である。3 月版のスキューの表は、正方形の値を 1 とする。式 $|\hat X_1 \cdot \hat X_2|$ は正方形で 0 になるので、4 月版の表が式と合う。PyVista は 4 月版の値を有する。

MAPDL は、アスペクト比の誤りの値を $10^6$ とした理由に、丸めの誤差を挙げる。MAPDL によれば、アスペクト比だけでは解析の精度との相関は小さい。Abaqus/CAE の値は、要素を強調して示すための既定の値で、警告と誤りを区別しない。

まとめると、許容の範囲の表を有する出典は Verdict である。ソルバーの警告の値は、Verdict の許容の範囲より緩い。例えば三角形のアスペクト比の最大値は 1.3 と 20、三角形の最大の角の最大値は 90° と 165° である。2 次要素の正規化ヤコビアンについて、許容の範囲を示す出典は発見していない。

出典は、前の節と同じである。

## 測度を計算するオープンソースのツール

| ツール | 版 | ライセンス | 測度 | inp | frd | VTK |
|---|---|---|---|---|---|---|
| Verdict | 1.4.5 | 修正 BSD 型 | 前の節の全て。三角柱とピラミッドの一部 | 参照しない。座標の配列を受け取る | 参照しない | 参照しない |
| VTK の vtkMeshQuality | 9.7.2 | BSD 型 | Verdict を呼ぶ。2 次の要素は一部の測度だけ | 参照しない | 参照しない | vtk、vtu を参照する |
| PyVista の cell_quality | 0.49.2（0.45 で導入） | MIT | VTK を呼ぶ。対応しない要素は $-1$。cell_quality_info が範囲を返す | 参照しない | 参照しない | 参照する |
| Gmsh | 4.15.2 | GPLv2+ | SICN、SIGE、gamma、Disto、minSJ | 出力する | 参照しない | 出力する |
| meshio | 5.3.5 | MIT | なし | Abaqus の inp を参照する | 参照しない | 参照する |
| cgx | 2.24 | GPL | JBIR、ASPR、MCA、eprop の品質 | 参照する | 参照する | なし |
| FreeCAD の FEM（feminout） | 1.1.4 | LGPL | なし | importInpMesh | importCcxFrdResults | importVTKResults |
| ccx2paraview | なし | GPL-3.0 | なし。frd を vtk と vtu に変換する | 参照しない | 参照する | 出力する |

アドオン FreeCAD-WAISO の $O(\delta)$ は、次の組で作成できる（仮説）。FreeCAD の feminout で inp と frd を参照し、節点と要素を VTK の型に写す。Verdict の式で測度を計算する。Verdict は BSD 型、FreeCAD は LGPL なので、両方をアドオンから呼べる。

まとめると、inp と frd を両方読み込むオープンソースは、cgx と FreeCAD の feminout である。3 形式を全て参照するものは、FreeCAD の feminout である。測度の計算は、Verdict（VTK、PyVista を含む）が受け持つ。meshio の Abaqus の読み込みが CalculiX の inp を全て参照できるかは、確認していない。

出典は次のとおりである。

- 本文の一部を参照したもの：vtkMeshQuality.h、PyVista の cell_quality.py と data_object.py、meshio の README、Verdict の README と LICENSE、FreeCAD 1.1.4 にある feminout の 3 ファイル（冒頭）
- 書誌を参照したもの：PyPI の vtk、pyvista、meshio、gmsh のページ、GitHub の ccx2paraview と Verdict のリポジトリーの情報

## 解の検証と要素の品質

cae-standards.md の GCI は、3 個の格子の解から離散化誤差を推定する。Celik ら（2008）は、細分を系統的にすることを求め、幾何学的に相似なセルを推奨する。要素の品質のしきい値は、この手順に入らない。

要素の形と誤差の関係を扱った研究は、次のとおりである。

| 研究 | 設定 | 結果 |
|---|---|---|
| Shewchuk（2002） | 線形要素（三角形と四面体）による補間の誤差の上界と、剛性行列の条件数 | 大きい角（180° に近い）は勾配の誤差を増やす。小さい角は条件数を悪くし、大きい角だけでは悪くしない |
| Lowrie ら（2011） | 高次の有限要素法のコード HiFi/SEL（スペクトル要素法）。方程式は移流、ポアソン、線形化した MHD の 3 種。変形はせん断、スキュー、四角形から三角形への変形 | ゆがみの種類によらず、収束の次数は保たれる。誤差はゆがみとともに増える。誤差の傾向は測度の傾向に似る |
| Diskin、Thomas（2012） | 節点中心の有限体積法。等方、異方、曲面の 3 種の格子と、節点をランダムに移動した格子 | 非構造格子の打切り誤差は、離散化誤差のよい推定にならない。多くの幾何の測度が許さないメッシュで、正確な解が得られる |

まとめると、要素品質のしきい値は、次の 2 種の要素を検出する。一つは、ヤコビアンが積分点で負になり、ccx が扱えない要素である。もう一つは、ソルバーの誤りの値（例えば MAPDL のヤコビアン比 1,000、最大の角 179.9°）を超える要素である。解の精度は、GCI と妥当性確認で評価する。品質の測度と GCI を一つの式で結んだ研究は、検出していない。

出典は次のとおりである。

- 本文を参照したもの：Shewchuk 2002（1、2 節）、Lowrie ら 2011（要旨、1 節、7 節）、Celik ら 2008（1〜4 ページ）
- 本文の一部を参照したもの：Diskin、Thomas 2012（要旨、1 節、結論）

## 要件との対応

| 要件の項目 | 一般化した問題 | その問題を扱った研究の結果 |
|---|---|---|
| 一般化（規則 $Q_d$ と違反 $V(\delta)$）と決定 21 | 要素の形の実数の測度に、区間のしきい値を適用する | Verdict は測度ごとに許容、正常、全体の 3 区間を規定する。MAPDL は警告と誤りの 2 値を規定する |
| 決定 28（inp、frd、VTK） | 形式の要素の型を、測度の要素の形に写す | ccx の立体とシェルの 10 種は、VTK の型に 1 対 1 で写る。測度は Verdict が計算する |
| 決定 10（所見の分類） | しきい値の違反を、重大な不適合と懸念事項に分類する | ccx はヤコビアンが負の要素を扱えない。Verdict の許容の範囲は、よい要素の範囲である |
| 決定 6（解析の報告書） | 要素の品質と解の検証の関係 | ゆがみは次数を保ち、誤差を増やす。精度は GCI で評価する |

## これから確認する点

この節の内容は、[mesh-quality-open-points.md](mesh-quality-open-points.md) にある。

