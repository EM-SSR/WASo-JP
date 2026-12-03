# WAISO-Auth を作成する順序の計画（ブートストラップ）

メインエージェントとサブエージェントは、前のフェーズの成果物で次のフェーズを確認しながら、WAISO-Auth を作成する。各フェーズが作成するものの式は、[formalization/](formalization/README.md)、[pcb/formalization.md](pcb/formalization.md)、[cad/formalization.md](cad/formalization.md) にある。「決定 N」は、[decisions.md](decisions.md) の決定の番号である。工程は、ECSS（欧州宇宙標準化協力機構。European Cooperation for Space Standardization）のレビューで区切る。このファイルで使用するレビューの略語は、次のとおりである。ほかのレビューの略語は、[docs/waiso/formalization.md](../waiso/formalization.md) の表にある。

- SRR：System Requirements Review
- PDR：Preliminary Design Review
- CDR：Critical Design Review

部分 $a$ のソースのディレクトリーを src($a$) と記載する。src($a$) は、次の 4 個である（決定 24、[formalization/tree.md](formalization/tree.md)「依存の木と部分の場所」）。ディレクトリーは、中に置くものができたフェーズで作成する。

- src/WAISO-harness/waiso
- src/WAISO-harness/waiso_auth
- src/WAISO-harness/waiso_for_pcb
- src/WAISO-harness/waiso_for_cad

FreeCAD のアドオン FreeCAD-WAISO は、src/WAISO-harness の外の src/FreeCAD-WAISO に置く（決定 27、29）。src/WAISO-harness に置くコードは、メインエージェントが記載する。アドオンは、ライターが記載する（決定 29）。各フェーズの「作るもの」の最初の行に、書き手を記載する。

## フェーズの順序

フェーズの間の依存は、次のとおりである。矢印は、前のフェーズの成果物を後のフェーズが使用することを表す。

```mermaid
flowchart LR
  p0["0 分割"] --> p4["4 審査"]
  p1["1 和訳"] --> p3["3 規則の版 1"]
  p2["2 メッシュの品質の調査"] --> p3
  p2 --> p6["6 アドオン"]
  p5["5 ツール"] --> p6
  p3 --> p7["7 CAD の検査"]
  p4 --> p7
  p6 --> p7
  p4 --> p8["8 CAD の工程"]
  p7 --> p9["9 管理 GUI"]
  p8 --> p9
  p9 --> p10["10 スキル"]
  p10 --> p11["11 小さな例"]
```

フェーズ 0、1、2、5 は、並行して進められる。フェーズ 3 は、和訳で作成した用語集 $T$ と、フェーズ 2 のしきい値を使用する。そのため、フェーズ 3 は、フェーズ 1 と 2 の後に置く。フェーズ 6 のアドオンは、フェーズ 2 の測度の式と、フェーズ 5 で追加した FreeCAD を使用する。

## 分割、和訳、メッシュの品質の調査（フェーズ 0〜2）

今の WAISO を部分に分け、CAD の規格を訳し、メッシュの品質のしきい値を調査する。

