# cad-simulation-mesh の規則の表（メッシュの数と要素の品質）

この表の規則は、2 種類のファイルに適用する。解析に使用したメッシュのファイルと、解析の結果のファイルである。表の形は [README.md](../README.md) にある。規則を記述するときの規則も、同じファイルにある。解析の報告書に適用する規則は、[cad-simulation-report.md](cad-simulation-report.md) にある。

## 規格と、規則を立てた範囲

この表の規則の根拠は、FDA-2013-D-1530 が有する 2 個の節である。FDA-2013-D-1530 は、米国食品医薬品局（FDA。Food and Drug Administration）が 2016 年に発行したガイダンスである。

- VIII（システムの離散化）：離散化の種類と品質を報告書に記載することを求める。
- XI（結果）：関心のある量を、十分な詳細さで示すことを求める。

FDA-2013-D-1530 の訳文は、[docs/md-ref/WAISO-JP/simulation/fda-2013-d-1530/](../../../md-ref/WAISO-JP/simulation/fda-2013-d-1530/README.md) にある。全文の原文は、原文のユニットとして .work/units/waiso/units.jsonl にある。規則の列には、VIII と XI の原文の文を写した。写した文は規定の表現 should を含むので、規則の水準は本文である。

VIII は、要素の品質を報告することを求めるが、しきい値を規定しない。そのため、要素の品質の 14 規則（WV-44〜WV-57）は、同じ VIII の文を写し、担当する族と値をパラメーターの bounds で区別する。しきい値は、[WAISO-Auth の決定](../../../waiso-auth/decisions.md) 30 により、次の 2 個の出典から取った。値は [mesh-quality.md](../../../waiso-auth/survey/mesh-quality.md)「出典ごとのしきい値」の表にある。

- Verdict のマニュアル 4 月版（SAND2007-2853、2007 年 4 月）が規定する許容の範囲
- Ansys Mechanical APDL（MAPDL）が規定する、誤りの値（出典は Theory Reference 2026 R1、12.1 節）。誤りの値は、MAPDL が、要素を形状の誤りとして扱う境の値である。

族と述語は、[cad/formalization.md](../../../waiso-auth/cad/formalization.md) の「メッシュ」の節にある。族ごとに、Verdict の規則（重大 0）と MAPDL の規則（重大 1）を、1 個ずつ置いた。

## 規則の表

範囲は全て S、対象は全て「メッシュと解析の結果」である。

