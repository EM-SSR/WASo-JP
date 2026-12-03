# jobs

検査が uv の環境で走らせるスクリプトである。どのスクリプトも waiso のパッケージを読み込まない。runner.py の PINS が、入れるライブラリーと版を決める。

| ファイル | ライブラリー | 入力と出力 | 中身 |
|---|---|---|---|
| formats.py | onnx、nir、nnef | モデルのパス → {error, kind} | onnx.checker.check_model（full_check）、nir.read（type_check）、NNEF のパーサー |
| fairness.py | fairlearn | 標準入力の JSON {metric, items} → {value, groups} | DPD、DPR、EOD |
| arrays.py | NumPy、onnx | 標準入力の JSON {task: quantization か neurobench, ...} → 量の値 | SQNR、正規化 L2 誤差、フットプリント、結合と活性のスパース率、SynOps |
