# プロファイル CAD の定式化

## 範囲

このファイルは、waiso-for-cad が提供するプロファイル $\Pi_{\text{CAD}}$ を規定する。記号は [formalization/README.md](../formalization/README.md) の表による。審査の式は [formalization/review.md](../formalization/review.md) にある。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [addon.md](addon.md) | アドオン FreeCAD-WAISO の保存先、部分、入力と出力の型 |
| [drawing.md](drawing.md)、[process.md](process.md) | 2D 図面の検査の式と、工程と成果物の表 |
| [decisions/freecad-addon.md](../decisions/freecad-addon.md) | FreeCAD を測定した結果と、決定 27〜29 |

## 規格

$\mathcal{S}'_{\text{CAD}}$ は、次の規格からなる。

- ISO GPS（Geometrical Product Specifications、製品の幾何特性仕様）の 8 本（決定 4）
- 解析の報告書の規格（決定 6）
  - NASA-STD-7009B
  - FDA（米国食品医薬品局）の 2016 年と 2023 年のガイダンス（FDA 2016、FDA 2023）
  - ASME V&V 10、20、40
  - NAFEMS ESQMS:01
  - 日本計算工学会 HQC001
- 製図、STEP、形状の品質の規格（決定 17）
  - 製図：ISO 128、129-1、5457、10209、7573、6433、16792
  - STEP と形状の品質：ISO 10303-21、10303-242、10303-59
  - CAx-IF（CAx Implementor Forum）の推奨手順

$\mathcal{S}'_{\text{CAD}}$ の全ての規格と資料で、$\pi(s) = \text{可}$ である（ISO は決定 1、ASME は決定 3、ほかは決定 18）。$B_{\text{CAD}} = \emptyset$ なので（決定 8）、本文が有料の規格の規則は、水準が知識か無料にとどまる。NASA-STD-7009B と、FDA の 2016 年と 2023 年のガイダンスは、全文が無料で公開されている（[cae-standards](../survey/cae-standards.md)「規格ごとの版、価格、無料の範囲」）。この 3 本は全文を和訳する（決定 25）。そのため、このプロファイルでは、水準「本文」を「本文を読んで確認した」の意味で使用する。購入した本文と、無料で公開された本文の両方が、この水準に入る。

## 成果物の形式

| 型 $y \in Y_{\text{CAD}}$ | 形式 | 根拠 |
|---|---|---|
| 3D モデル | STEP AP242。アドオン FreeCAD-WAISO が出力する。次のものを有する。<br>・意味を有する PMI（製品と製造の情報。Product and Manufacturing Information）<br>・表示の PMI<br>・保存したビュー<br>・検証用のプロパティー | 決定 5、7、27 |
| 2D 図面（PDF） | PDF。注記は LLM（大規模言語モデル）か人間が参照する | 決定 16 |
| 2D 図面（DXF） | DXF。注記を文字列で取り出す | 決定 16 |
| 2D 図面（AP242） | 3D モデルの STEP AP242 が有する、表示の PMI と保存したビュー。注記を、意味の PMI との結び付きで比べる | 決定 16、31 |
| メッシュと解析の結果 | CalculiX の入力のファイル（inp）と結果のファイル（frd）、VTK（Visualization Toolkit）のファイル（vtk か vtu） | 決定 28 |
| 解析の報告書 | qmd。数値は YAML のヘッダーの欄に有する | 決定 7（質問 7 の選択肢 A の帰結） |

型は、[formalization/tree.md](../formalization/tree.md)「成果物の型と、適用する規則」の方法で決定する。STEP とメッシュのファイルの型は、次のとおりである。

```math
\mathrm{type}(\delta) = \begin{cases}
\{\text{3D モデル},\ \text{2D 図面（AP242）}\} & \text{拡張子が step か stp で、FILE\_SCHEMA が AP242 で、保存したビューがある} \\
\{\text{3D モデル}\} & \text{拡張子が step か stp で、上の条件を満たさない} \\
\{\text{メッシュと解析の結果}\} & \text{拡張子が inp、frd、vtk、vtu のどれか}
\end{cases}
```

