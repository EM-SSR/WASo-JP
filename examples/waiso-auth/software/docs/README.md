# unitconv のドキュメント

このディレクトリーには、パッケージ unitconv の成果物のうち、qmd で書くドキュメントを置いている。ファイルの名前は、成果物の記号を小文字にしたものである。記録の型の成果物のうち、TRC と SAN は records/ に置く。重要度の分類の記録（CRIT）の版は、一つ上の examples/waiso-auth/software/ に集める。理由は、../README.md の「ディレクトリーの中身」にある。各ファイルの版と成熟度は、docl.qmd にある。

このファイルで使う略語は、次のとおりである。

| 略語 | 元の用語 |
|---|---|
| qmd | Quarto で描画する Markdown のファイル（Quarto Markdown） |
| HTML | ウェブページを書く言語（HyperText Markup Language） |
| 成果物の記号 | docs/waiso-auth/software/process.md の成果物の表で定めた記号。各記号が指す成果物は、次の行のとおりである |
| SYRS | 要求仕様 |
| SDP | 開発の計画 |
| REVP | レビューの計画 |
| VERP | 検証の計画 |
| VERR | 検証の報告 |
| DOCL | ドキュメントの一覧 |
| HDR | 各ドキュメントのヘッダー |
| SRS | ソフトウェア要求仕様 |
| ICD | ソフトウェアのインターフェース管理ドキュメント |
| SDD | ソフトウェア設計ドキュメント |
| SVALP | 妥当性確認の計画 |
| TSTP | 単体と結合の試験計画 |
| SVS | 妥当性確認の仕様 |
| TSTR | 試験の報告 |
| COV | 網羅率の検証の報告 |
| USRD | 取扱説明書 |
| TRC | トレース行列 |
| SAN | 静的解析、型の検査、複雑度、証明の結果 |
| CRIT | 重要度の分類の記録 |

このディレクトリーのファイルは、次のとおりである。

| ファイル | 成果物 |
|---|---|
| syrs.qmd | SYRS：要求仕様 |
| sdp.qmd | SDP：開発の計画 |
| revp.qmd | REVP：レビューの計画 |
| verp.qmd | VERP：検証の計画 |
| verr.qmd | VERR：検証の報告 |
| docl.qmd | DOCL：ドキュメントの一覧 |
| hdr.qmd | HDR：各ドキュメントのヘッダー |
| srs.qmd | SRS：ソフトウェア要求仕様 |
| icd.qmd | ICD：ソフトウェアのインターフェース管理ドキュメント |
| sdd.qmd | SDD：ソフトウェア設計ドキュメント |
| svalp.qmd | SVALP：妥当性確認の計画 |
| tstp.qmd | TSTP：単体と結合の試験計画 |
| svs.qmd | SVS：妥当性確認の仕様 |
| tstr.qmd | TSTR：試験の報告 |
| cov.qmd | COV：網羅率の検証の報告 |
| usrd.qmd | USRD：取扱説明書 |
| records/ | レビューごとに作る記録（TRC と SAN） |

qmd は、Quarto で HTML に描画できる。リポジトリーのルートで、次のコマンドを実行する。

```
quarto render examples/waiso-auth/software/docs
```