| ID | 規格 | 箇条 | 水準 | 範囲 | 対象 | テスト | 規則 | パラメーター | 判定者 | 分野 | 重大 | 件数 |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| WV-42 | FDA-2013-D-1530 | VIII | 本文 | S | メッシュと解析の結果 | mesh-count | You should describe the system discretization methods and how they were applied to the computational domain. | {"kinds": ["nodes", "elements"]} | P | CAD | 1 | なし |
| WV-43 | FDA-2013-D-1530 | XI | 本文 | S | メッシュと解析の結果 | mesh-count | You should provide the results with sufficient level of detail, including labels and legends. | {"kinds": ["field"]} | P | CAD | 1 | なし |
| WV-44 | FDA-2013-D-1530 | VIII | 本文 | S | メッシュと解析の結果 | mesh-quality | You should describe the type and quality of the discretization. | {"bounds": {"tria3": {"aspect_ratio": [null, 1.3]}, "quad4": {"aspect_ratio": [null, 1.3]}, "tetra4": {"aspect_ratio": [null, 3]}}} | P | CAD | 0 | なし |
| WV-45 | FDA-2013-D-1530 | VIII | 本文 | S | メッシュと解析の結果 | mesh-quality | You should describe the type and quality of the discretization. | {"bounds": {"quad4": {"mapdl_aspect_ratio": [null, 1000000]}, "quad8": {"mapdl_aspect_ratio": [null, 1000000]}, "hexa8": {"mapdl_aspect_ratio": [null, 1000000]}, "hexa20": {"mapdl_aspect_ratio": [null, 1000000]}}} | P | CAD | 1 | なし |
| WV-46 | FDA-2013-D-1530 | VIII | 本文 | S | メッシュと解析の結果 | mesh-quality | You should describe the type and quality of the discretization. | {"bounds": {"tria3": {"edge_ratio": [null, 1.3]}, "quad4": {"edge_ratio": [null, 1.3]}, "tetra4": {"edge_ratio": [null, 3]}}} | P | CAD | 0 | なし |
| WV-47 | FDA-2013-D-1530 | VIII | 本文 | S | メッシュと解析の結果 | mesh-quality | You should describe the type and quality of the discretization. | {"bounds": {}} | P | CAD | 1 | なし |
| WV-48 | FDA-2013-D-1530 | VIII | 本文 | S | メッシュと解析の結果 | mesh-quality | You should describe the type and quality of the discretization. | {"bounds": {"tria3": {"scaled_jacobian": [0.5, null]}, "quad4": {"scaled_jacobian": [0.3, null]}, "tetra4": {"scaled_jacobian": [0.5, null]}, "hexa8": {"scaled_jacobian": [0.5, null]}}} | P | CAD | 0 | なし |
| WV-49 | FDA-2013-D-1530 | VIII | 本文 | S | メッシュと解析の結果 | mesh-quality | You should describe the type and quality of the discretization. | {"bounds": {"tria6": {"mapdl_jacobian_ratio": [null, 1000]}, "quad4": {"mapdl_jacobian_ratio": [null, 1000]}, "quad8": {"mapdl_jacobian_ratio": [null, 1000]}, "tetra10": {"mapdl_jacobian_ratio": [null, 1000]}, "hexa8": {"mapdl_jacobian_ratio": [null, 1000]}, "hexa20": {"mapdl_jacobian_ratio": [null, 1000]}, "penta6": {"mapdl_jacobian_ratio": [null, 1000]}, "penta15": {"mapdl_jacobian_ratio": [null, 1000]}}, "negative": true} | P | CAD | 1 | なし |
| WV-50 | FDA-2013-D-1530 | VIII | 本文 | S | メッシュと解析の結果 | mesh-quality | You should describe the type and quality of the discretization. | {"bounds": {"tria3": {"min_angle": [30, null], "max_angle": [null, 90]}, "quad4": {"min_angle": [45, null], "max_angle": [null, 135]}, "tetra4": {"min_angle": [40, null]}}} | P | CAD | 0 | なし |
| WV-51 | FDA-2013-D-1530 | VIII | 本文 | S | メッシュと解析の結果 | mesh-quality | You should describe the type and quality of the discretization. | {"bounds": {"tria3": {"mapdl_maximum_corner_angle": [null, 179.9]}, "tria6": {"mapdl_maximum_corner_angle": [null, 179.9]}, "quad4": {"mapdl_maximum_corner_angle": [null, 179.9]}, "quad8": {"mapdl_maximum_corner_angle": [null, 179.9]}, "tetra4": {"mapdl_maximum_corner_angle": [null, 179.9]}, "tetra10": {"mapdl_maximum_corner_angle": [null, 179.9]}, "hexa8": {"mapdl_maximum_corner_angle": [null, 179.9]}, "hexa20": {"mapdl_maximum_corner_angle": [null, 179.9]}, "penta6": {"mapdl_maximum_corner_angle": [null, 179.9]}, "penta15": {"mapdl_maximum_corner_angle": [null, 179.9]}}} | P | CAD | 1 | なし |
| WV-52 | FDA-2013-D-1530 | VIII | 本文 | S | メッシュと解析の結果 | mesh-quality | You should describe the type and quality of the discretization. | {"bounds": {"quad4": {"skew": [null, 0.5]}, "hexa8": {"skew": [null, 0.5]}}} | P | CAD | 0 | なし |
| WV-53 | FDA-2013-D-1530 | VIII | 本文 | S | メッシュと解析の結果 | mesh-quality | You should describe the type and quality of the discretization. | {"bounds": {}} | P | CAD | 1 | なし |
| WV-54 | FDA-2013-D-1530 | VIII | 本文 | S | メッシュと解析の結果 | mesh-quality | You should describe the type and quality of the discretization. | {"bounds": {}} | P | CAD | 0 | なし |
| WV-55 | FDA-2013-D-1530 | VIII | 本文 | S | メッシュと解析の結果 | mesh-quality | You should describe the type and quality of the discretization. | {"bounds": {"quad4": {"mapdl_parallel_deviation": [null, 150]}, "quad8": {"mapdl_parallel_deviation": [null, 170]}, "hexa8": {"mapdl_parallel_deviation": [null, 150]}, "hexa20": {"mapdl_parallel_deviation": [null, 170]}, "penta6": {"mapdl_parallel_deviation": [null, 150]}, "penta15": {"mapdl_parallel_deviation": [null, 170]}}} | P | CAD | 1 | なし |
| WV-56 | FDA-2013-D-1530 | VIII | 本文 | S | メッシュと解析の結果 | mesh-quality | You should describe the type and quality of the discretization. | {"bounds": {"quad4": {"warpage": [0.3, null]}}} | P | CAD | 0 | なし |
| WV-57 | FDA-2013-D-1530 | VIII | 本文 | S | メッシュと解析の結果 | mesh-quality | You should describe the type and quality of the discretization. | {"bounds": {"quad4": {"mapdl_warping_factor": [null, 5]}, "quad8": {"mapdl_warping_factor": [null, 5]}, "hexa8": {"mapdl_warping_factor": [null, 0.4]}, "hexa20": {"mapdl_warping_factor": [null, 0.4]}, "penta6": {"mapdl_warping_factor": [null, 0.4]}, "penta15": {"mapdl_warping_factor": [null, 0.4]}}} | P | CAD | 1 | なし |

