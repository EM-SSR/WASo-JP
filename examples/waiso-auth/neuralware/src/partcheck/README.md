# partcheck：部品の良否判定モデルのパッケージ

ファイルは、設計の要素（PCHK-SDD の D-1〜D-5）ごとに分けた。onnx と NumPy を使うファイルは、次の 3 個だけである。

- onnx_model.py
- export.py
- evaluate.py

| ファイル | 設計の要素 | 中身 |
|---|---|---|
| __init__.py | D-1 | 特徴量の順、呼びの値、標準化の尺度、版 |
| data.py | D-2 | 合成データの生成と、CSV の読み書き |
| mlp.py | D-3 | 多層パーセプトロンの推論、勾配、Adam |
| train.py | D-3 | 学習の設定と、重みの JSON の書き出し |
| onnx_model.py | D-4 | ONNX のモデルの組立てと実行 |
| export.py | D-4 | FP32 と FP16 のモデルの書き出し |
| evaluate.py | D-5 | 試験データでの評価と、記録の書き出し |
| scores.py | D-5 | 評価の量の計算 |
| records.py | D-5 | 評価の記録の中身と書き出し |

## 略語

| 略語 | 元の用語 |
|---|---|
| PCHK、SDD | この例のシステムの記号と、ソフトウェア設計ドキュメントの成果物の記号 |
| ONNX | ニューラルネットワークのモデルの交換の形式（Open Neural Network Exchange） |
| CSV | 値をコンマで区切ったテキストの形式（Comma-Separated Values） |
| JSON | データを書く形式の名前（JavaScript Object Notation） |
| FP32、FP16 | 32 ビットと 16 ビットの浮動小数点数 |
