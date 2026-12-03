# アドオン FreeCAD-WAISO の定式化

## 範囲

このファイルは、FreeCAD のアドオン FreeCAD-WAISO の入力と出力の型を規定する。記号は [formalization.md](formalization.md) による。$M$ は FreeCAD のドキュメント（.FCStd）で、$\delta$ は成果物のファイルである。

## 略語

このファイルで使用する略語の元の用語は、次のとおりである。

- PMI：製品と製造の情報（Product and Manufacturing Information）
- GVP：形状の検証用のプロパティー（Geometric Validation Properties）
- OCCT：Open CASCADE Technology
- SFA：NIST（米国国立標準技術研究所）の STEP File Analyzer and Viewer
- CAx-IF：CAx Implementor Forum（STEP の実装の推奨手順を出力する団体）
- STEP：ISO 10303（Standard for the Exchange of Product model data）
- AP242：STEP の応用規格 242（ISO 10303-242）
- JSON：JavaScript Object Notation
- API：アプリケーションのプログラムのインターフェース（Application Programming Interface）
- VTK：Visualization Toolkit
- MAPDL：Ansys Mechanical APDL（APDL は Ansys Parametric Design Language）
- ccx：CalculiX CrunchiX（CalculiX のソルバー）
- PyPI：Python Package Index

## アドオンの保存先と部分

アドオンは src/FreeCAD-WAISO に置く。アドオンは、ライターが記載する（決定 27、29）。アドオンは、FreeCAD のユーザー用の Mod ディレクトリーに追加して使用する。アドオンは、FreeCAD のインストール先のファイルを編集しない。ほかの端末にも、同じ手順で入れられる。アドオンの関数は、freecad-mcp の execute_code と FreeCADCmd から呼べる。waiso_for_cad は、FreeCADCmd でアドオンを呼び、結果を JSON で受け取って所見にする。アドオンは、次の 3 個の部分から成る。

- PMI、保存したビュー、GVP のプロパティー
- AP242 の出力 $W_{242}$。PMI の検証用のプロパティーも記載する
- メッシュと結果の読み込み $R_{\mathrm{fmt}}$ と、要素の品質の測度 $O(\delta)$

## PMI、保存したビュー、GVP のプロパティー

アドオンは、FreeCAD のドキュメント $M$ に、PMI と保存したビューのオブジェクトを追加する。$S(M)$ は $M$ の立体の集合、$P(M)$ は PMI のオブジェクトの集合、$V(M)$ は保存したビューのオブジェクトの集合である。PMI のオブジェクト $p$ は、次のプロパティーを有する。

```math
p = (\tau(p),\ g(p),\ v(p),\ a(p)), \qquad
\tau(p) \in \{\text{寸法},\ \text{幾何公差},\ \text{データム}\}, \qquad
g(p) \subseteq \mathrm{faces}(S(M)) \cup \mathrm{edges}(S(M))
```

$g(p)$ は、PMI が指す面と辺である。$a(p)$ は表示の PMI である。$a(p)$ は、注記を置く平面と位置を有する。$v(p)$ は、型ごとに次の値を有する。

| $\tau(p)$ | $v(p)$ |
|---|---|
| 寸法 | 寸法の種類（長さ、直径、半径、角度）、呼び値、上と下の許容差か ISO 286 の公差クラス |
| 幾何公差 | 公差の特性、公差の値、データムの参照の並び |
| データム | データムの文字 |

保存したビュー $w \in V(M)$ は、次のものを有する。

- カメラの向きと位置
- ビューに表示する立体の集合 $S(w) \subseteq S(M)$
- ビューに表示する PMI の集合 $P(w) \subseteq P(M)$

GVP は、立体ごとの体積、表面積、重心である。アドオンは、FreeCAD の Shape の Volume、Area、CenterOfMass から GVP を計算し、立体のプロパティーに有する。

```math
G(M) = \{\, (s,\ k,\ x_k(s)) : s \in S(M),\ k \in \{\text{体積},\ \text{表面積},\ \text{重心}\} \,\}
```