| フェーズ | 作成するもの | 置くディレクトリー | 確認の方法（合否の条件） |
|---|---|---|---|
| 0 | 書き手：メインエージェント。<br>今の src/WAISO-harness/waiso を、waiso、auth、pcb の 3 個の部分に分割する。モジュールの置き先は、[generalization.md](generalization.md)「今の WAISO を分割する先」の表による。society/plugins.py の HARNESSES を、[formalization/tree.md](formalization/tree.md)「読み込みの順序」の列にする。成果物の表 docs/waiso/process.md を docs/waiso-auth/pcb/process.md に移す | src(waiso)、src(auth)、src(pcb)、docs/waiso-auth/pcb/ | 次の四つが全て成り立つ。<br>・分割する前に、src/WAISO-harness/tests の 16 件の試験を実行し、試験の名前と結果（成功、失敗、スキップ）の組を記録する。分割した後の試験は、同じ組を返す。試験の中で変えるのは import のパスだけである<br>・`tools/list` のツールの名前の集合が、分割する前と同じである<br>・部分 $a$ の import が指す部分 $b$ は、全て $(a, b) \in E^{+}$ を満たす。Python の ast で import を計数して確認する<br>・organize が、PCB の工程の状態を、分割する前と同じに返す |
| 1 | 書き手：和訳はライター。standards.tsv の列と行は、メインエージェント。<br>CAD の規格を standards.tsv に追加し、和訳する。CAD の規格は、全て $\pi(s) = \text{可}$ である（決定 1、3、18）。standards.tsv には $\pi(s)$ の列を追加する。NASA-STD-7009B と、FDA（米国食品医薬品局）の 2016 年と 2023 年のガイダンスは、全文を訳す（決定 25）。ほかの規格は、無料の範囲を訳す。手順は [docs/waiso/translation.md](../waiso/translation.md) による | src(waiso)/data/、docs/sources/standards/ の機械の群、docs/md-ref/WAISO-JP/ | translation.md「検査」の 7 項目が全て成り立つ。Quarto の描画が通る。waiso_standards の結果に、追加した規格が出る |
| 2 | 書き手：調査のライター。<br>メッシュの要素品質の調査。調査のライターが、次のものを調査する（決定 21）。<br>・測度の集合 $\mathcal{K}_{\text{mesh}}$<br>・各測度の式<br>・要素の種類 $\kappa$ ごとのしきい値 $\theta^{\mathrm{lo}}_{\kappa,t}$ と $\theta^{\mathrm{hi}}_{\kappa,t}$<br>手順は [survey/method.md](survey/method.md) による。<br>調査の後に、人間が、しきい値の出典を Verdict 4 月版と MAPDL の誤りの値に決定した（決定 30） | docs/waiso-auth/survey/ | 次の三つが全て成り立つ。<br>・$\mathcal{K}_{\text{mesh}}$ が、アスペクト比とヤコビアンを含む<br>・各測度と各しきい値に、出典と、出典から引いた文がある<br>・[survey/README.md](survey/README.md) の一覧に、調査のファイルがある |

## 規則の版 1 と、auth の審査（フェーズ 3、4）

CAD の規則の版 1 を記載し、分野によらない審査を実装する。

