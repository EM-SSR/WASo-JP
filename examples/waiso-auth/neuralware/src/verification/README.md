# verification：Software のアダプターの出力

Software のアダプター（waiso_for_software.adapters）が、2026-11-25 に書いたファイルである。記録なので、書いた後に変えない。

| ファイル | 中身 | 成果物 |
|---|---|---|
| test.xml | 試験の結果（JUnit XML） | TSTR |
| coverage.info | 網羅率の記録（LCOV） | COV |
| lint.sarif | ruff の静的解析の結果（SARIF） | SAN |
| type.sarif | mypy の型の検査の結果（SARIF） | SAN |
| complexity.sarif | radon の循環的複雑度（SARIF） | SAN |
| mypy.jsonl、radon.json | SARIF に変える前の、mypy と radon の出力 | — |
| .coverage | coverage.py のデータ。test と coverage の段で共有する | — |

## 略語

| 略語 | 元の用語 |
|---|---|
| TSTR、COV、SAN | 成果物の記号。試験の報告、網羅率の検証の報告、静的解析の結果である |
| JUnit XML | 試験の結果の共通の形式 |
| LCOV | 網羅率の記録の共通の形式 |
| SARIF | 静的解析の結果の交換の形式（Static Analysis Results Interchange Format） |
