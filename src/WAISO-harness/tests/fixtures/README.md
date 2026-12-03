# fixtures

| ファイル | 内容 |
|---|---|
| led.py | 抵抗、LED、コネクターの回路を SKiDL で書いたもの。参照指定は IEC 81346-2 のコード（RA、PG、XD）で書いた |
| led.kicad_sch、led.net | led.py から SKiDL 3.0.0 が作った回路図とネットリスト。電源の印（PWR_FLAG）がないので、ERC の違反が 2 件ある |
| board-no-outline.kicad_pcb | 外形のない基板。DRC の違反 invalid_outline が 1 件ある |
| board-outline.kicad_pcb | 外形だけの基板。DRC の違反はない |
| nist_ctc_01_asme1_ap242-e1.stp | NIST の MBE PMI Validation and Conformance Testing のテストケース CTC 1（AP242 第 1 版、意味を持つ PMI、保存したビュー、体積と重心の検証用のプロパティー）。SFA の配布物の写しで、米国政府の著作物である。FreeCAD 1.1.4 で調査すると、BOP の検査が CurveOnSurfaceMode の誤りを 36 件返し、G-ED-FG（θ = 2）の違反の辺もある |
| nist_ctc_01_drawing.dxf | CTC 1 の意味の寸法と同じ値の寸法（35 mm が 4 個、20 mm が 2 個、25 mm が 1 個、60° が 1 個）を持つ DXF。ezdxf 1.4.2 で作った |
| drawings.qmd | nist_ctc_01_drawing.dxf と CTC 1 の STEP の組を、YAML の欄 drawings で指す（決定 32） |
| tetra.inp | 1 辺 1 の正四面体の C3D4 要素 1 個。Verdict のアスペクト比、辺の比、正規化ヤコビアンは 1 である |
| mesh-report.qmd | tetra.inp の節点 4 と要素 1 を、YAML の欄 mesh に挙げる解析の報告書 |
| math/branches/ | 定理の枝ごとの文と承認の試験（test_theorem_branches.py、変更 H6）。rocq（_CoqProject の -Q . W、定理 W.A.t）、isabelle（セッション W、定理 A.t）、smt（t.smt2、∀x. x² ≥ 0 の否定）、sos（t.sos、x² + 1 の二乗和の証明書）。どれも comparator.json と定理 1 個の証明を持つ |
| cad-report.qmd | 解析の報告書。gci の欄は Celik ら（2008）の表 1 の第 1 例である。表の $r_{32} = 1.333$ は 4/3 を丸めた表示なので、1.3333 と書いた。1.333 で解くと $p = 1.537$ になり、表の 1.53 と桁で合わない。vv20 の欄は、$E = 0.50$、$u_{\mathrm{val}} = 0.157$、区間 $[0.19, 0.81]$ を手で計算して書いた。steps は手順 1〜4 の記録を持つ |

led.kicad_sch と led.net を再作成するときは、KICAD9_SYMBOL_DIR に KiCad の symbols のディレクトリーを入れて、led.py を実行する。