## AP242 の出力

$W_{242}$ は、$(S(M), P(M), V(M), G(M))$ から、OCCT の XCAF（Extended Common Application Framework）のドキュメントを組む。そして、STEPCAFControl_Writer で、スキーマの設定を、AP242 の DIS（国際規格案。Draft International Standard）を表す AP242DIS にして出力する。OCCT 7.8.1 は、保存したビューと、PMI の検証用のプロパティーを STEP に記載しない。そのため、$W_{242}$ は、STEPCAFControl_Writer が記載したファイルのテキストに、$V(M)$ の実体と、PMI の検証用のプロパティー $Q(M)$ の実体を追加する。$Q(M)$ は、次の節で規定する。

```math
W_{242} : \bigl(S(M),\ P(M),\ V(M),\ G(M)\bigr) \mapsto \delta_{\text{MDL}}
```

| FreeCAD のプロパティー | XCAF のオブジェクト | AP242 の実体 |
|---|---|---|
| $\tau(p) = \text{寸法}$ | XCAFDimTolObjects_DimensionObject | DIMENSIONAL_SIZE、DIMENSIONAL_LOCATION |
| $\tau(p) = \text{幾何公差}$ | XCAFDimTolObjects_GeomToleranceObject | GEOMETRIC_TOLERANCE とその下位の型 |
| $\tau(p) = \text{データム}$ | XCAFDimTolObjects_DatumObject | DATUM |
| $a(p)$ | 上の 3 個のオブジェクトの表示の形状 | 表示の PMI |
| $w \in V(M)$ | XCAFView_Object。STEPCAFControl_Writer は、このオブジェクトを記載しない | 保存したビュー（CAMERA_MODEL_D3 と DRAUGHTING_MODEL）。実体の形は、CAx-IF が公表した PMI の推奨手順（版 4.1）の 9.4 節による。記載した後のファイルに追加する |
| $G(M)$ | XCAFDoc_Volume、XCAFDoc_Area、XCAFDoc_Centroid | 検証用のプロパティー |
| $Q(M)$ | なし。STEPCAFControl_Writer は記載しない | PMI の検証用のプロパティー（PROPERTY_DEFINITION の名前は 'pmi validation property'）。実体の形は、CAx-IF の PMI の推奨手順（版 4.1）の 10 章による。記載した後のファイルに追加する |

SFA が $\delta_{\text{MDL}}$ から計数した PMI、GVP、保存したビューの数は、$M$ のプロパティーの数と一致する。SFA の構文の検査は、誤りを出さない。

```math
n_{\text{SFA}}(\delta_{\text{MDL}}, \tau) = \bigl|\{\, p \in P(M) : \tau(p) = \tau \,\}\bigr|, \qquad
n^{\text{GVP}}_{\text{SFA}}(\delta_{\text{MDL}}) = |G(M)| = 3\,|S(M)|, \qquad
n^{\text{view}}_{\text{SFA}}(\delta_{\text{MDL}}) = |V(M)|
```

$n^{\text{view}}_{\text{SFA}}$ は、SFA が計数した CAMERA_MODEL_D3 の数である。$R_{\text{OCCT}}$ は、OCCT 7.8.1 の STEPCAFControl_Reader で $\delta_{\text{MDL}}$ を XCAF に読み戻す写像である。読み戻したビュー $w'$ は、名前で $M$ のビュー $w$ に対応する。ビューの数と、各ビューに表示する立体と PMI の数は一致する。

```math
\bigl|V(R_{\text{OCCT}}(\delta_{\text{MDL}}))\bigr| = |V(M)|, \qquad
|S(w')| = |S(w)|, \qquad |P(w')| = |P(w)| \quad (w \in V(M))
```

2026-11-24 に、次の 2 点を確認した（[bootstrap.md](../bootstrap.md) のフェーズ 6）。

