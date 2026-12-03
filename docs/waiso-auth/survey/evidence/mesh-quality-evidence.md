# メッシュの要素品質の測度としきい値：出典の記録

[mesh-quality.md](../mesh-quality.md) に書いた数値と主張の出典である。版、ライセンス、公式ページの内容は、全て 2026-11-24 に確認した。Verdict の 2 版のマニュアルは、節の番号で位置を示す。SAND2007-1751 を「Verdict 3 月版」、SAND2007-2853 を「Verdict 4 月版」と書く。

## Verdict と Knupp の測度

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| Verdict は、三角形、四角形、四面体、六面体の幾何の品質を測定するサブルーチンの集まりである | [Verdict 4 月版（SAND2007-2853）](https://github.com/sandialabs/verdict/raw/master/SAND2007-2853p.pdf) | 要旨 | 「Verdict is a collection of subroutines for evaluating the geometric qualities of triangles, quadrilaterals, tetrahedra, and hexahedra using a variety of metrics.」 |
| 許容の範囲は、よい要素が入る範囲である | [Verdict 3 月版（SAND2007-1751）](https://www.osti.gov/servlets/purl/901967) | 1.4 節 | 「Acceptable Range : Well-behaved elements will have metrics in this range.」 |
| 正常の範囲は、退化した要素を除く全ての要素が入る範囲である | 同上 | 1.4 節 | 「Normal Range : All elements except those with degeneracies will have metrics in this range.」 |
| 三角形のアスペクト比の式と許容の範囲 | Verdict 4 月版 | 4.2 節 | $q = L_{\max}/(2\sqrt{3}r)$、許容 [1, 1.3]、正常 [1, DBL_MAX] |
| 三角形の辺の比の許容の範囲 | 同上 | 4.6 節 | 許容 [1, 1.3] |
| 三角形の最大の角と最小の角の許容の範囲 | 同上 | 4.7、4.8 節 | 最大の角 [60°, 90°]、最小の角 [30°, 60°] |
| 三角形の正規化ヤコビアンの式と許容の範囲 | 同上 | 4.9 節 | $q = \frac{2\sqrt{3}}{3} J / L_{\max}$（$L_{\max}$ は 2 辺の長さの積の最大）、許容 [0.5, $2\sqrt{3}/3$] |
| 四角形のアスペクト比の式と許容の範囲 | 同上 | 5.2 節 | $q = L_{\max}(L_0+L_1+L_2+L_3)/(4A)$、許容 [1, 1.3]。表の見出しは「triangle aspect ratio」と誤記されている |
| 四角形の辺の比、最大の角、最小の角の許容の範囲 | 同上 | 5.5、5.8、5.11 節 | 辺の比 [1, 1.3]、最大の角 [90°, 135°]、最小の角 [45°, 90°] |
| 四角形の正規化ヤコビアンの式と範囲 | 同上 | 5.15 節 | 角の Jacobian を 2 本の辺の長さで割った値の最小。許容 [0.3, 1]、正常 [−1, 1] |
| 四角形の skew の式と許容の範囲（4 月版） | 同上 | 5.20 節 | $q = \lvert \hat X_1 \cdot \hat X_2 \rvert$、許容 [0, 0.5]、正方形で 0 |
| 四角形の skew の許容の範囲（3 月版） | Verdict 3 月版 | 5.20 節 | 許容 [0.5, 1]、正方形で 1 |
| 四角形の warpage の許容の範囲（4 月版） | Verdict 4 月版 | 5.23 節 | 許容 [0.3, 1]、正常 [−1, 1]、正方形で 0 |
| 四角形の warpage の許容の範囲（3 月版） | Verdict 3 月版 | 5.23 節 | 許容 [0, 0.7]、正常 [0, 2]、正方形で 0 |
| Verdict の現行のコードの warpage は、二つの内積の最小の 3 乗である | [V_QuadMetric.cpp](https://raw.githubusercontent.com/sandialabs/verdict/master/V_QuadMetric.cpp) | quad_warpage | `warpage = warpage * warpage * warpage;` |
| Verdict の現行のコードの四角形の等角 skew | 同上 | quad_equiangle_skew | `skew_max = (min_max_angle[1] - 90.0) / 90.0;` |
| 四面体の辺の比とアスペクト比の式と許容の範囲 | Verdict 4 月版 | 6.1、6.6 節 | 辺の比 $L_{\max}/L_{\min}$ は [1, 3]、アスペクト比 $L_{\max}/(2\sqrt{6}r)$ は [1, 3] |
| 四面体の最小の二面角の式と許容の範囲 | 同上 | 6.11 節 | $q = \min_i \alpha_i$、許容 [40°, $\frac{180°}{\pi}\arccos\frac{1}{3}$]、正四面体で約 70.528779° |
| 四面体の正規化ヤコビアンの式と許容の範囲（4 月版） | 同上 | 6.14 節 | $q = \sqrt{2}J/\lambda_{\max}$、許容 [1/2, 1]、正常 [−1, 1] |
| 四面体の正規化ヤコビアンの許容の範囲（3 月版） | Verdict 3 月版 | 6.13 節 | 許容 [1/2, $\sqrt{2}/2$]、正常 [$-\sqrt{2}/2$, $\sqrt{2}/2$] |
| 六面体の正規化ヤコビアンの式と範囲 | Verdict 4 月版 | 7.11 節 | 角と中心の 9 個の正規化した行列式の最小。許容 [0.5, 1]、正常 [−1, 1] |
| 六面体の辺の比には許容の範囲がない | 同上 | 7.4 節 | 許容の欄は「–」 |
| 六面体の最大の辺の比と skew の許容の範囲 | 同上 | 7.6、7.16 節 | 最大の辺の比（主軸の長さの比）[1, 1.3]、skew [0, 0.5] |
| Verdict 4 月版の参考文献 [5] と [6] は Knupp の論文である | 同上 | 参考文献 | [5] Knupp 2000（IJNME 48）、[6] Knupp 2003（FEAD 39） |
| Verdict 1.3 で三角柱とピラミッドの測度と、一部の高次の要素の実装を追加した | [Verdict の README](https://github.com/sandialabs/verdict) | Changelog | 「Some existing metrics implemented for pyramid and wedge elements」 |
| 10 節点の四面体の正規化ヤコビアンは別の実装を使う | [V_TetMetric.cpp](https://raw.githubusercontent.com/sandialabs/verdict/master/V_TetMetric.cpp) | tet_scaled_jacobian | `if(num_nodes == 10) return tet10_scaled_jacobian_impl(coordinates);` |
| Verdict の最新のタグは 1.4.5、ライセンスは修正 BSD 型である | [Verdict の LICENSE](https://raw.githubusercontent.com/sandialabs/verdict/master/LICENSE) | 全文 | 再配布の 3 条件を持つ BSD 型の文 |
| Knupp は、Jacobian 行列を参照要素の行列で重み付けして、節点によらない行列 $T$ を作る | [Knupp 2001（SIAM J. Sci. Comput. 23）](https://users.dcc.uchile.cl/%7Ecgallegu/cc60q/quality_meshes.pdf) | 5 節 | 「The matrix T = AW −1 between the reference and physical elements does not depend on which node one chooses to compute」 |
| $n/\kappa(T)$ は代数的な形状の測度である | 同上 | 命題 9.3 | 「f(T) = n/κ(T) is an algebraic shape metric.」 |
| 非単体の要素では、角ごとの $T_k$ の最小を取る | 同上 | 命題 14.1 | 「f({Tk}) = mink{n/κ(Tk)} is an algebraic shape metric for nonsimplicial elements.」 |

## ソルバーとメッシャーの判定

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| cgx の Show Bad Elements は、積分点で負の Jacobian を持つ要素を示し、ccx はその要素を扱えない | [cgx 2.24 のマニュアル](http://www.dhondt.de/cgx_2.24.pdf) | 7.2.2 節 | 「The solver ccx can not deal with those elements.」 |
| cgx が検査する要素は TET と HEX だけである | 同上 | 7.2.2 節 | 「So far, only TET and HEX elements are checked.」 |
| cgx の eqal の 3 個の測度と対応する要素 | 同上 | 9.31 節 | JBIR は he8、he20、te10、ASPR は he8、he20、MCA は he8 |
| cgx の JBIR の定義 | 同上 | 9.31 節 | 「jbir = xsj-max / xsj-min」 |
| cgx の eqal の値 0 は検査をしないことを表す | 同上 | 9.31 節 | 「lists the current element quality thresholds (0==oﬀ)」 |
| cgx の eprop の品質は、最長辺と内接球の半径の比に比例し、正四面体で 1 である | 同上 | 9.30 節 | 「The quality measure used is proportional to the ratio of the longest edge divided by the radius of the inscribed sphere.」 |
| frd の要素の型の番号 | 同上 | 10 節 | he8 は 1、pe6 は 2、te4 は 3、he20 は 4、pe15 は 5、te10 は 6、tr3 は 7、tr6 は 8、qu4 は 9、qu8 は 10、be2 は 11、be3 は 12 |
| ccx の四面体の品質 $Q_i$ の式 | [ccx 2.24 のマニュアル](http://www.dhondt.de/ccx_2.24.pdf) | 10.13 節、式 (992) | $Q_i = \frac{\sqrt{6}}{12}\frac{L_i (\sum S)_i}{3\max(V_i, 10^{-30})}$ |
| ccx の再メッシュは、品質が 10 を超える外側のスリバーを除く | 同上 | 10.13 節 | 「the quality exceeds the value of 10」 |
| ccx の 2 次の四面体の品質 $Q^*_i$ は、積分点の Jacobian の差を使う | 同上 | 10.13 節、式 (995) | 「the largest diﬀerence of the Jacobian determinant at the integration points will be taken as measure」 |
| *NO ANALYSIS は Jacobian の行列式を確認する | 同上 | 7.93 節 | 「the set of equations is built but not solved (the Jacobian determinant is checked)」 |
| C3D4 は構造の計算に向かず、C3D10 を推奨する | 同上 | 6.2.6 節 | 「Please use the 10-node tetrahedral element instead.」 |
| CalculiX は GNU GPL で保護される | 同上 | 8 節 | 「the present software is protected by the GNU General Public License」 |
| Ansys MAPDL のアスペクト比の既定の値 | [Ansys MAPDL Theory Reference 2026 R1](https://ansyshelp.ansys.com/public/Views/Secured/corp/v261/en/ans_thry/thy_et7.html) | 12.1.3〜12.1.5 節、表 12.1 | 警告 20、誤り $10^6$ |
| Ansys は、アスペクト比だけでは解析の精度との相関が小さいとする | 同上 | 12.1.3 節 | 「aspect ratio alone has little correlation with analysis accuracy」 |
| Ansys の平行の偏りの既定の値 | 同上 | 表 12.2 | 中間節点なし 警告 70°、誤り 150°。あり 警告 100°、誤り 170° |
| Ansys の最大の角の既定の値 | 同上 | 表 12.3 | 三角形 165°、179.9°。四角形で中間節点なし 155°、179.9°。あり 165°、179.9° |
| Ansys のヤコビアン比の定義と、符号が違うときの値 | 同上 | 12.1.10 節 | 最大と最小の RJ の比。符号が違うときは −100 |
| Ansys のヤコビアン比の既定の値 | 同上 | 表 12.4 | 警告 30、誤り 1,000。LSTET,ON では 10 と 40 |
| Ansys の反りの係数の既定の値 | 同上 | 表 12.5 | SHELL181 型 1 と 5、膜だけのシェル 0.02 と 0.2、立体の四角形の面 0.2 と 0.4 |
| Ansys Meshing の skewness の区分 | [Ansys Meshing User's Guide 2026 R1](https://ansyshelp.ansys.com/public/Views/Secured/corp/v261/en/wb_msh/msh_skewness.html) | Skewness | 1 は degenerate、0.9〜1 未満は bad (sliver)、0.75〜0.9 は poor |
| Ansys Meshing のよいメッシュの skewness | 同上 | Skewness | 「Quality meshes have a skewness value of approximately 0.1 for 2D and 0.4 for 3D.」 |
| Ansys の等体積の skewness の最適な大きさ | 同上 | Skewness | 「the optimal cell size is the size of an equilateral cell with the same circumradius」 |
| Abaqus/CAE の既定の形状の基準 | [Abaqus/CAE User's Guide 2016](https://ceae-server.colorado.edu/v2016/books/usi/pt03ch17s06s01.html) | 17.6.1 節、表 17–2 | 形状係数 三角形 0.01、四面体 0.0001。角 三角形と四面体 5° と 170°、四角形、六面体、三角柱 10° と 160°。アスペクト比 10 |
| Abaqus/CAE の形状係数の範囲 | 同上 | 17.6.1 節 | 「The shape factor ranges from 0 to 1, with 1 indicating the optimal element shape and 0 indicating a degenerate element.」 |
| Abaqus/CAE の幾何の偏差の係数の既定の値 | 同上 | 17.6.1 節 | 0.2 を超える要素を強調する |
| code_aster の VERI_MAIL は潰れた要素を検査する | [code_aster U4.21.01](https://docaster-en-codeaster-doc-4113bb35b8213385c636b94f1536856d7f617.gitlab.io/manuals/man_u/u4/u4.21.01/Op_randes.html) | 3.3 節 | 潰れの度合いは最短辺と最長辺の長さの比 Amin/Amax である |
| code_aster の APLAT の既定の値 | [code_aster U4.21.01 の構文](https://docaster-en-codeaster-doc-4113bb35b8213385c636b94f1536856d7f617.gitlab.io/manuals/man_u/u4/u4.21.01/Syntaxe.html) | 2 節 | 「APLAT = float (default: 0.001)」 |
| code_aster の MACR_INFO_MAIL の品質の定義 | [code_aster U7.03.02](https://docaster-en-codeaster-doc-4113bb35b8213385c636b94f1536856d7f617.gitlab.io/manuals/man_u/u7/u7.03.02/Op_randes.html) | 3.3 節 | 三角形は最長辺と内接円の半径の比、四面体は最長辺と内接球の半径の比、六面体は内接する四面体の最悪の値。正三角形などで 1 |
| code_aster の品質の目安 | 同上 | 3.3 節 | 「If we observe that the maximum quality exceeds 100, even 1,000 or 100,000, we must be worried」 |
| Gmsh の SICN と SIGE の意味 | [Gmsh 4.15.2 のリファレンスマニュアル](https://gmsh.info/doc/texinfo/gmsh.html) | FAQ | 「negative values of SICN and SIGE indicate tangled elements」 |
| Gmsh の IGE は、六面体で正規化ヤコビアンである | 同上 | FAQ | 「For hexahedra, the measure is the well-known "scaled Jacobian" as defined in the hexahedral community.」 |
| Gmsh の測度の種類と既定の値 | 同上 | Mesh.QualityType | 0 は SICN、1 は SIGE、2 は gamma、3 は Disto（minJ/maxJ）。既定は 2 |
| Gmsh の四面体の最適化のしきい値 | 同上 | Mesh.OptimizeThreshold | 「Optimize tetrahedra that have a quality below ...」、既定 0.3 |
| Gmsh の出力の形式に inp と vtk がある | 同上 | -format | 「unv, vtk, ... inp, ...」 |

## ツール

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| vtkMeshQuality の対応する要素の型 | [vtkMeshQuality.h](https://gitlab.kitware.com/vtk/vtk/-/raw/master/Filters/Verdict/vtkMeshQuality.h) | 各関数の @note | 例：TetScaledJacobian は「vtkTetra and vtkQuadraticTetra」、HexScaledJacobian は「vtkHexahedron」 |
| vtkMeshQuality の LinearApproximation | 同上 | LinearApproximation | 2 次の要素を線形の要素として扱った 2 番目の配列を出す |
| VTK の要素の型の番号 | [vtkCellType.h](https://gitlab.kitware.com/vtk/vtk/-/raw/master/Common/DataModel/vtkCellType.h) | 列挙 | TRIANGLE 5、QUAD 9、TETRA 10、HEXAHEDRON 12、WEDGE 13、QUADRATIC_TRIANGLE 22、QUADRATIC_QUAD 23、QUADRATIC_TETRA 24、QUADRATIC_HEXAHEDRON 25、QUADRATIC_WEDGE 26 |
| VTK のライセンスは BSD 型、PyPI の版は 9.7.2 | [VTK の Copyright.txt](https://gitlab.kitware.com/vtk/vtk/-/raw/master/Copyright.txt)、[PyPI](https://pypi.org/project/vtk/) | 全文、版 | 3 条件の BSD 型の文、9.7.2 |
| PyVista の cell_quality は 0.45 で入り、対応しない要素に −1 を入れる | [PyVista の data_object.py](https://raw.githubusercontent.com/pyvista/pyvista/main/pyvista/core/filters/data_object.py) | cell_quality | 「Cell types not supported by this filter or undefined quality of supported cell types will have an entry of ``-1``.」 |
| PyVista の cell_quality_info は Verdict 4 月版の範囲を持つ | [PyVista の cell_quality.py](https://raw.githubusercontent.com/pyvista/pyvista/main/pyvista/core/utilities/cell_quality.py) | _CELL_QUALITY_INFO | 例：`Info(TETRA, 'scaled_jacobian', (0.5, 1.0), (-1.0, 1.0), (-INF, INF), 1.0)` |
| PyVista の版とライセンス | [PyPI](https://pypi.org/project/pyvista/) | 版 | 0.49.2、MIT |
| meshio は Abaqus の inp と VTK、VTU を読み書きし、frd を挙げない | [meshio の README](https://github.com/nschloe/meshio) | 形式の一覧 | Abaqus（.inp）、VTK（.vtk）、VTU（.vtu）を含む 29 形式 |
| meshio の版とライセンス | [PyPI](https://pypi.org/project/meshio/) | 版 | 5.3.5、MIT |
| Gmsh の版とライセンス | [PyPI](https://pypi.org/project/gmsh/) | 版 | 4.15.2、GPLv2+ |
| ccx2paraview は frd を vtk と vtu に変換し、GPL-3.0 である | [ccx2paraview](https://github.com/calculix/ccx2paraview) | リポジトリーの情報 | 「CalculiX to Paraview converter (frd to vtk/vtu).」 |
| FreeCAD の FEM は、inp、frd、VTK の読み込みを持ち、LGPL である | D:\Programs\FreeCAD\Mod\Fem\feminout（FreeCAD 1.1.4） | importInpMesh.py、importCcxFrdResults.py、importVTKResults.py の冒頭 | 「GNU Lesser General Public License (LGPL)」 |

## 解の検証と要素の品質

| 主張 | 出典のリンク | 位置 | 出典の値か一文 |
|---|---|---|---|
| GCI の格子の細分は系統的にし、相似なセルが望ましい | [Celik ら 2008](https://www.asme.org/wwwasmeorg/media/ResourceFiles/Shop/Journals/JFENumAccuracy.pdf) | 4 ページ、手順 2 | 「Use of geometrically similar cells is preferable.」 |
| 勾配の誤差を大きくするのは大きい角である | [Shewchuk 2002](https://people.eecs.berkeley.edu/~jrs/papers/elemj.pdf) | 1 節 | 「The enemy is large angles: the error in the gradient can grow arbitrarily large as angles approach 180◦.」 |
| 小さい角は剛性行列の条件を悪くする | 同上 | 1 節 | 「unlike with interpolation errors, small angles are deleterious and large ones (alone) are not」 |
| ゆがみは収束の次数を保ち、誤差を大きくする | [Lowrie ら 2011（J. Comput. Phys. 230）](https://www.aa.washington.edu/sites/aa/files//research/cpdlab/docs/Lowrie_JCP2011.pdf) | 要旨 | 「the spatial spectral convergence rates are preserved for all considered distortion types, while the total error increases with the degree of distortion」 |
| 多くの測度は解の精度との全体の相関が強くない | 同上 | 1 節 | 「Many metrics do not show a strong global correlation to solution accuracy」 |
| 有限体積法では、非構造格子の打切り誤差は離散化誤差のよい推定にならない | [Diskin、Thomas 2012（NASA NTRS 20120001451）](https://ntrs.nasa.gov/api/citations/20120001451/downloads/20120001451.pdf) | 1 節 | 「truncation errors of FVD schemes on unstructured grids are not reliable estimators of discretization errors」 |
| CFD の実務の解は、多くの幾何の測度が許さないメッシュで得られる | 同上 | 1 節 | 「accurate solutions are computed on practical meshes that would be characterized as unacceptable by most geometric mesh quality metrics」 |

## 経緯

- 2026-11-24：method.md、decisions.md、cad/formalization.md、cad/addon.md、bootstrap.md のフェーズ 2、cae-standards.md を読んだ。
- Verdict の 2 版のマニュアル、Knupp 2001、ccx と cgx の 2.24 のマニュアル、Shewchuk 2002、Celik ら 2008、Lowrie ら 2011、Diskin と Thomas の論文は、curl でスクラッチパッドの新しいディレクトリーに置いた。PyMuPDF を `-I` 付きの Python で実行し、テキストにした。PyMuPDF は uv の一時の環境で使った。
- Verdict の測度の表は、マニュアルのテキストから節ごとに抜き出した。3 月版と 4 月版で、四角形の skew と warpage、四面体の正規化ヤコビアンの範囲が違った。PyVista の cell_quality_info は 4 月版の値を持つ。
- 4 月版の warpage の式（$1 - \min\{\cdot\}$）と、表の許容の範囲 [0.3, 1] は、正方形の値 0 と合わない。Verdict の現行のコードを読み、式は内積の最小の 3 乗で、平らな四角形で 1 であることを確認した。
- ccx の四面体の品質 $Q_i$ は、内接球の半径 $r = 3V/\sum S$ を代入すると、Verdict の四面体のアスペクト比 $L_{\max}/(2\sqrt{6}r)$ と同じ式になる。この等式は、この調査で式を変形して確認した。
- Ansys のヘルプの公開のページは WebFetch で読めた。式の一部は画像で、本文の文字では読めなかった。等角 skew の式は、Verdict のコードの実装から写した。
- Abaqus の 2017 年版のドキュメントの MIT のミラーは HTTP 410 を返した。2016 年版のミラー（コロラド大学）を読んだ。
- code_aster の英語のドキュメントは機械翻訳で、要素（maille）を mesh と訳している。値と式だけを写した。
- NAFEMS の要素のゆがみの資料（R0012 など）は、本文が会員向けで参照できなかった。
- Knupp の「Remarks on Mesh Quality」（2007）は、Sandia のページに要旨がなかった。
