# model：部品の良否判定モデルの ONNX のファイル

| ファイル | 中身 |
|---|---|
| part-check-fp16.onnx | 配備する FP16 のモデル（PCHK-MODL-FP16、成果物 MODL） |
| part-check-fp32.onnx | 参照の FP32 のモデル（PCHK-MODL-FP32） |
| weights.json | 学習した重みと、標準化の値と、学習の設定。2 個のモデルの元である |

モデルは、src/ で `python -m partcheck.export ../model/weights.json ../model` を実行して書いた。コマンドは、取扱説明書（docs/user-manual.qmd）にもある。

## 略語

| 略語 | 元の用語 |
|---|---|
| ONNX | ニューラルネットワークのモデルの交換の形式（Open Neural Network Exchange） |
| FP32、FP16 | 32 ビットと 16 ビットの浮動小数点数 |
| JSON | データを書く形式の名前（JavaScript Object Notation） |
| PCHK、MODL | この例のシステムの記号と、モデルの成果物の記号 |
