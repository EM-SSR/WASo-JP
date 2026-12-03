# arrays：評価の記録が参照する配列

partcheck.evaluate が書いた npy の配列である。

| ファイル | 形 | 中身 |
|---|---|---|
| probability-fp32.npy | 1,000 × 1 | FP32 のモデルの不良の確率 |
| probability-fp16.npy | 1,000 × 1 | FP16 のモデルの不良の確率 |
| inputs-layer1.npy | 1,000 × 4 | 配備するモデルで、1 層目の Gemm が受け取る値（標準化して float16 にした測定値） |
| inputs-layer2.npy | 1,000 × 12 | 配備するモデルで、2 層目の Gemm が受け取る値（隠れ層の活性、float16） |

## 略語

| 略語 | 元の用語 |
|---|---|
| npy | NumPy が配列を保存するファイルの形式 |
| FP32、FP16 | 32 ビットと 16 ビットの浮動小数点数 |
