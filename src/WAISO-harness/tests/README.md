# tests

強いルールの検査（waiso_auth/checks/、waiso_for_pcb/checks/）と、規則の表から検査を呼ぶ流れ（waiso_auth/verify.py）を確認する。docs/waiso-auth/bootstrap.md のフェーズ 0 で、分ける前と後の結果を比べるのにも使う。

src/WAISO-harness で次を実行する。KiCad（9.0 か 10.0）が必要である。PYTHONPATH に src/WASo-JP-harness と src/WASo-organize-harness を入れる。

```
python -m unittest discover tests
```

| ファイル | 内容 |
|---|---|
| test_checks.py | 検査の種類ごとの試験 |
| test_rules_tables.py | docs/waiso/rules/ の全ての行が、依存の木の型と検査の制約を満たすこと。Design、SW、NW の全ての検査に規則があること。setUpClass と tearDownClass の名前は unittest が決める |
| test_media.py | エディターとジャッジに渡す画像、音声、動画の形（WASo-JP harness の society/media.py）。ffmpeg と Chromium の headless shell が必要である |
| test_verify.py | 規則の表、承認の状態、検査をつないだ流れの試験。承認の前、承認の後、規則の文が変わった後を見る。setUp と tearDown の名前は unittest が決める |
| test_review.py | 分類 $\chi$ と扱いの 60 組、件数での格上げ、人間が判定する規則、情報不足、$\mathrm{pass}_d(k)$、同じ成果物の審査が同じ所見を返すこと |
| test_cad.py | CAD のプロファイルの検査。報告書の検査、STEP の型と構文、形状と GVP の検査、検証用のプロパティー（pmi、gvp-assembly）、2D 図面の検査、メッシュの検査。FreeCAD と SFA と uv が必要である。uv は ezdxf と VTK の環境を作る |
| test_review.py の追加 | 成果物が書くしきい値（決定 42）、判定者 LH（決定 41）、祖先のプロファイルの規則（決定 38） |
| test_software.py | Software の判定（共通の形式から）と、Python のアダプター。uv が必要である |
| test_design.py | Design の 8 個の検査。画面と SVG の検査は、Playwright の Chromium と npm が必要である |
| test_neuralware.py | Neuralware の 14 個の検査のうち、形式、項目、判定者の記録、量の検査。uv が必要である |
| test_docs.py | Docs の 10 個の検査の、違反を入れた例と違反のない例。docs-sentence と docs-language は lid.176 と kuromoji が必要である。setUp の名前は unittest が決める |
| test_management.py | MG の 13 個の検査。schedule.md の計画を写した fixtures/management/schedule.plan.json で、JCL が 0.718 になること。setUp の名前は unittest が決める |
| test_math.py | Math の 8 個の検査。math-symbols は LaTeXML、math-z の段は fuzz、math-theorems は lake が必要で、ないときは飛ばす |
| test_management_records.py | MG のタスクの記録、テーラリングの表、管理システムへの接続、検査が情報不足になる分岐。Σ は一時のデータベースに作る。setUpClass と setUp の名前は unittest が決める |
| test_math_branches.py | Math の情報不足になる分岐、外部のツールがないときの分岐、定理の文の API |
| conftest.py | pytest のための設定。同じ管理システムのハーネスを読み込みのパスに入れ、fixtures/ を試験の対象から外す |
| fixtures/ | 試験に使う回路図、ネットリスト、基板、STEP、DXF、qmd。software/ は 5 言語の小さなプロジェクト |