FILE_SCHEMA が AP242 でない STEP のファイルも、3D モデルの型を有する。このファイルは、step-syntax の規則で違反になる。

## FreeCAD での作成の方法

ライターは、freecad-mcp（github.com/neka-nat/freecad-mcp）の MCP（Model Context Protocol）のツールで FreeCAD を操作し、CAD の成果物を作成する（決定 26）。ライターは、FreeCAD のドキュメント $M$（.FCStd）を作成し、そこから成果物のファイルを出力する。STEP のファイルは、直接編集しない。審査するのは、出力したファイルである。解析の報告書の qmd は、ライターが記載する。

```math
\delta = E_{\mathrm{fmt}(\delta)}\bigl(M(\delta)\bigr), \qquad
M(\delta) \in \mathrm{dep}(\delta) \qquad (\mathrm{fmt}(\delta) \in \{\text{STEP},\ \text{PDF},\ \text{DXF},\ \text{inp},\ \text{frd},\ \text{VTK}\})
```

$\mathrm{dep}(\delta)$ は、$\delta$ が依存するファイルの集合で、organize が有する。organize の P-4 により、$M(\delta)$ が変わると $\delta$ は「要更新」になる。同じ $M$ から出力した 2D 図面と 3D モデルは、互いに対応する。$E_{\mathrm{fmt}}$ は、次の表の機能である。

| 形式 | 出力に使用する機能 $E_{\mathrm{fmt}}$ |
|---|---|
| STEP AP242 | アドオン FreeCAD-WAISO の $W_{242}$（[addon.md](addon.md)「AP242 の出力」） |
| PDF、DXF | TechDraw のページの出力 |
| inp | FEM（有限要素法。Finite Element Method）で、CalculiX のソルバーが記載する入力のファイル |
| frd | CalculiX（ccx）が inp を解いて記載する結果のファイル |
| VTK | FEM の結果の出力 |

FreeCAD 1.1.4 の STEP と FEM の出力を測定した結果は、[decisions/freecad-addon.md](../decisions/freecad-addon.md)「決定」にある。決定 27、28 は、この結果への決定である。

TechDraw の DXF で寸法が DIMENSION の実体になるかは、まだ確認していない。TechDraw は FreeCADCmd でテンプレートを読めないので、[bootstrap.md](../bootstrap.md) のフェーズ 5 で、FreeCAD を GUI で起動して確認する。

## 検査

$K'_{\text{CAD}}$ は、次の検査からなる。

- 決定 7 の四つの検査。メッシュと解析の結果は、AP209（STEP の応用規格 209）の代わりに、inp、frd、VTK をアドオンで参照して検査する（決定 28）
- 2D 図面の検査（決定 16）
- 解析の報告書の検査（決定 6）

SFA は、NIST の STEP File Analyzer and Viewer である。2D 図面の DXF は、決定 7 のツールでは参照しないので、Python のライブラリー ezdxf で参照する。$\psi_q$ が真のとき違反である。決定 9 と 30 によるものを除き、$\psi_q$ が使用する既定のしきい値は、[cad-model-checking](../survey/cad-model-checking.md)「ERC、DRC と同じ流れの検査」から取る。

