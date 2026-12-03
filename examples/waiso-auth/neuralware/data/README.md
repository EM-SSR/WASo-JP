# data：部品の良否判定モデルの合成データ

src/ で `python -m partcheck.data ../data` を実行して作った合成データである。データの記録は、docs/data-record.qmd（PCHK-DATR）にある。

| ファイル | 中身 |
|---|---|
| train.csv | 訓練データ。2,000 件、乱数の種 1 |
| test.csv | 試験データ。1,000 件、乱数の種 2 |
