# cad：waiso-for-cad の設計の一覧

このディレクトリーには、機械設計（CAD。Computer-Aided Design、コンピューターによる設計）を審査するプロファイル waiso-for-cad の設計を置く。[decisions.md](../decisions.md) の決定 24 は、このディレクトリーを docs/waiso-auth の下に、pcb/ と対にして置くと規定する。決定 24 によって、ソースは src/WAISO-harness/waiso_for_cad に置く。FreeCAD のアドオン FreeCAD-WAISO のソースは、src/WAISO-harness の外の src/FreeCAD-WAISO に置く（decisions.md の決定 27、29）。

| パス | 内容 |
|---|---|
| [formalization.md](formalization.md) | プロファイル CAD の式。次の節からなる。<br>・規格<br>・成果物の形式と FreeCAD での作成の方法<br>・検査<br>・解析の報告書の検査<br>・工程と成果物 |
| [formalization-process.md](formalization-process.md) | formalization.md の節「工程と成果物」を分割したもの |
| [drawing.md](drawing.md) | 2D 図面の検査 drawing-dxf と drawing-ap242 の式。DXF と AP242 から注記を取り出す方法と、3D モデルの意味の PMI と比べる述語 |
| [process.md](process.md) | CAD の工程と成果物の表。各レビューで成果物に求める成熟度を規定する。解析の報告書については、米国食品医薬品局（FDA）の 2023 年のガイダンスが規定する手順を、どのレビューまでに完了するかも規定する |
| [process-analysis-report.md](process-analysis-report.md) | process.md の節「解析の報告書の手順」を分割したもの |
| [addon.md](addon.md) | FreeCAD のアドオン FreeCAD-WAISO の入力と出力の型。次のものを扱う。<br>・PMI（製品と製造の情報）と GVP（形状の検証用の値）を有する、FreeCAD のオブジェクトのプロパティー<br>・AP242（STEP の応用規格 ISO 10303-242）の出力<br>・メッシュと結果の読み込み |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-30 | 節を分割した formalization-process.md と process-analysis-report.md の行を追加した |
