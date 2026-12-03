---
name: waiso-for-cad
description: 機械の設計（CAD）の成果物を FreeCAD で作り、認証官に出す前に規格に沿って審査する。FreeCAD で 3D モデルと 2D 図面を作るときに使う。3D モデルに、寸法、幾何公差、データム、保存したビューを追加するときにも使う。寸法などを追加した 3D モデルを、STEP AP242 で出力するときにも使う。STEP AP242 は、製品データの交換の規格 ISO 10303 の応用規格 242 である。STEP と DXF のファイルを検査するときにも使う。メッシュと解析の結果のファイル（inp、frd、VTK）を検査するときにも使う。解析の報告書（qmd）を検査するときにも使う。CAD の工程の表で、工程のレビュー（システム要求レビュー SRR から運用準備レビュー ORR まで）に出す成果物を準備するときにも使う。審査の共通の手順はスキル waiso-auth に、規格のデータはスキル waiso にある。
---

# waiso-for-cad で機械の設計を作り、審査する手順

waiso-for-cad は、機械の設計（CAD。Computer-Aided Design）のプロファイルである。waiso-for-cad は、waiso-auth に次のものを追加する。

- CAD の検査
- CAD の成果物の型
- CAD の工程の表

スキル waiso-auth には、次の手順がある。

- 成果物の型の決定の方法
- 判定の値
- 所見の分類と扱い
- 提出の条件
- レビューを通る条件

規格の一覧、和訳、用語集、規則の表を読む手順は、スキル waiso にある。

パスは全て、WASo-JP のリポジトリーのルートからの相対パスである。設計の理由は、次のファイルにある。

- docs/waiso-auth/cad/formalization.md：CAD のプロファイルの規格、成果物の形式、FreeCAD での作り方、検査、解析の報告書の検査、工程
- docs/waiso-auth/cad/drawing.md：2D 図面の検査の式
- docs/waiso-auth/cad/addon.md：アドオン FreeCAD-WAISO の入力と出力の型
- docs/waiso-auth/cad/process.md：CAD の工程と成果物の表
- docs/waiso-auth/decisions.md の決定 16、26〜32：図面の形式、FreeCAD での作り方、アドオン、メッシュの検査、図面の注記の比べ方

実装は src/WAISO-harness/waiso_for_cad にある。サブエージェントは、src/WAISO-harness のファイルを変えない。アドオン FreeCAD-WAISO のソースは、src/FreeCAD-WAISO にある。

## 略語

| 略語 | 元の用語 |
|---|---|
| PMI | 製品と製造の情報（Product and Manufacturing Information） |
| GVP | 形状の検証用のプロパティー（Geometric Validation Properties） |
| STEP | 製品データの交換の規格 ISO 10303（STandard for the Exchange of Product model data） |
| AP242 | STEP の応用規格 ISO 10303-242（Application Protocol 242） |
| OCCT | 形状のカーネルのライブラリー Open CASCADE Technology |
| XCAF | OCCT が持つ、形状と PMI のドキュメントの形（Extended Common Application Framework） |
| MCP | Model Context Protocol。エージェントがツールを呼ぶ規約 |
| NIST | 米国国立標準技術研究所（National Institute of Standards and Technology） |
| SFA | NIST の STEP File Analyzer and Viewer |
| DXF | CAD の図面を交換する形式（Drawing Exchange Format） |
| VTK | 解析の結果を可視化するライブラリーと、そのファイルの形式（Visualization Toolkit） |
| DMIA | 表示の注記と意味の PMI を結ぶ AP242 の実体（draughting_model_item_association） |
| CAx-IF | STEP の実装を相互に試験する団体（CAx Implementor Forum） |
| FDA 2023 | 米国食品医薬品局（FDA。Food and Drug Administration）が 2023 年に出した、医療機器の計算モデルの信頼性を評価するガイダンス |
| ASME | 米国機械学会（American Society of Mechanical Engineers） |
| V&V 20 | ASME の規格。計算流体力学と伝熱の解析の、検証と妥当性確認（Verification and Validation）の方法を規定する |

## 使うツール

| ツール | 場所 | 使い道 |
|---|---|---|
| FreeCAD 1.1.4（FreeCADCmd） | D:\Programs\FreeCAD | 形状を作る。形状の検査を実行する。inp と frd を読む |
| freecad-mcp | github.com/neka-nat/freecad-mcp | ライターが、MCP のツールで FreeCAD を操作する |
| FreeCAD-WAISO | src/FreeCAD-WAISO | PMI、保存したビュー、GVP を追加し、STEP AP242 で出力する。メッシュと結果のファイルを読む |
| NIST の SFA（sfa-cl） | D:\Programs\SFA | STEP の構文を検査する |
| uv | PATH | アドオンと検査が、FreeCAD の外の Python（3.12）を一時的な環境で起動する |