## 判定者、重大、件数の理由

決定の方法は、[README.md](../README.md) の「判定者、分野、重大、件数の決定の方法」にある。次の表には、重大が 1 の 9 規則を載せる。Verdict の 7 規則（WV-44、46、48、50、52、54、56）では、判定者は P、重大は 0、件数は「なし」である。README の決定の方法では、この 7 規則を次の表に載せない。件数を記載しない理由だけを、ここに記載する。決定 30 は、Verdict の規則の所見を軽微な不適合と決定した。件数を記載すると、同じ違反が 3 件以上ある成果物では、所見が重大な不適合になる。そのため、Verdict の規則には件数を記載しない。

| ID | 重大の理由 |
|---|---|
| WV-42 | 数が違うと、報告書の結果がどのメッシュから得られたかを、認証官がファイルで照合できない。 |
| WV-43 | 値のない節点では、結果を使用の文脈の判断に使用できない。 |
| WV-45 | MAPDL は、誤りの値を超えた要素を、形状の誤りとして扱う。 |
| WV-47 | 決定 30 が、MAPDL の規則を重大と決定した。MAPDL は辺の比に値を規定しないので、この規則の述語は常に偽である。テスト mesh-quality は、bounds が空の規則では所見を出力しない（「値のない族の規則」の節）。 |
| WV-49 | CalculiX のソルバー（ccx）は、積分点でヤコビアンが負になる要素を扱えない。そのため、そのメッシュの解は、得られないか、得られても判断に使用できない。 |
| WV-51 | MAPDL は、最大の角が 179.9° を超える要素を、形状の誤りとして扱う。最大の角が 180° に近い要素は、勾配の誤差を大きくする（Shewchuk 2002。[mesh-quality.md](../../../waiso-auth/survey/mesh-quality.md)「解の検証と要素の品質」）。 |
| WV-53 | 決定 30 が、MAPDL の規則を重大と決定した。MAPDL はスキューに値を規定しないので、この規則の述語は常に偽である。テスト mesh-quality は、bounds が空の規則では所見を出力しない（「値のない族の規則」の節）。 |
| WV-55 | MAPDL は、誤りの値を超えた要素を、形状の誤りとして扱う。 |
| WV-57 | MAPDL は、誤りの値を超えた要素を、形状の誤りとして扱う。 |

## パラメーターの値と根拠

### mesh-count の kinds

mesh-count は、nodes、elements、field の 3 種類の指摘を出力する。WV-42 は数の指摘を、WV-43 は結果の欄の指摘を担当する。frd は、ccx が記載する結果のファイルである。ccx は、シェルとはりの要素を、frd の中で立体の要素に展開することがある。そのときは、解析の書き手が、frd の節点と要素の数を、報告書の欄 mesh が有する files に記載する（cad/formalization.md「メッシュ」）。

### mesh-quality の bounds

bounds は、要素の種類ごとに、測度の名前と、その測度の [最小値, 最大値] の組を列挙した辞書である。要素の種類と測度の名前は、[mesh_reader/README.md](../../../../src/FreeCAD-WAISO/mesh_reader/README.md) による。

次の表の「出典の値」は、mesh-quality.md の表の値である。