| 検査 | ツール | 対象 | $\psi_q$ |
|---|---|---|---|
| step-syntax | SFA | 3D モデル | 構文の誤りの数 $> 0$ か、FILE_SCHEMA が AP242 でない |
| gvp-mass、gvp-centroid | OCCT（Open CASCADE Technology）の BRepGProp | 3D モデル | 次のどれかが成り立つ。<br>・体積、表面積、曲線の長さのどれかで $\delta_v > 0.5\,\%$ である<br>・「3D モデル」の節の $\psi_{\text{centroid}}$ が真である |
| gvp-assembly、pmi | ハーネスで DATA 節を参照する | 3D モデル | 次のどれかが成り立つ。<br>・子の数が $n_r \ne n_s$ である（GVP 4.6 の 7.1 節）<br>・PMI の型ごとの数が $n_r \ne n_s$ である（PMI 4.1 の表 22）<br>・データムの参照の並びが違う（表 24） |
| brep | OCCT（BRepCheck_Analyzer、ShapeAnalysis_FreeBounds） | 3D モデル | 誤りの状態の部分形状がある。kinds は状態の名前 |
| geom-quality | OCCT で長さ、面積、曲率半径、距離を測定する | 3D モデル | 「3D モデル」の節にある $\psi_q$ の式。$\theta_q$ は決定 9 による |
| freecad-check | FreeCAD（Part CheckGeometry の BRepCheck_Analyzer） | 3D モデル | 誤りの状態の部分形状がある |
| freecad-bop | FreeCAD（Part CheckGeometry のブール演算（BOP）の検査） | 3D モデル | BOPAlgo_ArgumentAnalyzer の 9 モードのどれかが誤りを返す。kinds はモードの名前（決定 20） |
| drawing-dxf | ezdxf | 2D 図面（DXF） | 「2D 図面」の節の $\psi_{\text{286}}$ か $\psi_{\text{2D=3D}}$ |
| drawing-ap242 | ハーネスで DATA 節を参照する | 2D 図面（AP242） | 「2D 図面」の節の $\psi_{\text{286}}$ か $\psi_{\text{2D=3D}}$ |
| mesh-count | アドオン（$R_{\mathrm{inp}}$、$R_{\mathrm{frd}}$、$R_{\mathrm{VTK}}$） | メッシュ | 「メッシュ」の節の $\psi_{\text{count}}$ |
| mesh-quality | アドオン（$O(\delta)$） | メッシュ | 「メッシュ」の節の $\psi^{\mathrm{rng}}_f$ か $\psi^{\mathrm{err}}_f$（決定 21、30） |
| report-* | qmd の数値の欄 | 解析の報告書 | 「解析の報告書」の節 |

### 3D モデル

送り手の値 $v_s$、$c_s$ と、OCCT で再計算した値 $v_r$、$c_r$ を比べる。$L$ は、3D モデルを囲むバウンディングボックスの空間対角線の長さである。GVP（Geometric Validation Properties）がないファイルでは、gvp-mass、gvp-centroid、gvp-assembly の規則の $z$ は情報不足になる。

```math
\delta_v = \frac{|v_r - v_s|}{|v_s|}, \qquad
\psi_{\text{centroid}} = \begin{cases} \lVert c_r - c_s \rVert / L > 0.1\,\% & L \ge 20\ \text{mm} \\ \lVert c_r - c_s \rVert > 0.02\ \text{mm} & L < 20\ \text{mm} \end{cases}
```

形状の品質の述語は、ISO 10303-59 のしきい値の型で分類する。コードは SASIG（Strategic Automotive product data Standards Industry Group）の PDQ（Product Data Quality）のものである（cad-model-checking「SASIG と VDA 4955 のコードとしきい値の例」）。$m(e)$ は要素 $e$ の測定値、$\theta_q$ は Creo の既定の値である（決定 9）。等号の扱いを確認するには、ISO 10303-59 の本文が必要である。$B_{\text{CAD}} = \emptyset$ なので、これらの規則の水準は知識になる。そのため、これらの所見は懸念事項（注意）になる。

```math
\psi_q = \begin{cases}
\exists e : m(e) \le \theta_q & \theta_q \text{ 以下の値を違反とする：G-CU-TI } 0.020\ \text{mm、G-SU-TI } 0.200\ \text{mm、G-SU-CR } 0.500\ \text{mm} \\
\exists e : m(e) \ge \theta_q & \theta_q \text{ 以上の値を違反とする：G-FA-EG } 0.020\text{、G-ED-FG } 2
\end{cases}
```

