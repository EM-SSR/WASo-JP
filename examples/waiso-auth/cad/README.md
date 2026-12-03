# 穴付きの板の CAD の例の説明（WAISO-Auth）

このファイルは、WAISO-Auth で審査する CAD の例を説明する。WAISO-Auth は、成果物を承認済みの規則で審査する仕組みである（.claude/skills/waiso-auth/SKILL.md）。この審査は、成果物を認証官へ出す前の段階で行う。この例では、エージェントが、穴付きの板（以下、板）の成果物を FreeCAD で作る。エージェントは、成果物を WAISO-Auth で審査して、工程を SRR から CDR まで進める。

この例の目的は、CAD の工程を SRR から CDR まで動かせるかを確かめることである。確かめるときは、WAISO-Auth の次の三つを使う。

- `waiso_check` が出す所見
- 提出の条件 submit
- レビューを通る条件 pass_CAD

結果は、次のとおりである。CDR までに成熟度を求める 16 行の成果物は、全て差戻しの所見を持たず、提出できる。16 行の成果物の状態は「レビュー中」である。CDR を通るかは、人間が成果物を承認した後に決まる。製造に出す STEP の書き出しは、人間の承認を待っている（依頼 5）。

## パスと略語

このファイルのパスのうち、次の文字列で始まるものは、WASo-JP のリポジトリーのルートからの相対パスである。

- docs/waiso-auth/
- .claude/
- src/

ほかのパスは、examples/waiso-auth/cad/ からの相対パスである。

このファイルで使う略語は、次のとおりである。

| 略語 | 元の用語 |
|---|---|
| CAD | コンピューターによる設計（Computer-Aided Design） |
| SRR、PDR、CDR、QR | システム要求レビュー、基本設計レビュー、詳細設計レビュー、適格性確認レビュー |
| STEP、AP242 | 製品データの交換の規格 ISO 10303、その応用規格 242 |
| PMI | 製品と製造の情報（Product and Manufacturing Information） |
| GVP | 形状の検証用のプロパティー（Geometric Validation Properties） |
| DXF | CAD の図面を交換する形式（Drawing Exchange Format） |
| PDF | 印刷の体裁を保つドキュメントの形式（Portable Document Format） |
| FEM | 有限要素法（Finite Element Method） |
| VTK | 解析の結果を可視化するライブラリーと、そのファイルの形式（Visualization Toolkit） |
| GCI | 格子収束指数（Grid Convergence Index） |
| RPC | 遠隔手続呼出し（Remote Procedure Call） |
| SHA-256 | ファイルの内容から 256 ビットの値を求める関数の名前（Secure Hash Algorithm 256-bit） |
| SFA | STEP File Analyzer and Viewer。米国国立標準技術研究所（NIST）が出す、STEP を検査するツール |
| GUI | 画面で操作するユーザーインターフェース（Graphical User Interface） |
| API | プログラムから管理システムを呼ぶ口（Application Programming Interface） |
| SYRS ほかの英大文字の成果物の記号 | docs/waiso-auth/cad/process.md の成果物の表で定めた記号 |

## 部品

板は、アルミニウム合金 EN AW-5754 の長方形の板である。長さ 80 mm、幅 30 mm、厚さ 6 mm で、左の端の近くに、直径 10 mm の穴（⌀10 H7）を 1 個持つ。穴の中心は、左の端の面から 15 mm、前の側面から 15 mm にある。板は、穴に通したピンで支えられ、右の端（自由端）の面で、底の面に垂直な向きの 100 N の荷重を受ける。

意味の PMI は、計算機が読める形で STEP に書いた寸法、幾何公差、データムである。3D モデルの意味の PMI は、次の 11 個である。

| 種類 | 対象 | 値 |
|---|---|---|
| データム A | 底の面 | — |
| データム B | 左の端の面 | — |
| データム C | 前の側面 | — |
| 寸法 | 穴の直径 | ⌀10 H7 |
| 寸法 | 長さ（データム B から右の端の面） | 80 ± 0.3 mm |
| 寸法 | 幅（前の側面から後ろの側面） | 30 ± 0.2 mm |
| 寸法 | 厚さ（底の面から上の面） | 6 ± 0.1 mm |
| 寸法 | 穴の位置（データム B から穴） | 15 ± 0.1 mm |
| 寸法 | 穴の位置（データム C から穴） | 15 ± 0.1 mm |
| 幾何公差 | 穴の直角度 | ⌀0.05、データム A |
| 幾何公差 | 底の面の平面度 | 0.05 |

要求は、要求仕様（docs/syrs.qmd）にある。解析の結果は、解析の報告書（analysis/ana.qmd）にある。最大の変位は、3 個の格子の解から外挿して 0.2119 mm で、GCI は 0.28 % である。

## 成果物の一覧