| 族 | 規則 | 要素の種類 | 出典の値 | 出典の箇所 |
|---|---|---|---|---|
| アスペクト比 | WV-44 | tria3、quad4 / tetra4 | [1, 1.3] / [1, 3] | Verdict 4 月版 4.2、5.2 / 6.6 節 |
| アスペクト比 | WV-45 | quad4、quad8、hexa8、hexa20 | 誤り 1,000,000 | MAPDL 表 12.1 |
| 辺の比 | WV-46 | tria3、quad4 / tetra4 | [1, 1.3] / [1, 3] | Verdict 4 月版 4.6、5.5 / 6.1 節 |
| ヤコビアン | WV-48 | tria3 / quad4 / tetra4 / hexa8 | [0.5, 2/√3] / [0.3, 1] / [0.5, 1] / [0.5, 1] | Verdict 4 月版 4.9 / 5.15 / 6.14 / 7.11 節 |
| ヤコビアン | WV-49 | 線形の三角形と四面体を除く 8 種 | ヤコビアン比の誤り 1,000 | MAPDL 表 12.4 |
| 角 | WV-50 | tria3 / quad4 / tetra4 | 最小 [30°, 60°]、最大 [60°, 90°] / 最小 [45°, 90°]、最大 [90°, 135°] / 最小二面角 [40°, 70.53°] | Verdict 4 月版 4.8、4.7 / 5.11、5.8 / 6.11 節 |
| 角 | WV-51 | 全ての種類 | 最大の角の誤り 179.9° | MAPDL 表 12.3 |
| スキュー | WV-52 | quad4、hexa8 | [0, 0.5] | Verdict 4 月版 5.20、7.16 節 |
| 平行の偏り | WV-55 | 中間節点なし / あり | 誤り 150° / 170° | MAPDL 表 12.2 |
| 反り | WV-56 | quad4 | [0.3, 1] | Verdict 4 月版 5.23 節 |
| 反り | WV-57 | シェル / 立体の四角形の面 | 誤り 5 / 0.4 | MAPDL 表 12.5 |

値の適用の方法は、次のとおりである。

- 区間の端が、測度の取り得る最小か最大の値で、理想の形の値でもあるときは、その端を null にした。例えば、アスペクト比の最小値 1 と、正規化ヤコビアンの最大値 1 である。この端は、どの要素も超えないので、null にしても述語 $\psi^{\mathrm{rng}}_f$ は変わらない。null にしたのは、理想の形の要素が丸めの誤差で違反になるのを避けるためである。三角形の正規化ヤコビアンの最大値 2/√3 も、null にした。この測度の取り得る最大の値は、正三角形の値 1 で、最大値より小さいからである。
- 四角形のスキューと反り、四面体の正規化ヤコビアンでは、Verdict の 3 月版と 4 月版の値が違う。この 3 個の測度には、決定 30 のとおり、4 月版の値を使用した。
- Verdict の許容の範囲は、線形の要素にだけある。2 次の要素と三角柱の要素は、Verdict の規則の bounds に含めなかった（「2 次の要素のしきい値」の節）。formalization.md の式では、値のない組の $\theta$ は無限である。
- MAPDL のヤコビアン比の値は、角の節点で標本を取るときの値である。積分点で取るときの値（誤り 40）は使用しない。アドオン FreeCAD-WAISO は、要素の角の節点（2 次の要素の一部では、全ての節点と中心）で、ヤコビアン比の標本を取るからである。
- MAPDL が規定する平行の偏りと反りの係数は、四角形の面に適用する値である。アドオンは、六面体と三角柱では面の値の最悪を返す（MAPDL の 12.1.2 節）。そのため、六面体と三角柱にも、面の値を適用した。中間節点のある要素には、表 12.2 の、中間節点のある要素の行の値を適用した。
- 反りの係数は、要素の種類で値を分割した。quad4 と quad8 はシェルの値（SHELL181 型）、六面体と三角柱は立体の四角形の面の値である。
- WV-49 の negative は真である。そのため、テストは、次のどちらかの要素を違反にする（formalization.md の $\psi_{\text{neg}}$）。
  - ccx の積分点で求めたヤコビアンの最小 j_min が、負である要素
  - MAPDL のヤコビアン比が、負である要素

### 2 次の要素のしきい値

2 次の要素は、mesh_reader が返す要素の種類のうち、中間節点を有する 5 種（tria6、quad8、tetra10、hexa20、penta15）である。2 次の要素に適用する値は、MAPDL の誤りの値だけである。Verdict 4 月版の許容の範囲は、2 次の要素に適用しない。tetra10 だけのメッシュで bounds の組を判定する規則は、WV-49 と WV-51 だけである。

MAPDL の値を適用する 2 次の要素の組は、次の 18 個である。18 個は、どれも bounds にあり、値は MAPDL の表 12.1〜12.5 と合う。

| 規則 | 測度 | 2 次の要素 | 誤りの値 | 出典の箇所 |
|---|---|---|---|---|
| WV-45 | mapdl_aspect_ratio | quad8、hexa20 | 1,000,000 | 表 12.1 |
| WV-49 | mapdl_jacobian_ratio | 5 種 | 1,000 | 表 12.4 |
| WV-51 | mapdl_maximum_corner_angle | 5 種 | 179.9° | 表 12.3 の、三角形の行と、中間節点のある四角形の行 |
| WV-55 | mapdl_parallel_deviation | quad8、hexa20、penta15 | 170° | 表 12.2 の、中間節点のある要素の行 |
| WV-57 | mapdl_warping_factor | quad8 / hexa20、penta15 | 5 / 0.4 | 表 12.5 |

