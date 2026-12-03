# 有限和の公式の例のドキュメント

このディレクトリーには、有限和の公式の例の成果物のうち、qmd で記載したドキュメントを置く。ファイルの名前は、成果物の記号を英小文字にした名前である。記録の型の成果物のうち、THM と SAN は records/ に置く。各ファイルの版と成熟度は、docl.qmd にある。

このファイルで使用する略語は、次のとおりである。

| 略語 | 元の用語 |
|---|---|
| qmd | Quarto で描画する Markdown のファイル（Quarto Markdown） |
| HTML | Web ページを記述する言語（HyperText Markup Language） |
| 成果物の記号 | docs/waiso-auth/math/process.md と docs/waiso-auth/software/process.md の成果物の表で決定した記号。各記号が指す成果物は、次の表のとおりである |

このディレクトリーのファイルは、次のとおりである。

| ファイル | 成果物の記号 | 成果物 |
|---|---|---|
| syrs.qmd | SYRS | 要求仕様 |
| sdp.qmd | SDP | 開発の計画 |
| revp.qmd | REVP | レビューの計画 |
| verp.qmd | VERP | 検証の計画 |
| verr.qmd | VERR | 検証の報告 |
| docl.qmd | DOCL | ドキュメントの一覧 |
| hdr.qmd | HDR | 各ドキュメントのヘッダー |
| frm.qmd | FRM | 定式化のドキュメント |
| sym.qmd | SYM | 記号表 |
| usrd.qmd | USRD | 取扱説明書 |
| records/thm.qmd | THM | 定理と証明の対応の記録 |
| records/san-cdr.qmd | SAN | 静的解析、型の検査、複雑度、証明の結果 |

qmd は、Quarto で HTML に描画できる。例えば、定式化のドキュメントを描画するときは、リポジトリーのルートで次のコマンドを実行する。Quarto は、qmd と同じディレクトリーに frm.html を出力する。

```
quarto render examples/waiso-auth/math/docs/frm.qmd --to html
```