エージェントは、このプロジェクトを、`waso_organize_plan(root="examples/waiso-auth/cad", model="waiso-cad")` で管理システムの工程の表に登録した。次の表は、CDR までに成熟度を求める 16 行の成果物である。パスと基になるファイルは、`waso_organize_deliverable` の path と traces に指定した値である。人間が成果物を承認すると、管理システムは、パスのファイルと基になるファイルの SHA-256 を記録する。

| 記号 | パス | 基になるファイル | 審査の型 | CDR で求める成熟度 | 状態 |
|---|---|---|---|---|---|
| SYRS | docs/syrs.qmd | — | 要求仕様 | Updated | レビュー中 |
| SDP | docs/sdp.qmd | docs/syrs.qmd | ドキュメント | Updated | レビュー中 |
| REVP | docs/revp.qmd | docs/sdp.qmd | ドキュメント | Updated（PDR で求めた値） | レビュー中 |
| VERP | docs/verp.qmd | docs/syrs.qmd | ドキュメント | Updated | レビュー中 |
| ARCH | docs/arch.qmd | docs/syrs.qmd | ドキュメント | Updated | レビュー中 |
| MDL | model/plate.step | freecad/plate.FCStd | 3D モデル、2D 図面（AP242） | Baseline | レビュー中 |
| DRW | drawing/plate.dxf | freecad/plate.FCStd、drawing/plate.pdf、drawing/drawings.qmd、model/plate.step | 2D 図面（DXF） | Baseline | レビュー中 |
| BOM | docs/bom.qmd | docs/arch.qmd、model/plate.step | ドキュメント | Baseline | レビュー中 |
| MESH | analysis/Mesh_grid1.frd | analysis/plate-fem.FCStd と、ほかの 8 個の inp、frd、vtu | メッシュと解析の結果 | Baseline | レビュー中 |
| ANA | analysis/ana.qmd | 3 個の格子の frd、docs/syrs.qmd | 解析の報告書 | Baseline | レビュー中 |
| CHK | docs/chk.qmd | model/plate.step、drawing/plate.dxf、analysis/ana.qmd | ドキュメント | Baseline | レビュー中 |
| FAB | docs/fab.qmd | freecad/plate.FCStd、model/plate.step | ドキュメント | Preliminary | レビュー中 |
| VERR | docs/verr.qmd | docs/verp.qmd、docs/chk.qmd | ドキュメント | Preliminary | レビュー中 |
| USRD | docs/usrd.qmd | docs/syrs.qmd | ドキュメント | Preliminary | レビュー中 |
| DOCL | docs/docl.qmd | — | ドキュメント | Updated | レビュー中 |
| HDR | docs/docl.qmd | — | ドキュメント | Updated | レビュー中 |

docs/waiso-auth/cad/process.md の成果物の表は、ACCP と MNTP について、CDR までのどのレビューでも成熟度を求めない。そのため、ACCP と MNTP は「未着手」のままにした。どちらも pass_CAD(CDR) の式に入らない。

管理システムは、成果物ごとに 1 個のパスを持つ。2D 図面のパスは DXF で、PDF は基になるファイルの一つである。DXF には、3D モデルと比べる検査 drawing-dxf があり、PDF の型に当てる承認した規則はないからである。2D 図面（AP242）は、3D モデルの STEP そのものである。メッシュと解析の結果は 9 個のファイルから成る。パスは最も細かい格子の frd で、ほかの 8 個は基になるファイルである。HDR は、各ドキュメントのヘッダーである。ヘッダーの一覧を docs/docl.qmd に書いたので、HDR のパスは DOCL と同じ docs/docl.qmd にした。

## 審査の結果

次の表は、`waiso_check(path, target)` の結果である。target は、上の表の「審査の型」の値である。「注意」の列は、懸念事項の所見の数である。懸念事項の所見は、判定の値が「人の確認」か「情報不足」の所見だけである。

| パス | 差戻し | 注意 | 注意のうち人の確認 | 注意のうち情報不足 | 提出 |
|---|---|---|---|---|---|
| model/plate.step（3D モデル） | 0 | 6 | 3 | 3 | できる |
| model/plate.step（2D 図面（AP242）） | 0 | 6 | 3 | 3 | できる |
| drawing/plate.dxf | 0 | 0 | 0 | 0 | できる |
| drawing/plate.pdf | — | — | — | — | 型に当てる承認した規則がない |
| analysis/ の inp、frd、vtu（9 個） | 0 | 各 12 | 0 | 各 12 | できる |
| analysis/ana.qmd | 0 | 8 | 6 | 2 | できる |
| docs/syrs.qmd | 0 | 0 | 0 | 0 | できる |
| docs/ のほかの 10 個の qmd | 0 | 0 | 0 | 0 | できる |
| drawing/drawings.qmd | 0 | 0 | 0 | 0 | できる |

