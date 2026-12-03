# 言語のアダプターが書いたファイル

このディレクトリーには、WAISO-Auth が Python 用に持つ言語のアダプターが書いたファイルを置いている。アダプターを実行し直すと、アダプターは、このディレクトリーのファイルを書き直す。この README.md は書き直さない。実行の手順は、このファイルの「ファイルを作り直す手順」にある。

このファイルで使う略語は、次のとおりである。

| 略語 | 元の用語 |
|---|---|
| TSTR | 成果物の記号。試験の報告を指す（docs/waiso-auth/software/process.md の成果物の表） |
| COV | 成果物の記号。網羅率の検証の報告を指す（同上） |
| SAN | 成果物の記号。静的解析、型の検査、複雑度、証明の結果を指す（同上） |
| SHA-256 | ファイルの内容から 256 ビットの値を求める関数の名前（Secure Hash Algorithm 256-bit） |
| JUnit XML、LCOV、SARIF | 試験の結果、網羅率の記録、診断の記録の共通の形式。SARIF は、静的解析の結果を交換するための形式（Static Analysis Results Interchange Format）である（docs/waiso-auth/software/languages.md） |

このディレクトリーのファイルは、次のとおりである。

| ファイル | 中身 | 書いたツール |
|---|---|---|
| test.xml | 試験の結果（JUnit XML） | pytest 9.2.0 |
| coverage.info | 網羅率の記録（LCOV） | coverage 7.17.5 |
| lint.sarif | 静的解析の指摘（SARIF） | ruff 0.17.6 |
| type.sarif | 型の検査の指摘（SARIF）。mypy の出力をアダプターが変換した | mypy 2.4.1 |
| complexity.sarif | 関数ごとの循環的複雑度（SARIF）。radon の出力をアダプターが変換した | radon 6.0.1 |
| mypy.jsonl、radon.json | 変換する前の、mypy と radon の出力 | mypy、radon |
| .coverage | coverage が試験の実行中に記録したデータ。coverage.info の基になる | coverage |

## ファイルを作り直す手順

このディレクトリーのファイルを作り直すには、リポジトリーのルートで、次のコマンドを実行する。

```
set PYTHONPATH=src/WAISO-harness;src/WASo-JP-harness;src/WASo-organize-harness
py -3.12 -m waiso_for_software.adapters python examples/waiso-auth/software examples/waiso-auth/software/out
```

アダプターは、uv の一時的な環境でツールを動かす。この例では、uv が Python 3.14.6 を選んだ。

test.xml は、実行した時刻を持つ。そのため、作り直すと、試験の結果が同じでも、ファイルの内容と SHA-256 が変わる。成果物 TSTR の基になるファイルは、test.xml と、../tests/ の 2 個の試験のファイルである。そのため、承認した後で作り直すと、TSTR は「要更新」になる。

作り直した後は、`waiso_check` で審査し直す。試験の数や網羅率などの値が変わったときは、TSTR と COV の qmd を直す。SAN は記録なので、内容を変えず、新しい版の記録を別のファイルとして作る（docs/waiso/rules/document-items.md の規則 WD-17）。