- アドオンが XCAF の API を呼ぶのに使用する Python のバインディングは、cadquery-ocp 7.8.1.1.post1 である。このバインディングは、FreeCAD 1.1.4 と同じ OCCT 7.8.1 を使用する。
- OCCT 7.8.1 の STEPCAFControl_Writer は、保存したビューを AP242 に記載しない。OCCT のユーザーガイド（dox/user_guides/step/step.md）にも、「Saved Views are not exported by OCCT.」とある。そのため、アドオンは、記載した後のファイルにビューの実体を追加する。

### PMI の検証用のプロパティー

$Q(M)$ は、PMI の検証用のプロパティーの値の集合である。値は、$M$ の PMI とビューから計数する。STEP の実体からは計数しない。式の記号は、次のとおりである。

- $P_s$：最初の参照が立体 $s$ を指す PMI の集合
- $r_2(p)$：寸法 $p$ の第 2 の参照
- $\ell(p)$：データム $p$ の文字
- $d(p) = (d_1, \dots, d_m)$：幾何公差 $p$ のデータムの参照の並び

```math
\begin{aligned}
P_s^{\tau} &= \{\, p \in P_s : \tau(p) = \tau \,\}, \qquad
L_s = \{\, p \in P_s^{\text{寸法}} : r_2(p) \neq \emptyset \,\}, \qquad
V_s = \{\, w \in V(M) : s \in S(w) \lor S(w) = \emptyset \,\} \\
q_s &= \bigl(\, |P_s|,\ |L_s|,\ |P_s^{\text{寸法}}| - |L_s|,\ |P_s^{\text{幾何公差}}|,\ 0,\ |\{\ell(p) : p \in P_s^{\text{データム}}\}|,\ 0,\ |P_s|,\ |V_s| \,\bigr) \\
t(p) &= \begin{cases} d_1 \texttt{,} d_2 \texttt{,} \cdots \texttt{,} d_m & (m \ge 1) \\ \texttt{none} & (m = 0) \end{cases} \\
Q(M) &= \{\, (s,\ q_s) : s \in S(M) \,\} \cup \{\, (p,\ t(p)) : p \in P(M),\ \tau(p) = \text{幾何公差} \,\}
\end{aligned}
```

$q_s$ の 9 個の値は、立体 $s$ の PRODUCT_DEFINITION_SHAPE に付ける INTEGER_REPRESENTATION_ITEM の値である。名前は、順に次のとおりである。

| 名前 | 推奨手順の節 |
|---|---|
| number of semantic pmi elements | 10.1.1.1 |
| number of dimensional locations、number of dimensional sizes、number of geometric tolerances、number of composite tolerances、number of datums、number of datum targets | 10.1.1.2（表 22） |
| number of annotations | 10.2.1.1 |
| number of views | 10.2.1.2（表 28） |

アドオンは複合公差とデータムターゲットを作成しないので、その 2 個の値は 0 である。10.1.1.2 節の注（note）は、表 22 の数を、0 の型も含めて全て記載することを求める。データムは文字ごとに計数する。STEPCAFControl_Writer は、文字が同じデータムを 1 個の DATUM に記載するからである。注記の数（number of annotations）は $|P_s|$ である。アドオンは、全ての PMI に表示の PMI $a(p)$ を付けるからである。$t(p)$ は、幾何公差の実体に付ける DESCRIPTIVE_REPRESENTATION_ITEM 'datum references' の値である（10.1.3.2 節の表 24）。

検査 pmi（src/WAISO-harness/waiso_for_cad/checks/validation.py）は、表 22 の 6 個の数と $t(p)$ を、STEP の実体から再計数した値と比べる。$n_r$ は、検査 pmi が $\delta_{\text{MDL}}$ の実体から再計数した値である。$Q(M)$ の値は、検査 pmi が再計数した値と一致する。

```math
q_{s,k} = n_r(\delta_{\text{MDL}}, k) \quad (k \in \text{表 22 の 6 個の名前},\ |S(M)| = 1), \qquad
t(p) = n_r(\delta_{\text{MDL}}, p) \quad (\tau(p) = \text{幾何公差})
```

