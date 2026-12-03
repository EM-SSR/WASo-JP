# eval：部品の良否判定モデルの評価の記録

src/ で `python -m partcheck.evaluate ../data/test.csv ../model ../eval` を実行して、2026-11-25 に書いた評価の記録（成果物 EVLG）である。記録は、作った後に変えない。モデルの評価の報告書（docs/model-evaluation.qmd）は、欄 results.ID.records に、この記録を挙げる。管理システムは、その報告書を審査するときに、記録の値を判定する。

| ファイル | 中身 | 読む検査 |
|---|---|---|
| classification-fp16.json | FP16 のモデルの正解と予測 | nw-classification |
| classification-fp32.json | FP32 のモデルの正解と予測 | 参照の正解率の元 |
| calibration-fp16.json | 確信度と正誤 | nw-ece |
| fairness-fp16.json | ライン、正解、予測 | nw-fairness |
| quantization-fp16.json | FP32 と FP16 の出力の配列の組 | nw-quantization |
| ratio-fp16.json | 参照の正解率 | nw-ratio |
| neurobench-fp16.json | モデルと、層ごとの入力の活性の配列 | nw-neurobench |
| arrays/ | 記録が参照する npy の配列（arrays/README.md） | — |

## 略語

| 略語 | 元の用語 |
|---|---|
| FP32、FP16 | 32 ビットと 16 ビットの浮動小数点数 |
| JSON | データを書く形式の名前（JavaScript Object Notation） |
| npy | NumPy が配列を保存するファイルの形式 |