freecad-bop の 9 モードは、次のとおりである（cad-model-checking「オープンソースのツール」）。

| モード | 検査すること |
|---|---|
| ArgumentTypeMode | 引数の型 |
| SelfInterMode | 自己交差 |
| SmallEdgeMode | 小さい辺 |
| RebuildFaceMode | 面の再作成 |
| TangentMode | 接線 |
| MergeVertexMode | 頂点の併合 |
| MergeEdgeMode | 辺の併合 |
| ContinuityMode | 連続性 |
| CurveOnSurfaceMode | 曲面上の曲線 |

FreeCAD は、BOP の検査を既定で切る（パラメーター RunBOPCheck）。waiso_for_cad は、このパラメーターを真にして実行する。BRepCheck_Analyzer が誤りを検出した形状では、BOP の検査が走らない。その形状では、freecad-bop の規則の $z$ は情報不足になる。

### 2D 図面

$\mathrm{Ann}$ は、注記の多重集合である。$\delta_{\text{3D}}$ は、$M(\delta_{\text{3D}}) = M(\delta_{\text{2D}})$ を満たす 3D モデルである。2D 図面（AP242）では、$\delta_{\text{2D}}$ と $\delta_{\text{3D}}$ は同じファイルである。

```math
\psi_{\text{286}} = \exists a \in \mathrm{Ann}(\delta) :\ \mathrm{cls}(a) \notin \text{ISO 286-2 の公差クラスの表}, \qquad
\psi_{\text{2D=3D}} = \bigl(\mathrm{Ann}(\delta_{\text{2D}}) \ne \mathrm{Ann}(\delta_{\text{3D}})\bigr)
```

$\mathrm{Ann}$ の取り出し方と、形式ごとの式は、[drawing.md](drawing.md) にある（決定 31、32）。$\psi_{\text{2D=3D}}$ の式は、決定 5 の帰結である。2D 図面（DXF）と 2D 図面（AP242）では、$\psi_{\text{286}}$ と $\psi_{\text{2D=3D}}$ の 2 規則を $\eta = P$ にする（決定 16）。2D 図面（PDF）では、同じ 2 規則を $\eta = L$ にし、エディターが PDF の注記を参照する。エディターは、値を読めない箇所を $z = \text{人の確認}$ にする。その箇所は、人間が参照する。

### メッシュ

$D_{\text{mesh}}$ は、報告書が挙げる、同じ解析の inp、frd、VTK のファイルの集合である。$N$、$\mathcal{N}$、$F$、$m_t$ は、[addon.md](addon.md) の $R_{\mathrm{fmt}}$ と $O(\delta)$ が返す値である。添え字 rep は、報告書の YAML の欄の値である。$\psi_{\text{count}}$ は、次のどちらかのときに真である。

- 節点か要素の数が、ファイルと報告書で違う
- 結果の欄のどれかで、値を有しない節点がある

```math
\psi_{\text{count}} = \exists \delta' \in D_{\text{mesh}} :\
\bigl(N^{\mathrm{node}}(\delta') \ne N^{\mathrm{node}}_{\mathrm{rep}}\bigr) \lor
\bigl(N^{\mathrm{elem}}(\delta') \ne N^{\mathrm{elem}}_{\mathrm{rep}}\bigr) \lor
\bigl(\exists f :\ \mathrm{dom}\,F(\delta')(f) \ne \mathcal{N}(\delta')\bigr)
```

CalculiX は、シェルとはりの要素を、frd で立体の要素に展開する。そのため、その解析では、frd と inp で数が違う。この場合は、報告書の YAML の欄 mesh の files の項目に、frd の数を記載する。