検査 pmi は、表 22 の数を、プロパティーを付けた部品ごとに比べる。PMI の実体は、参照をたどって最初に着く PRODUCT_DEFINITION_SHAPE の部品の数に含める（src/WAISO-harness/waiso_for_cad/checks/validation.py の owner）。そのため、立体が 2 個以上のファイルでも、部品ごとの数が一致する。

試験のモデルで、この節と前の節の式が成り立つことを確認した。数は、src/FreeCAD-WAISO/tests/README.md の「STEP の出力の試験の結果」の節にある。

## メッシュと結果の読み込みと、要素の品質の測度

$R_{\mathrm{fmt}}$ は、inp、frd、VTK のファイルを参照し、次のものを返す。

- 節点の座標 $X$
- 要素の集合 $\mathcal{E}$
- 結果の欄 $F$

$\mathcal{N}$ は節点の集合、$\kappa(e)$ は要素 $e$ の種類である。inp では $F = \emptyset$ である。

```math
R_{\mathrm{fmt}} : \delta \mapsto \bigl(X : \mathcal{N} \to \mathbb{R}^3,\ \ \mathcal{E},\ \ F : \text{欄の名前} \rightharpoonup (\mathcal{N} \rightharpoonup \mathbb{R}^{k})\bigr), \qquad
N^{\mathrm{node}} = |\mathcal{N}|, \quad N^{\mathrm{elem}} = |\mathcal{E}|
```

アドオンは、$R_{\mathrm{fmt}}$ が返す $X$ と $\mathcal{E}$ から、要素の品質の測度 $m_t(e)$ を計算する（$t \in \mathcal{K}_{\text{mesh}}$）。$\mathcal{K}_{\text{mesh}}$ は、Verdict と MAPDL の測度と $J_{\min}$ から成る集合である（決定 30）。Verdict は、要素の品質の測度のライブラリーである。VTK の vtkMeshQuality は、Verdict の測度を計算する。Verdict と MAPDL の測度は、[formalization.md](formalization.md)「メッシュ」の節にある 7 個の族の測度である。測度の式は、[survey/mesh-quality.md](../survey/mesh-quality.md)「測度の式」にある。Verdict が 2 次の要素の式を有しない測度では、アドオンは、2 次の要素の測度を角の節点で計算する（同じファイルの「形式と要素の種類」）。アドオンは、要素の種類と測度の組ごとに、最小と最大を返す。$m_t(e) \notin [\theta^{\mathrm{lo}}, \theta^{\mathrm{hi}}]$ を満たす $e$ があることは、最小が $\theta^{\mathrm{lo}}$ より小さいか、最大が $\theta^{\mathrm{hi}}$ より大きいことと同じである。そのため、$\psi^{\mathrm{rng}}_f$、$\psi^{\mathrm{err}}_f$、$\psi_{\text{neg}}$ は、$O(\delta)$ から決定される。

```math
O(\delta) = \Bigl\{\, \bigl(\kappa,\ t,\ \min_{\kappa(e) = \kappa} m_t(e),\ \max_{\kappa(e) = \kappa} m_t(e)\bigr) : \kappa \in \kappa(\mathcal{E}),\ t \in \mathcal{K}_{\text{mesh}} \,\Bigr\}
```

mesh-count と mesh-quality の述語は、[formalization.md](formalization.md)「メッシュ」の節にある。

### 実装と版

アドオンは、$R_{\mathrm{fmt}}$ と $O(\delta)$ を、src/FreeCAD-WAISO/mesh_reader に置く。使用する実装と版は、次のとおりである。VTK と NumPy の版は、2026-11-24 に PyPI で確認した。FreeCAD の版は、D:/Programs/FreeCAD に追加した版である。