管理システムは、FreeCADCmd を環境変数 FREECADCMD、PATH、src/WAISO-harness/data/tools.json の roots の順に探す。管理システムは、sfa-cl を環境変数 SFA_CLI、PATH、src/WAISO-harness/data/tools.json の roots の順に探す。アドオンのルートの既定の値は、src/FreeCAD-WAISO である。環境変数 WAISO_ADDON を設定すると、ルートを変えられる。

## 成果物の作り方

ライターは、freecad-mcp で FreeCAD を操作し、CAD の成果物を作る（決定 26）。STEP のファイルは、直接編集しない。審査するのは、FreeCAD のドキュメント（.FCStd）から出力したファイルである。

1. アドオンを入れる。FreeCAD を閉じ、src/FreeCAD-WAISO で次のコマンドを実行する。アドオンは、FreeCAD のユーザーの Mod ディレクトリーに入る。FreeCAD のインストール先のファイルは変わらない。

   ```
   python install.py --freecad-cmd D:/Programs/FreeCAD/bin/FreeCADCmd.exe
   ```

2. freecad-mcp のツールで、FreeCAD のドキュメントに立体を作る。
3. freecad-mcp の execute_code で、`freecad_waiso.api` の関数を呼び、PMI と保存したビューを追加する。長さの単位は mm、角度の単位は °である。

   | 関数 | すること |
   |---|---|
   | add_datum | 面か辺をデータムにする |
   | add_dimension | 面か辺に寸法を追加する。公差は上と下の許容差か、ISO 286 の公差クラスで書く |
   | add_geometric_tolerance | 面か辺に幾何公差を追加する |
   | add_saved_view | カメラの向きと位置と、ビューに出す PMI を、保存したビューにする |
   | update_gvp | 立体の GVP を計算し、プロパティーに書く |
   | export_ap242 | 立体、PMI、GVP、保存したビューを STEP AP242 で出力する |

4. `export_ap242(document, path)` で、3D モデルを STEP AP242 で出力する。GVP は、出力するたびに再計算される。結果の辞書は、次のキーを持つ（src/FreeCAD-WAISO/README.md）。

   | キー | 値 |
   |---|---|
   | step | 書いた STEP のパス |
   | xcaf | XCAF に追加した立体、寸法、幾何公差、データム、ビュー、GVP の数 |
   | fixes | 書く前のモデルで修正した実体の数 |
   | patches | 書いた後のファイルで修正した実体の数と、追加したビューの数 |
   | file | 書いた STEP の FILE_SCHEMA と、実体の型ごとの数 |
5. 2D 図面は、TechDraw のページから PDF と DXF で出力する。TechDraw は、FreeCADCmd ではテンプレートを読めない。そのため、2D 図面は、FreeCAD を GUI で起動して出力する。
6. メッシュと解析の結果は、FreeCAD の FEM（有限要素法）で作る。CalculiX の入力のファイル（inp）は、FEM のソルバーが書く。結果のファイル（frd）は、CalculiX（ccx）が inp を解いて書く。VTK のファイル（vtk、vtu）は、FEM の結果の出力で作る。
7. 解析の報告書は、qmd で書く。YAML のヘッダーの欄は、「解析の報告書の欄」の節にある。

アドオンが STEP に書けない範囲は、次のとおりである（src/FreeCAD-WAISO/README.md の『書き出せる範囲』）。

- 表示の PMI の文字の形
- 公差クラス IT0 と IT1

## 成果物の型

CAD の成果物の型は、次のとおりである（docs/waiso-auth/cad/formalization.md の「成果物の形式」）。

| ファイル | 型 |
|---|---|
| .step、.stp で、FILE_SCHEMA が AP242 で、保存したビューがある | 3D モデル、2D 図面（AP242） |
| .step、.stp で、上の条件を満たさない | 3D モデル |
| .dxf | 2D 図面（DXF） |
| .inp、.frd、.vtk、.vtu | メッシュと解析の結果 |
| qmd で、YAML の type が「解析の報告書」 | 解析の報告書 |

FILE_SCHEMA が AP242 でない STEP のファイルは、検査 step-syntax の規則で違反になる。2D 図面（PDF）の注記は、判定者が L の規則で、エディターが読む。

## 検査

1. `waiso_check(path, target)` を呼ぶ。path は、リポジトリーのルートからの相対パスである。
2. 結果の所見を、スキル waiso-auth の「審査」の手順で読み、FreeCAD のドキュメントで修正する。
3. ファイルを再出力し、手順 1 から繰り返す。

CAD の検査は、次の表のとおりである（src/WAISO-harness/waiso_for_cad/checks/README.md）。規則の表の「検査」の列が、この名前を指す。