測度の族 $f$ ごとに、要素の品質の規則を 2 個置く（決定 30）。2 個の規則は、同じ検査 mesh-quality を、違う $\theta_q$ で呼ぶ。しきい値は、[mesh-quality.md](../survey/mesh-quality.md)「出典ごとのしきい値」の表から取る。

- $q^{\mathrm{rng}}_f$（$\mathrm{maj}(q) = 0$）：$[\theta^{\mathrm{lo}}_{\kappa,t},\ \theta^{\mathrm{hi}}_{\kappa,t}]$ は、Verdict 4 月版を出典とする行の許容範囲である
- $q^{\mathrm{err}}_f$（$\mathrm{maj}(q) = 1$）：$\theta^{\mathrm{err}}_{\kappa,t}$ は、MAPDL（Ansys Mechanical APDL）を出典とする行の誤りの値である

族は次の 7 個である。

- アスペクト比
- 辺の比
- ヤコビアン（正規化ヤコビアンと、MAPDL のヤコビアン比 $R_J$）
- 角
- スキュー
- 平行の偏り
- 反り

$\mathcal{K}^{\mathrm{V}}_f$ と $\mathcal{K}^{\mathrm{M}}_f$ は、族 $f$ に入る測度のうち、Verdict と MAPDL の式で測定するものである。Verdict 4 月版の範囲は、線形の要素にだけある。値がない $(\kappa, t)$ の組では、$\theta^{\mathrm{lo}}_{\kappa,t} = -\infty$、$\theta^{\mathrm{hi}}_{\kappa,t} = \theta^{\mathrm{err}}_{\kappa,t} = +\infty$ にする。

```math
\psi^{\mathrm{rng}}_f = \exists e,\ \exists t \in \mathcal{K}^{\mathrm{V}}_f :\ m_t(e) \notin \bigl[\theta^{\mathrm{lo}}_{\kappa(e),t},\ \theta^{\mathrm{hi}}_{\kappa(e),t}\bigr], \qquad
\psi^{\mathrm{err}}_f = \exists e,\ \exists t \in \mathcal{K}^{\mathrm{M}}_f :\ m_t(e) > \theta^{\mathrm{err}}_{\kappa(e),t}
```

ヤコビアンの族の $q^{\mathrm{err}}$ では、$\psi^{\mathrm{err}}_f$ に、負のヤコビアンの述語 $\psi_{\text{neg}}$ を論理和で追加する。$\xi_s$ は、ccx が要素 $e$ で使用する積分点である。ccx は、ヤコビアンが負の積分点を有する要素を扱えない。MAPDL は、要素の中で $J$ の符号が変わると $R_J = -100$ にする。

```math
J_{\min}(e) = \min_{s} J(e,\ \xi_s), \qquad
\psi_{\text{neg}} = \exists e :\ \bigl(J_{\min}(e) < 0\bigr) \lor \bigl(R_J(e) < 0\bigr)
```

$\mathcal{K}_{\text{mesh}}$ は、全ての族の $\mathcal{K}^{\mathrm{V}}_f$ と $\mathcal{K}^{\mathrm{M}}_f$ に、$J_{\min}$ を追加した集合である。

水準 $\ell(q)$ が無料以上なら、$q^{\mathrm{rng}}_f$ の違反は軽微な不適合に、$q^{\mathrm{err}}_f$ の違反は重大な不適合になる（[generalization.md](../generalization.md) の $\chi$）。

### 解析の報告書

