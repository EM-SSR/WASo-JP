# tests：部品の良否判定モデルの試験

試験の記号は、単体と結合の試験計画（PCHK-TSTP）の記号である。

| ファイル | 試験 |
|---|---|
| test_data.py | UT-1〜UT-7（partcheck.data） |
| test_mlp.py | UT-8〜UT-14（partcheck.mlp、partcheck.train） |
| test_scores.py | UT-15〜UT-21（partcheck.scores、partcheck.records） |
| test_onnx_model.py | IT-1〜IT-4（partcheck.onnx_model、export、evaluate）。onnx がない環境では実行しない |

## 略語

| 略語 | 元の用語 |
|---|---|
| UT、IT | 単体試験（unit test）と結合試験（integration test）の記号に付ける接頭辞 |
| PCHK、TSTP | この例のシステムの記号と、単体と結合の試験計画の成果物の記号 |