| 検査 | 対象 | 判定すること |
|---|---|---|
| step-syntax | 3D モデル | sfa-cl の構文の誤りと警告。FILE_SCHEMA が AP242 か |
| brep、freecad-check | 3D モデル | OCCT の BRepCheck で、誤りの状態の部分形状があるか |
| freecad-bop | 3D モデル | ブール演算（BOP）の 9 モードのどれかが誤りを返すか |
| geom-quality | 3D モデル | 辺の長さ、面の面積、曲率半径、辺の公差、ノットの区間の数がしきい値を超えるか |
| gvp-mass | 3D モデル | 体積と表面積の送り手の値と再計算した値の差が、上限（既定 0.005）を超えるか |
| gvp-centroid | 3D モデル | 重心の送り手の値と再計算した値の差が、上限を超えるか |
| pmi | 3D モデル | PMI の型ごとの数と、データムの参照の並びが、送り手の値と合うか |
| gvp-assembly | 3D モデル | アセンブリーの子の数が、送り手の値と合うか |
| drawing-ap242 | 2D 図面（AP242） | 「2D 図面」の節の $\psi_{\text{286}}$ か $\psi_{\text{2D=3D}}$ |
| drawing-dxf | 2D 図面（DXF） | 「2D 図面」の節の $\psi_{\text{286}}$ か $\psi_{\text{2D=3D}}$ |
| mesh-count | メッシュと解析の結果 | 節点と要素の数が報告書と合うか。値を持たない節点がある結果の欄があるか |
| mesh-quality | メッシュと解析の結果 | 要素の品質の測度が範囲を外れるか。負のヤコビアンがあるか |
| report-record | 解析の報告書 | 記録の 16 項目に、欄がない項目があるか |
| report-gci | 解析の報告書 | 格子収束指数（GCI）を再計算した値と、格子の比と、残差の減り |
| report-vv20 | 解析の報告書 | ASME V&V 20 の比較の誤差と不確かさを再計算した値と、包含係数 |
| report-range | 解析の報告書 | 範囲を外れた入力に、警告の欄があるか |
| report-units | 解析の報告書 | 数値の欄に、単位の欄があるか |

各検査のパラメーターと kind は、checks/README.md の表にある。判定に必要な値が成果物にないときは、規則の判定の値は情報不足になる。例えば、次のときである。

- GVP がない STEP のファイルでは、gvp-mass、gvp-centroid、gvp-assembly の規則は情報不足になる。
- BRepCheck が誤りを検出した形状では、BOP の検査が走らない。そのため、freecad-bop の規則は情報不足になる。

geom-quality のしきい値は、PTC Creo の GeomIntegrityCHECK の既定の値である（決定 9）。この規則の水準は知識なので、所見は懸念事項（注意）になる。

## 2D 図面

waiso-for-cad は、2D 図面を次の 3 形式の全てで審査する（決定 16）。

| 形式 | 注記の読み方 |
|---|---|
| PDF | エディターか人間が読む。エディターが値を読めない箇所は、人の確認になる |
| DXF | ezdxf で、DIMENSION、TEXT、MTEXT から取り出す |
| AP242 | 3D モデルの STEP が持つ表示の PMI と意味の PMI を、DMIA による結び付きと型で比べる。型は、CAx-IF が出した PMI の推奨手順（版 4.1）にある表 18 で決定される |

2D 図面の検査は、規則のパラメーター psi で、次の述語のどちらかを判定する。

- $\psi_{\text{286}}$（psi が "286"）：注記の公差クラスが、パラメーター classes の ISO 286-2 の表にない。classes がないときは、情報不足になる。
- $\psi_{\text{2D=3D}}$（psi が "2D=3D"。既定）：2D 図面の注記が、3D モデルの意味の PMI と合わない。

DXF の 2D 図面と組になる 3D モデルは、qmd の YAML の欄 drawings に書く（決定 32）。drawings は、dxf と step のパスの組の列である。検査は、次の 2 個のディレクトリーの qmd を読む。

- DXF のファイルがあるディレクトリー
- そのディレクトリーの親のディレクトリー

組がないとき、規則の判定の値は情報不足になる。

```yaml
drawings:
  - dxf: bracket.dxf
    step: bracket.step
```

述語の式は、docs/waiso-auth/cad/drawing.md にある。

## メッシュと解析の結果

1. 報告書の YAML のヘッダーの欄 mesh に、次の値を書く。
   - nodes：節点の数
   - elements：要素の数
   - files：メッシュと結果のファイルのパスの列
2. CalculiX がシェルとはりの要素を frd で立体の要素に展開するときは、frd の節点と要素の数が、inp の節点と要素の数と違う。そのときは、files の frd の項目を {path, nodes, elements} の形にし、frd の数を書く。
3. `waiso_check` で、inp、frd、VTK のファイルを検査する。検査は、アドオンのルートで `python -m mesh_reader` を実行し、結果の JSON を読む。

