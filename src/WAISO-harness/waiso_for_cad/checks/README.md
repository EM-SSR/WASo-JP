# checks

CAD の強いルールの検査である。各検査は `(対象のファイル, パラメーター)` を受け取り、指摘の列を返す。判定に必要な値が成果物にないときは、MissingData を送り、規則の判定の値は「情報不足」になる。kinds の決まりは waiso_auth/checks/README.md にある。

| 名前 | モジュール | 対象 | パラメーター | kind |
|---|---|---|---|---|
| step-syntax | sfa.py | 3D モデル | — | error、warning（sfa-cl の構文の検査）、schema（FILE_SCHEMA が AP242 でない） |
| brep、freecad-check | shape.py | 3D モデル | — | OCCT の BRepCheck の状態の名前 |
| freecad-bop | shape.py | 3D モデル | — | BOP の 9 モードの名前（例：CurveOnSurfaceMode） |
| geom-quality | shape.py | 3D モデル | thresholds：コード → $\theta_q$ | G-CU-TI、G-SU-TI、G-SU-CR、G-FA-EG、G-ED-FG |
| gvp-mass | shape.py | 3D モデル | limit：$\delta_v$ の上限（既定 0.005） | volume、area |
| gvp-centroid | shape.py | 3D モデル | relative（0.001）、absolute（0.02 mm）、size（20 mm） | centroid |
| pmi | validation.py | 3D モデル | — | 表 22 の数の名前（例：number of geometric tolerances）、datum references |
| gvp-assembly | validation.py | 3D モデル | — | number of children |
| drawing-ap242 | drawing.py | 2D 図面（AP242） | psi："286" か "2D=3D"（既定）。classes：ISO 286-2 の公差クラスの表 | 表示がない、意味がない、型、文字列、公差クラス |
| drawing-dxf | drawing.py | 2D 図面（DXF） | psi と classes は drawing-ap242 と同じ | 寸法、公差クラス |
| mesh-count | mesh.py | メッシュと解析の結果 | — | nodes、elements、field |
| mesh-quality | mesh.py | メッシュと解析の結果 | bounds：要素の種類 → 測度 → [下限, 上限]（null は無限）。negative：真なら負のヤコビアンも違反 | 測度の名前、negative |
| report-record | report.py | 解析の報告書 | items：求める記録の項目 | missing |
| report-gci | report.py | 解析の報告書 | min_ratio（1.3）、min_residual_drop（3） | recompute、ratio、residual |
| report-vv20 | report.py | 解析の報告書 | — | recompute、coverage |
| report-range | report.py | 解析の報告書 | — | range |
| report-units | report.py | 解析の報告書 | — | unit |

drawing.py の式は docs/waiso-auth/cad/drawing.md にある。DXF は、../jobs/dxf_annotations.py を、ezdxf を入れた uv の環境で走らせて読む。DXF の相手の STEP は、qmd の YAML の欄 drawings で指す。

mesh.py は、アドオン FreeCAD-WAISO のルート（既定は src/FreeCAD-WAISO、環境変数 WAISO_ADDON で変えられる）で `python -m mesh_reader` を走らせ、addon.md の $R_{\mathrm{fmt}}$ と $O(\delta)$ を JSON で読む。報告書の数は、同じディレクトリーかその親の qmd の YAML の欄 mesh から読む。

part21.py は、STEP のファイルの DATA 節を、実体の番号から型の名前と属性の列への辞書に読む。validation.py は、この辞書で、送り手が書いた検証用のプロパティー $n_s$ と、実体から数え直した $n_r$ を比べる。PMI の数は CAx-IF の PMI の推奨手順 4.1 の表 22 の名前で、データムの参照の並びは表 24 の 'datum references' で、子の数は GVP の推奨手順 4.6 の 7.1 節の 'number of children' で読む。

step.py は、STEP のファイルのヘッダー（FILE_SCHEMA）、保存したビュー（CAMERA_MODEL_D3）、送り手の GVP を読む。STEP の型は、AP242 で保存したビューを持てば {3D モデル, 2D 図面（AP242）}、ほかは {3D モデル} である。

## 形状の測度

shape.py は、FreeCADCmd で ../jobs/shape_report.py を走らせ、一つのファイルの結果を一度の審査の中で使い回す。geom-quality の測度は次のとおりである。長さの単位は mm である。

| コード | 測度 | 違反 |
|---|---|---|
| G-CU-TI | 辺の長さ。退化した辺（コーンの頂点など、長さ 0 の辺）は除く | $m \le \theta$ |
| G-SU-TI | 面の、パラメーターの方向ごとの広がりの小さい方。u と v の中央の iso 曲線の長さで測る | $m \le \theta$ |
| G-SU-CR | 面の主曲率半径の最小。面ごとに UV の 5 × 5 の点で求める | $m \le \theta$ |
| G-FA-EG | 辺の公差。OCCT の辺の公差は、辺の曲線と面の曲面の隔たりの上限である | $m \ge \theta$ |
| G-ED-FG | BSpline の辺のノットの区間の数。ほかの曲線は 1 | $m \ge \theta$ |

G-SU-TI の測度は、Creo の定義（一つのパラメーターの方向の広がりが値より小さい面とパッチを報告する）に合わせた。パッチごとの広がりは、まだ測らない。

## 解析の報告書の欄

報告書（qmd）の YAML のヘッダーは、次の欄を持つ。数値は文字列で書く（"0.022"）。検査は、報告書に書いた小数の桁で、計算し直した値を丸めて比べる。

| 欄 | 中身 |
|---|---|
| type | 「解析の報告書」 |
| records | 記録の 16 項目（qoi、geometry、assumptions、equations、materials、boundary_conditions、units、mesh、solver、messages、code_verification、validation、uncertainty、sensitivity、limitations、review） |
| gci | r21、r32、phi（細かい格子から 3 個）、p、gci（比。2.2 % なら 0.022）、residuals（最初と最後の残差） |
| vv20 | S、D、gci、k_h、u_it、u_ro、u_input、u_D、k_cov、E、u_val、delta_model（区間の 2 個の端） |
| inputs | 入力の列。各項目は name、value、range（2 個の端）、unit、必要なら warning |
| quantities | 結果の数値の列。各項目は name、value、unit |
| mesh | nodes、elements、files。files の項目は、メッシュのファイルのパスか、{path, nodes, elements} である。ccx がシェルとはりを frd で立体に展開するときは、frd の項目に、その数を書く |
| steps | FDA 2023 の手順の番号（"1"〜"9"）→ その手順の記録の節の名前 |