| フェーズ | 作成するもの | 置くディレクトリー | 確認の方法（合否の条件） |
|---|---|---|---|
| 3 | 書き手：規則の版 1 はライター。追加した列を参照するハーネスのコードは、メインエージェント。<br>規則の表に、判定者、分野、重大、件数の 4 列を追加する。ライターが、$Q_{\text{CAD}}$ の版 1 を記載する。ライターは、規則ごとに $\mathrm{maj}(q)$ と $n_q$ を理由と共に記載する（決定 19）。メッシュの規則には、フェーズ 2 のしきい値を出典と共に記載する。人間は、管理 GUI で版 1 の規則を承認する。$\Theta^{0}$ の値と理由は、表の後の節に記載する。列を追加すると、規則の文のハッシュが変わる。そのため、承認した規則は「要確認」に戻る。人間は、その規則を再承認する | docs/waiso/rules/ | 次の五つが全て成り立つ。<br>・全ての $q$ が $(s, c, \ell, \eta, d)$ を有する<br>・全ての $q$ が、$\mathrm{maj}(q)$ と $n_q$ の理由を有する<br>・全ての行が、[formalization/tree.md](formalization/tree.md)「プロファイルが出すデータ」の三つの式を満たす。スクリプトで確認する<br>・$K'_{\text{CAD}}$ の各検査に、規則が 1 件以上ある<br>・全ての CAD の規則の $\sigma_q$ が、承認か廃止である |
| 4 | 書き手：メインエージェント。<br>auth の審査。次のものを実装する。<br>・判定の値 $z_q$<br>・所見 $f$、証拠 $\mathrm{ev}$、所見の $\Sigma$ の表<br>・分類 $\chi$、扱い、提出の条件<br>・反論で落とす所見 $\mathcal{R}(\delta)$<br>・$\mathrm{pass}_d$<br>・成果物の型 $\mathrm{type}(\delta)$ と、censor_text の、型による絞り | src(auth)、src(auth)/tests | 次の四つが全て成り立つ。<br>・$\chi$ の試験：入力の組 $(\ell, z, \mathrm{maj}, [\# \ge n_q])$ の $3 \cdot 5 \cdot 2 \cdot 2 = 60$ 組の全てで、$\chi$ と扱いが [generalization.md](generalization.md) と [formalization/review.md](formalization/review.md) の式に一致する<br>・$\mathrm{maj} = 0$ の全ての規則で、扱いが、[docs/waiso/formalization.md](../waiso/formalization.md) の $\mathrm{act}(q)$ と一致する<br>・フェーズ 0 の 16 件の試験が、同じ組を返す<br>・同じ $H(\delta)$ の成果物を 2 回審査すると、同じ所見の集合が出る |

## CAD のツール、アドオン、検査、工程（フェーズ 5〜8）

CAD の検査のツールを追加し、アドオンと、waiso-for-cad の検査と工程の表を作成する。

| フェーズ | 作成するもの | 置くディレクトリー | 確認の方法（合否の条件） |
|---|---|---|---|
| 5 | 書き手：ツールと MCP の設定はメインエージェント。立方体の出力と、確認した結果の記述は、ライター。<br>検査のツールを追加する（決定 23）。<br>・FreeCAD 1.1.4 を D:\Programs\FreeCAD に追加する（2026-11-24 に済み）<br>・SFA（NIST の STEP File Analyzer and Viewer）5.54 を D:\Programs\SFA に追加する<br>・OCCT（Open CASCADE Technology）の Python のライブラリーを、waso の MCP（Model Context Protocol）サーバーを起動する uv の --with で追加する<br>・freecad-mcp のアドオンを FreeCAD に追加し、MCP サーバー freecad-mcp を登録する<br>MCP サーバーの設定は .mcp.json にある。サブエージェントは設定のファイルを書き換えないので、この設定はメインエージェントか人間が記載する。各ツールの版を、証拠の tool と version に記載する。[cad/formalization.md](cad/formalization.md)「FreeCAD での作り方」の、まだ確認していない点（TechDraw の DXF の寸法）を GUI の FreeCAD で確認し、結果を同じ節に記載する | D:\Programs\FreeCAD、D:\Programs\SFA | 次の三つが全て成り立つ。<br>・各ツールが版を表示する<br>・各ツールが、NIST が配布する PMI（製品と製造の情報。Product and Manufacturing Information）のテストケース（STEP のファイル）を参照し、誤りなく完了する<br>・ライターが freecad-mcp で FreeCAD に立方体を作成し、STEP に出力する。SFA が、そのファイルの構文の誤りを 0 件と返す。AP242 の出力は、フェーズ 6 のアドオンで確認する |
| 6 | 書き手：ライター（決定 29）。<br>アドオン FreeCAD-WAISO（決定 27、28）。[cad/addon.md](cad/addon.md) の次の 3 個の部分を作成する。<br>・PMI と保存したビューと GVP（検証用のプロパティー。Geometric Validation Properties）を、FreeCAD のオブジェクトのプロパティーに有する<br>・AP242 の出力 $W_{242}$<br>・CalculiX の入力のファイル（inp）と結果のファイル（frd）、VTK（Visualization Toolkit）のファイルの読み込み $R_{\mathrm{fmt}}$ と、要素の品質の測度 $O(\delta)$<br>アドオンは、freecad-mcp の execute_code と FreeCADCmd から呼べるようにする。FreeCAD のインストール先のファイルは編集しない。addon.md の、まだ確認していない 2 点を確認し、結果を記載する。[cad/formalization.md](cad/formalization.md)「メッシュ」の節で未確認として記録した点も確認する。記録した点は、シェルとはりを含む解析で、節点と要素の数をどう比べるかである | src/FreeCAD-WAISO、src/FreeCAD-WAISO/tests | 次の三つが全て成り立つ。<br>・PMI を付けた部品から、アドオンで AP242 を出力する。SFA がそのファイルを参照し、FILE_SCHEMA が AP242 である。意味を有する PMI の型ごとの数と GVP の数が、FreeCAD のプロパティーの数と一致する（addon.md の $n_{\text{SFA}}$ の式）<br>・アドオンを、別のディレクトリーに再インストールする。同じ入力から、SFA が計数した PMI と GVP の数と、$R_{\mathrm{fmt}}$ と $O(\delta)$ の値が、再インストールする前と同じになる<br>・CalculiX の例の inp と frd から、節点と要素の数を参照する。frd から参照した数は、frd で節点のブロック（2C）と要素のブロック（3C）の見出しが示す数と一致する。立体の要素だけの例では、inp と frd の数が一致する |
| 7 | 書き手：src(cad) はメインエージェント。例の 3D モデル、2D 図面、メッシュは、ライターが FreeCAD とアドオンで作成して出力する（決定 26）。<br>waiso-for-cad の検査 $K'_{\text{CAD}}$ と $\Pi_{\text{CAD}}$ の登録。検査は、[cad/formalization.md](cad/formalization.md)「検査」の表の全ての行である。mesh-count と mesh-quality は、FreeCADCmd でアドオンを呼ぶ | src(cad)、src(cad)/tests | 次の三つが全て成り立つ。<br>・検査ごとに、違反を追加した例で $z$ が違反になり、違反のない例で $z$ が合格になる<br>・report-gci が、Celik ら（2008）の表 1 の 3 例で、$p$、$\varphi_{\text{ext}}$、$e_a$、GCI（格子収束指数。Grid Convergence Index）を表の桁で再現する（第 1 例は $p = 1.53$、GCI $= 2.2\,\%$）<br>・pmi と gvp-assembly が、NIST のテストケースで SFA の値と一致する |
| 8 | 書き手：process.md はライター。organize への登録のコードは、メインエージェント。<br>CAD の成果物の表。$\Delta_{\text{CAD}}$ の行ごとの成熟度 $\mu$ と、解析の報告書の $\nu$ を記載する。$\nu$ は、[cad/formalization.md](cad/formalization.md)「工程と成果物」の式である（決定 22）。9 段の手順は、FDA 2023 が規定する。手順の名前は、FDA 2023 の V 節で確認して記載する。STEP、PDF、DXF、inp、frd、VTK の成果物ごとに、出力した FreeCAD のドキュメントを、成果物が依存するファイルとして organize に登録する | docs/waiso-auth/cad/process.md、src(cad) | 次の二つが全て成り立つ。<br>・CAD のモデルを organize に登録すると、organize が成果物の状態を返す。FreeCAD のドキュメントを変えると、出力した成果物が「要更新」になる<br>・$\mathrm{pass}_{\text{CAD}}(k)$ の試験で、$\hat\nu$ と $\nu$ の大小、$\mathrm{submit}$ の真偽の全ての組が、[formalization/review.md](formalization/review.md) の式に一致する |

## 管理 GUI、スキル、小さな例（フェーズ 9〜11）

管理 GUI のビューとスキルを作成し、小さな例を CDR まで通す。

| フェーズ | 作成するもの | 置くディレクトリー | 確認の方法（合否の条件） |
|---|---|---|---|
| 9 | 書き手：メインエージェント。<br>管理 GUI のビュー：プロファイル、所見、依存の木。organize の工程のビューに $\hat\nu$ と $\nu$ を追加する | src(auth)/gui/ | [formalization/gui.md](formalization/gui.md) の件数の式が、全ての絞りの条件で成り立つ。依存の木の辺が $E$ に、ノードの順が HARNESSES の列に一致する |
| 10 | 書き手：メインエージェント。<br>スキル waiso-auth、waiso-for-pcb、waiso-for-cad の SKILL.md。スキル waiso は、規格のデータのスキルとして保持し、内容を規格のデータに絞って改訂する（決定 24）。D:\work とグローバルへの登録は、.claude に記載するので、メインエージェントか人間がする | 各部分のスキルのディレクトリー | 新しいセッションで、4 個のスキルが一覧に出て、SKILL.md が参照できる |
| 11 | 書き手：ライター。<br>小さな例を、SRR から CDR まで通す。PCB は電源と LED の回路（src/WAISO-harness/tests/fixtures/led）である。CAD の例は、穴を有する部品 1 個である。ライターは、freecad-mcp で FreeCAD とアドオンを操作し、次の四つを作成する。<br>・3D モデル<br>・2D 図面<br>・3 個の格子の解析。FreeCAD の FEM（有限要素法）と CalculiX で解き、inp、frd、VTK を出力する<br>・解析の報告書 | 例のディレクトリー。場所はユーザーに聞く | $\mathrm{pass}_{\text{PCB}}(\mathrm{CDR})$ と $\mathrm{pass}_{\text{CAD}}(\mathrm{CDR})$ が真になる。全ての成果物が承認か除外で、$\mathrm{submit}$ が真である |