MAPDL の値を 2 次の要素に適用する根拠は、MAPDL Theory Reference 2026 R1 の 12.1 節（https://ansyshelp.ansys.com/public/Views/Secured/corp/v261/en/ans_thry/thy_et7.html）の次の記述である。

- 12.1.3 節と 12.1.8 節：アスペクト比と最大の角は、全ての要素で計算する。ただし、Emag（電磁場の解析）の要素は除く。
- 12.1.6 節：平行の偏りは、四角形と、四角形の面を有する立体の要素の全てで計算する。
- 12.1.10 節：ヤコビアン比は、全ての要素で計算する。ただし、線形の三角形と四面体は除く。中間節点が全て辺の中点にある三角形と四面体も除く。
- 12.1.11 節：反りの係数は、一部の四角形のシェルと、六面体、三角柱、ピラミッドの四角形の面で計算する。
- 12.1.4、12.1.5、12.1.7、12.1.9 節：アスペクト比、平行の偏り、最大の角は、中間節点を使用せずに計算する。
- 表 12.2 と表 12.3 は、中間節点のある要素の行を有する。表 12.5 は、中間節点の有無で値を分割しない。

Verdict の範囲を 2 次の要素に適用しない根拠は、Verdict 4 月版（https://github.com/sandialabs/verdict/raw/master/SAND2007-2853p.pdf）の記述である。3 章は、関数が節点の数を受け取ることと、実装を高次の要素に広げられることを記載する。4〜7 章の測度は、要素の頂点の座標で規定してある。2 次の要素に許容の範囲を適用する記述は、4 月版にない。

2 次の要素の組のうち、次の組は bounds に追加しなかった。mesh_reader が値を返さない組も、理由と一緒に挙げる。

| 規則 | 要素の種類と測度 | 追加しなかった理由 |
|---|---|---|
| WV-44 | tria6、quad8、tetra10 の aspect_ratio | Verdict 4 月版は、2 次の要素に範囲を適用しない。 |
| WV-46 | 5 種の edge_ratio | WV-44 と同じ。hexa20 と penta15 は、線形の六面体と三角柱にも範囲がない。 |
| WV-48 | 5 種の scaled_jacobian | WV-44 と同じ。 |
| WV-50 | tria6 と quad8 の min_angle と max_angle、tetra10 の min_angle | WV-44 と同じ。 |
| WV-52 | quad8 と hexa20 の skew | WV-44 と同じ。 |
| WV-56 | quad8 の warpage | WV-44 と同じ。 |
| WV-45 | tria6、tetra10、penta15 の mapdl_aspect_ratio | MAPDL は計算するが、mesh_reader が値を返さない。三角形の式（12.1.4 節）が画像で、本文から参照できないからである（mesh_reader の README）。 |
| WV-55、WV-57 | tria6 と tetra10 の平行の偏りと反りの係数 | MAPDL は、四角形の面を有しない要素で計算しない（12.1.6、12.1.11 節）。mesh_reader も値を返さない。 |
| なし | 5 種の equiangle_skew | 等角スキューの節は 4 月版になく、MAPDL も値を規定しない。この測度を使用する規則もない。 |
| WV-49 | 5 種の j_min | 出典にしきい値がない。符号だけを negative で判定する。 |
| WV-47、WV-53、WV-54 | 全ての要素の種類 | 出典が族に値を規定しない（「値のない族の規則」の節）。 |

### 値のない族の規則

WV-47、WV-53、WV-54 は、出典が族に値を規定しないので、bounds が空である。formalization.md の式では、この 3 規則の述語は常に偽になる。テスト mesh-quality は、この式のとおり、bounds が空の規則では所見を出力しない（src/WAISO-harness/waiso_for_cad/checks/mesh.py）。bounds に組がある規則で、メッシュにその要素の種類が一つもないときは、判定の値が情報不足になる。そのため、Verdict の規則は、2 次の要素だけのメッシュでは情報不足（懸念事項）になる。

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 記録なし | 最初の版。日付ごとの変更の記録はない |
| 2026-11-30 | 規則の列を、FDA-2013-D-1530 の VIII と XI の原文の文にした（WAISO-Auth の決定 76）。節「本文で確認する点」を削除し、変更の履歴の節を追加した。禁止の語を規定の語にした |