要素の品質の規則は、測度の族ごとに 2 個ある（決定 30）。

| 規則 | しきい値のソース | 重大 | 所見 |
|---|---|---|---|
| $q^{\mathrm{rng}}_f$ | Verdict のマニュアルの 2007 年 4 月版（SAND2007-2853）の許容の範囲 | 0 | 軽微な不適合 |
| $q^{\mathrm{err}}_f$ | Ansys Mechanical APDL（MAPDL）の誤りの値と、負のヤコビアン | 1 | 重大な不適合 |

測度の族は、次の 7 個である。

- アスペクト比
- 辺の比
- ヤコビアン
- 角
- スキュー
- 平行の偏り
- 反り

上の表の所見の分類は、規則の水準が無料以上のときの分類である。測度の式としきい値は、docs/waiso-auth/survey/mesh-quality.md にある。

## 解析の報告書の欄

報告書（qmd）の YAML のヘッダーは、次の欄を持つ（src/WAISO-harness/waiso_for_cad/checks/README.md の「解析の報告書の欄」）。数値は、"0.022" のように文字列で書く。検査は、報告書に書いた小数の桁で、再計算した値を丸めて比べる。

| 欄 | 内容 |
|---|---|
| type | 「解析の報告書」 |
| records | 記録の 16 項目（qoi、geometry、assumptions、equations、materials、boundary_conditions、units、mesh、solver、messages、code_verification、validation、uncertainty、sensitivity、limitations、review） |
| gci | r21、r32、phi（細かい格子から 3 個）、p、gci（比。2.2 % なら 0.022）、residuals（最初と最後の残差） |
| vv20 | S、D、gci、k_h、u_it、u_ro、u_input、u_D、k_cov、E、u_val、delta_model（区間の 2 個の端） |
| inputs | 入力の列。各項目は name、value、range（2 個の端）、unit、必要なら warning |
| quantities | 結果の数値の列。各項目は name、value、unit |
| mesh | nodes、elements、files |
| steps | FDA 2023 の手順の番号（"1"〜"9"）から、その手順の記録の節の名前への対応 |

## 工程

1. `waso_organize_plan(root, model="waiso-cad")` で、プロジェクトを CAD の工程の表に登録する。
2. docs/waiso-auth/cad/process.md の「成果物の表」で、各成果物を出すレビューと、求める成熟度を読む。
3. 成果物の状態を、スキル waiso-auth の「工程とレビュー」の手順で進める。

成果物の表は 18 行である。11 行は、PCB の表と同じ成果物である。7 行は、CAD の成果物である。CAD の成果物のうち、BOM と FAB の記号は、PCB の表にもある。CAD の BOM は、機械の部品表である。CAD の FAB は、製造に出す STEP のデータである。BOM と FAB は、内容が PCB と違うので、CAD の成果物に計数する。CAD の成果物の 7 行は、次の表のとおりである。

| 記号 | 成果物 |
|---|---|
| MDL | 3D モデル（STEP AP242） |
| DRW | 2D 図面（PDF、DXF、AP242 の表示の PMI と保存したビュー） |
| BOM | 部品表 |
| MESH | メッシュと解析の結果（inp、frd、VTK） |
| ANA | 解析の報告書（qmd） |
| CHK | 検査の結果の記録 |
| FAB | 製造に出す STEP のデータ |

### 解析の報告書の手順

ライターは、FDA 2023 が規定する 9 段の手順を、次の表のレビューまでに終え、解析の報告書（ANA）に記録する（決定 14、22）。

| レビュー | 完了する手順 | $\nu(\text{ANA}, k)$ |
|---|---|---|
| SRR | 1〜3 | 3 |
| PDR | 4〜6 | 6 |
| CDR、QR、AR、ORR | 7〜9 | 9 |

1. 手順ごとに、報告書に記録の節を書く。手順の名前と節の名前は、docs/waiso-auth/cad/process.md の「解析の報告書の手順」にある。
2. YAML の欄 steps に、手順の番号と、その節の見出しを書く。

   ```yaml
   steps:
     "1": 関心のある質問
     "2": 使用の文脈
     "3": モデルのリスク
   ```

3. 管理システムは、steps の番号を "1" から順に見る。空でない値を持つ番号が途切れずに続く間、番号を計数する。最後に計数した番号が、完了した手順の番号 $\hat\nu$ である。例えば、"1"、"2"、"4" だけがあれば、$\hat\nu = 2$ である。$\hat\nu < \nu(\text{ANA}, k)$ のとき、報告書はレビュー $k$ を通らない。

## 製造に出す STEP の出力

製造に出す STEP のデータ（FAB）の出力は、取り消せない操作である。

1. `waiso_request(kind, target, reason)` で、人間に承認を依頼する。
2. 人間が、管理 GUI の「承認リクエスト」のビューで決定するまで、出力を開始しない。
