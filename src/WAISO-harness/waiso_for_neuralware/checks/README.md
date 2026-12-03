# checks

Neuralware の 14 個の検査である。式は docs/waiso-auth/neuralware/ の artifact-checks.md と metrics.md にある。

| 検査 | モジュール | 成果物の型 | 規則 |
|---|---|---|---|
| nw-format | artifacts.py | モデル（.onnx、.nir、graph.nnef） | しきい値なし |
| nw-items | artifacts.py | モデルカード、データの記録、影響評価、技術ドキュメント、レッドチーミングの報告書、モデルの評価の報告書 | しきい値なし。パラメーターの type を渡すと、その型の項目だけを見る |
| nw-judge-swap、nw-judge-reference | judges.py | 評価の記録 | しきい値なし |
| nw-judge-consistency | judges.py | 評価の記録を records に挙げた qmd | $Q^{\varnothing}$ |
| nw-classification、nw-ece、nw-asr、nw-fairness、nw-quantization、nw-ratio、nw-robustness、nw-neurobench、nw-energy | metrics.py | 同上 | $Q^{\varnothing}$。パラメーター metric（nw-ratio は of も） |

$Q^{\varnothing}$ の検査は、量を計算できないとき MissingData を送る。判定の値は情報不足になる。