報告書の YAML の欄から、規格の式で値を再計算する。GCI は、格子収束指数（Grid Convergence Index）である。$\mathrm{rd}(x, x')$ は、計算した値 $x$ を報告書の値 $x'$ と同じ小数の桁で丸めた値である。

| 検査 | $\psi_q$ | 根拠 |
|---|---|---|
| report-record | cae-standards「解析の報告書に求める記録」が挙げる 16 項目に、欄がない項目がある | FDA 2016、NASA-STD-7009B |
| report-gci | 次のどれかが成り立つ。<br>・$\mathrm{rd}(\mathrm{GCI}, \mathrm{GCI}_{\mathrm{rep}}) \ne \mathrm{GCI}_{\mathrm{rep}}$<br>・$\min(r_{21}, r_{32}) \le 1.3$<br>・$\log_{10}(R_0/R_{\mathrm{end}}) < 3$ | Celik ら |
| report-vv20 | 次のどれかが成り立つ。<br>・$E$ の値、$u_{\mathrm{val}}$ の値、$\delta_{\mathrm{model}}$ の区間の端のどれかが、報告書の桁で丸めると報告書の値と違う<br>・包含係数 $k_{\mathrm{cov}}$ が $k_{\mathrm{cov}} \notin [2, 3]$ である | V&V 20、NIST IR 8298 |
| report-range | 入力 $x_i \notin [a_i, b_i]$ で、警告の欄がない | NASA M&S 26 |
| report-units | 単位の欄がない数値の欄がある | NASA M&S 46 |

GCI は、3 個の格子の解から求める、Celik ら（2008）の式である（cae-standards「解の検証：Richardson の外挿と GCI」）。

```math
p = \frac{\left|\ln|\varepsilon_{32}/\varepsilon_{21}| + q(p)\right|}{\ln r_{21}}, \quad
q(p) = \ln\frac{r_{21}^{p} - s}{r_{32}^{p} - s}, \quad
s = \operatorname{sign}(\varepsilon_{32}/\varepsilon_{21})
```

```math
\varphi_{\text{ext}}^{21} = \frac{r_{21}^{p}\varphi_1 - \varphi_2}{r_{21}^{p} - 1}, \qquad
e_a^{21} = \left|\frac{\varphi_1 - \varphi_2}{\varphi_1}\right|, \qquad
\mathrm{GCI}_{\text{fine}}^{21} = \frac{1.25\, e_a^{21}}{r_{21}^{p} - 1}
```

$\varepsilon_{21} = 0$ か $\varepsilon_{32} = 0$ のとき、式は値を有しないので $z = \text{情報不足}$ にする。Celik らは、0 に近い場合のしきい値を示さない。V&V 20 の比較の誤差と不確かさは、NIST IR 8298 の要約の式である（cae-standards「妥当性確認：V&V 20 の比較の誤差」）。$k_h$ は、誤差の分布が細かい格子の解を中心とする正規分布なら 2 である。中心がずれた正規分布なら、$k_h$ は 1.1〜1.15 である（cae-standards「解の検証：Richardson の外挿と GCI」）。$k_{\mathrm{cov}}$ は、区間の包含係数である。

```math
E = S - D, \qquad
u_{\mathrm{val}} = \sqrt{u_{\mathrm{num}}^2 + u_{\mathrm{input}}^2 + u_D^2}, \qquad
u_{\mathrm{num}} = \mathrm{GCI}/k_h + u_{\mathrm{it}} + u_{\mathrm{ro}}, \qquad
\delta_{\mathrm{model}} \in [E - k_{\mathrm{cov}} u_{\mathrm{val}},\ E + k_{\mathrm{cov}} u_{\mathrm{val}}]
```

判定者が $L$ か $H$ の報告書の規則は、[generalization.md](../generalization.md)「判定者の分類の方法」の表に並んでいる。

## 工程と成果物

この節の内容は、[formalization-process.md](formalization-process.md) にある。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 記録なし | 最初の版。日付ごとの変更の記録はない |
| 2026-11-28 | リンクを修正し、addon.md と重なる節を除いた。範囲、参照するドキュメント、変更の履歴の節を追加した |
| 2026-11-30 | 構造の規則 F-1 の字数の最大値を超えたので、節「工程と成果物」を [formalization-process.md](formalization-process.md) に分割した。語彙を分野の標準の用語に修正した |