3D モデルの審査では、次の検査も実行した。どれも違反を出さなかった。

- SFA の構文の検査
- 形状の検査
- GVP の検査
- 2D 図面（AP242）の検査

DXF の審査では、DXF の 6 個の寸法の値（80、30、10、15、15、6）と公差クラス H7 が、3D モデルの意味の PMI と同じであることを確かめた。

## 注意の所見の一覧

### 人の確認

次の 9 件は、人間が判定する規則の所見である。人間が、管理 GUI の「所見」のビューで判定の値を決める。「見た値」の列は、エージェントがファイルを読んで見た値である。エージェントは、判定の値を決めていない。

| 規則 | 成果物 | 確かめる点 | 見た値 |
|---|---|---|---|
| WM-29 | model/plate.step | 3D モデルの形状が尺度 1:1 である | GVP の体積は 13,928.76 mm³ で、80 × 30 × 6 − π × 5² × 6 と同じである |
| WM-30 | model/plate.step | 完全にはモデル化しない形体に、仕様の注記がある | 板には、ねじ山などの形体がない |
| WS-28 | model/plate.step | 表示の PMI の点が、注記の平面に平行な平面の上にある | 注記の平面は、上の面に平行な平面（法線 +Z）と、前の側面に平行な平面（法線 −Y）である |
| WV-15 | analysis/ana.qmd | モデルと比較対象の一致の度合いが、使用の文脈が求める精度を満たす | 比較対象がない。妥当性確認は QR の前の試験 T-1 で行う |
| WV-16 | analysis/ana.qmd | 結果の図とグラフが、軸のラベル、単位、凡例を持つ | 報告書は図とグラフを持たない。結果は表で示した |
| WV-20 | analysis/ana.qmd | 提案した用途が、モデルの許された用途の中にある | 用途は、100 N 以下の荷重で REQ-1 を判断すること |
| WV-31 | analysis/ana.qmd | モデルのリスクが、影響度と重大さの組から決まる水準と同じである | 影響度は中、重大さは低、リスクは低。升の値は、ライターの判断である |
| WV-34 | analysis/ana.qmd | 信頼性の証拠が、因子ごとに目標に達する | 4 個の因子とも目標に達したと書いた |
| WV-36 | analysis/ana.qmd | モデルのリスクが高い解析ほど、目標の段階を高くする | リスクが低いので、目標を最も高い段階か、その一つ下にした |

### 情報不足

| 規則 | 成果物 | 理由 |
|---|---|---|
| WS-18 | model/plate.step | 板は 1 個の部品で、アセンブリーの検証用のプロパティーを持たない |
| WS-33、WS-34 | model/plate.step | FreeCAD-WAISO は、PMI の検証用のプロパティーを STEP に書かない |
| WV-44〜WV-48、WV-50、WV-52〜WV-57 | 9 個のメッシュのファイル | 要素は 2 次の四面体である。規則は、要素の種類と測度の組ごとにしきい値を持つ。しきい値を持つ組のうち、ファイルに値がある組がない |
| WV-6、WV-7 | analysis/ana.qmd | 出典のある比較の値がないので、欄 vv20 を書いていない |

## 承認とレビューを通る条件

成果物の状態を「承認」にするのは人間である。人間は、16 行の成果物を、それぞれ「CDR で求める成熟度」の列の値で承認する。承認するときは、`waso_organize_deliverable(root="examples/waiso-auth/cad", code=記号, state="承認", maturity=成熟度)` を使う。

CDR を通る条件は、docs/waiso-auth/formalization/review.md の「レビューを通る条件」の式である。

```math
\mathrm{pass}_{\mathrm{CAD}}(\mathrm{CDR}) \iff \forall \delta \in \Delta_{\mathrm{CAD}} :\ \mu^{*}(\delta, \mathrm{CDR}) \text{ がある} \Rightarrow
\bigl(\sigma(\delta) = \text{承認} \land \hat\mu(\delta) \ge \mu^{*}(\delta, \mathrm{CDR}) \land \mathrm{submit}(\delta) \land \hat\nu(\delta) \ge \nu(\delta, \mathrm{CDR})\bigr) \lor \sigma(\delta) = \text{除外}
```

解析の報告書の欄 steps は、手順 1〜9 を持つ。そのため、$\hat\nu(\text{ANA}) = 9$ で、$\nu(\text{ANA}, \mathrm{CDR}) = 9$ を満たす。ほかの成果物では、$\nu = 0$ である。管理システムは、前のレビューで求めた成熟度を、後のレビューにも引き継ぐ。そのため、CDR を通る成果物は、SRR と PDR で求める成熟度も満たす。

人間が 16 行の成果物を承認した後に、メインエージェントか人間が、次の手順で条件を確かめる。

