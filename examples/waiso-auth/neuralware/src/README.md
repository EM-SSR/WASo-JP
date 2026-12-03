# src：部品の良否判定モデルの Python のプロジェクト

このディレクトリーは、部品の良否判定モデル（PCHK）の Python のプロジェクトである。Software のアダプターは、このディレクトリーをプロジェクトのルートにして、試験と解析を動かす。

| パス | 中身 |
|---|---|
| partcheck/ | パッケージ partcheck のソース（partcheck/README.md） |
| tests/ | 単体試験と結合試験（tests/README.md） |
| verification/ | アダプターが書いた試験の結果、網羅率、診断の記録（verification/README.md） |
| criticality.qmd | 重要度の分類の記録（成果物 CRIT）。ほかの qmd の成果物は docs/ にあるが、この記録だけは src/ に置く。Software の検査は、LCOV と SARIF のファイルのディレクトリーから親へたどって、重要度の分類の記録を探すからである（docs/waiso-auth/software/criticality-record.md） |
| mypy.ini | mypy の設定。onnx、NumPy、pytest の型の情報を探さない |

## 略語

| 略語 | 元の用語 |
|---|---|
| LCOV | 網羅率の記録の共通の形式 |
| SARIF | 静的解析の結果の交換の形式（Static Analysis Results Interchange Format） |
| qmd | Quarto で描画する Markdown のファイル（Quarto Markdown） |