| 段 | 実装 | 版 |
|---|---|---|
| inp と frd を参照する | FreeCAD の feminout の importInpMesh.read_inp と importCcxFrdResults.read_frd_result。FreeCADCmd で実行する | FreeCAD 1.1.4 |
| vtk と vtu を参照する | VTK の vtkXMLUnstructuredGridReader と vtkDataSetReader | VTK 9.7.2 |
| Verdict の測度 | VTK の vtkMeshQuality | VTK 9.7.2 |
| MAPDL の測度と $J_{\min}$ | mesh_reader が、VTK の形状関数の微分（InterpolateDerivs）と NumPy で計算する | VTK 9.7.2、NumPy 2.5.4 |

$\mathcal{K}_{\text{mesh}}$ の族ごとの測度の一覧と、2 次の要素で角の節点を使用する測度の一覧は、src/FreeCAD-WAISO/mesh_reader/README.md にある。

### 結果の JSON

`python -m mesh_reader <δ のパス>` は、次のキーの JSON を、標準出力の最後の行に記載する。

| キー | 値 |
|---|---|
| nodes | $N^{\mathrm{node}}$ |
| elements | $N^{\mathrm{elem}}$。はりの要素も計数する |
| element_types | $\kappa$ の名前から、$\lvert\{e \in \mathcal{E} : \kappa(e) = \kappa\}\rvert$ への辞書 |
| fields | 結果の欄の名前 $f$ から、$\lvert\mathrm{dom}\,F(f)\rvert$ への辞書。inp では空の辞書である |
| quality | $O(\delta)$ の要素 $(\kappa, t, \min, \max)$ を、配列 `[kappa, measure, min, max]` にした列 |

measure の値は、次のとおりである。

- Verdict の測度：vtkMeshQuality の名前（例：scaled_jacobian）
- MAPDL の測度：接頭辞 mapdl_ を付けた名前（例：mapdl_jacobian_ratio）
- $J_{\min}$：j_min

frd の欄の名前は「欄[結果の組の番号]」（例：disp[1]）である。

2026-11-24 に、FreeCAD 1.1.4 に付く ccx 2.22 で解いた解析を参照して、次の 2 点を確認した（src/FreeCAD-WAISO/tests/README.md）。

- 立体の要素（C3D20R）だけの解析では、inp と frd の $N^{\mathrm{node}}$ と $N^{\mathrm{elem}}$ が一致する。
- シェル（S8R）の解析では、ccx が frd でシェルを立体の要素に展開する。そのため、frd の $N^{\mathrm{node}}$ は inp の $N^{\mathrm{node}}$ より大きい。$N^{\mathrm{elem}}$ は一致し、要素の種類は inp で quad8、frd で hexa20 である。試験の数は、src/FreeCAD-WAISO/tests/README.md にある。

## 参照するドキュメント

- [formalization.md](formalization.md)：CAD の検査の定式化と記号
- [bootstrap.md](../bootstrap.md)：フェーズ 6 の確認
- [survey/mesh-quality.md](../survey/mesh-quality.md)：測度の式、要素の種類、しきい値の調査
- src/FreeCAD-WAISO/tests/README.md：試験の手順と結果
- [decisions.md](../decisions.md)：決定 27〜30
- src/WAISO-harness/waiso_for_cad/checks/validation.py：検査 pmi。$Q(M)$ の値を、STEP の実体から再計数した値と比べる
- src/FreeCAD-WAISO/README.md：アドオンの使い方と、出力できる範囲
- src/FreeCAD-WAISO/mesh_reader/README.md：メッシュと結果の読み込みの使い方と、族ごとの測度
- CAx-IF の PMI の推奨手順（版 4.1）：docs/sources/standards/mechanical/product-data/caxif-2024-pmi-v41-ap242.txt

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-24 | アドオンの入力と出力の型を規定した |
| 2026-11-24 | 保存したビューを STEP に追加する段と、$n^{\text{view}}_{\text{SFA}}$ と読み戻しの式を追加した。「まだ確認していない」の 2 点を、確認した結果に修正した |
| 2026-11-24 | メッシュと結果の読み込みに、使用した実装と版、結果の JSON の形、ccx の解析で確認した数を追加した |
| 2026-11-24 | PMI の検証用のプロパティー $Q(M)$ の式と、検査 pmi との一致の式を追加した |