1. `waso_organize_state(root="examples/waiso-auth/cad")` を呼び、16 行の状態が全て「承認」で、成熟度が「CDR で求める成熟度」以上であることを確かめる。
2. 管理システムの API の /api/waiso-auth/gates?root=examples/waiso-auth/cad で、SRR、PDR、CDR の passed が真であることを確かめる。
3. API の結果の unsubmittable は、最新の審査で差戻しの所見を持つ成果物の記号の列である。例えば、unsubmittable が ["MDL"] なら、model/plate.step で `waiso_check` を呼び直し、差戻しの所見を直す。

## 製造に出す STEP の書き出し

製造に出す STEP は、2026-11-24 に、人間が依頼 5 を承認した後に、docs/fab.qmd の命令のとおり fab/plate-fab.step に書き出した。書き出した後の確認の 2 点（差戻しの所見が 0 件、GVP の体積が 13928.76 mm³）は、どちらも満たした。CDR の FAB は、製造の指示と書き出しの計画（docs/fab.qmd）で、成熟度は Preliminary である。書き出しの承認は、`waiso_request` で依頼した（依頼 5）。書き出し先は fab/plate-fab.step である。人間が管理 GUI の「承認リクエスト」のビューで決めるまで、書き出しを始めない。

## 作り方

エージェントは、FreeCAD 1.1.4 を GUI で起動した。FreeCAD の中では、freecad-mcp の RPC のサーバー（127.0.0.1:9875）が動く。エージェントは、このサーバーに、Python の xmlrpc.client で `execute_code` を送った。送ったスクリプトは、次の 8 個である。8 個のスクリプトは、エージェントの作業のディレクトリーに置いた。examples/waiso-auth/cad/ には入れていない。

| 順 | すること | 使った関数 |
|---|---|---|
| 1 | 箱（80 × 30 × 6 mm）から円柱（半径 5 mm、中心 (15, 15)）を引いた立体 Plate を作り、freecad/plate.FCStd に保存する | Part::Box、Part::Cylinder、Part::Cut |
| 2 | データム 3 個、寸法 6 個、幾何公差 2 個、保存したビュー 2 個を足し、model/plate.step に書き出す | freecad_waiso.api の add_datum、add_dimension、add_geometric_tolerance、add_saved_view、update_gvp、export_ap242 |
| 3 | TechDraw のページを作る。テンプレートは A4_Landscape_ISO5457_advanced.svg、投影は第一角法、尺度は 1:1 で、正面図と平面図を置く。隠れ線を出す | TechDraw::DrawPage、TechDraw::DrawProjGroup |
| 4 | 平面図と正面図に、3D モデルの PMI と同じ値の寸法 6 個を足す。幾何公差、データム、普通公差、材料の注記を足し、表題欄を書く | TechDraw::DrawViewDimension、TechDraw::DrawViewAnnotation |
| 5 | 穴の中心線を足す | makeCenterLine、makeCosmeticLine |
| 6 | ページを GUI で開いてから、PDF と DXF に書き出す | TechDrawGui.exportPageAsPdf、TechDraw.writeDXFPage |
| 7 | analysis/plate-fem.FCStd に model/plate.step を読み、3 個の解析を作る。材料、穴の面の固定、自由端の面の 100 N、Gmsh の 2 次の四面体の格子（2.0、3.0、4.5 mm）を置く | ObjectsFem、femmesh.gmshtools |
| 8 | 3 個の解析を CalculiX で解き、inp、frd、VTK を書き出す | femtools.ccxtools.FemToolsCcx、feminout.importVTKResults |

TechDraw のページを GUI で開かずに PDF を書き出すと、PDF の注記が全てページの中央に重なった。そのため、手順 6 では、ページを開いてから書き出した。

FreeCAD 1.1.4 の TechDraw は、DXF のヘッダーのコードページを ANSI_1252 にし、文字列を UTF-8 で書く。そのため、DXF をほかの CAD で開くと、⌀ と ± の文字が化ける。寸法の値と公差クラスの検査には影響しない（docs/chk.qmd）。

## ディレクトリーの中身

| パス | 中身 |
|---|---|
| README.md | このファイル |
| freecad/ | 板の FreeCAD のドキュメント（freecad/README.md） |
| model/ | 3D モデルの STEP（model/README.md） |
| drawing/ | 2D 図面の PDF、DXF、一覧（drawing/README.md） |
| analysis/ | FEM のドキュメント、3 個の格子の解析のファイル、解析の報告書（analysis/README.md） |
| docs/ | qmd で書いたほかの成果物（docs/README.md） |

例のルート examples/waiso-auth/cad/ は、メインエージェントの依頼で決まった。例の中のディレクトリーは、ルートの直下の 1 階層にとどめた。
