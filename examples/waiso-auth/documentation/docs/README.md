# charcount のドキュメント

このディレクトリーは、Docs の例の成果物のうち、qmd の形式で記載したドキュメントを有する。ファイルの名前は、成果物の記号を英小文字にした名前である。レビューごとに作成する記録は、`records/` に置く。各ファイルの版と成熟度は、ドキュメントの一覧 `docl.qmd` にある。

成果物の記号は、`docs/waiso-auth/documentation/process.md` の成果物の表の記号である。このパスは、WASo-JP のリポジトリーのルートからの相対パスである。

このファイルで使用する略語は、次のとおりである。

| 略語 | 元の用語 |
|---|---|
| qmd | Quarto で描画する Markdown のファイル（Quarto Markdown） |
| YAML | qmd のヘッダーに使用するデータの形式（YAML Ain't Markup Language） |
| HTML | ウェブページを記載する言語（HyperText Markup Language） |
| ISO、IEC、IEEE | 国際標準化機構（International Organization for Standardization）、国際電気標準会議（International Electrotechnical Commission）、米国電気電子学会（Institute of Electrical and Electronics Engineers） |
| 15289 | 規格 ISO/IEC/IEEE 15289。ライフサイクルの情報項目の内容を規定する |

| ファイル | 記号 | 成果物 | 15289 の型 |
|---|---|---|---|
| `syrs.qmd` | SYRS | 要求仕様 | 仕様 |
| `sdp.qmd` | SDP | 開発の計画 | 計画 |
| `revp.qmd` | REVP | レビューの計画 | 計画 |
| `verp.qmd` | VERP | 検証の計画 | 計画 |
| `imp.qmd` | IMP | 情報管理の計画 | 計画 |
| `styp.qmd` | STYP | 書き方の方針 | 方針 |
| `impr.qmd` | IMPR | 情報管理の手順 | 手順 |
| `usrd.qmd` | USRD | 取扱説明書 | 記述 |
| `verr.qmd` | VERR | 検証の報告 | 報告 |
| `devr.qmd` | DEVR | ドキュメントの評価の報告 | 報告 |
| `docl.qmd` | DOCL | ドキュメントの一覧 | 記録 |
| `hdr.qmd` | HDR | 各ドキュメントのヘッダー | 記録 |
| `records/` | REVM、CHK | レビューの議事録と、テストの結果の記録（`records/README.md`） | 記録 |

15289 の型は、ISO/IEC/IEEE 15289 の情報項目の一般の型である。各 qmd は、YAML のヘッダーの欄 `type` に、この型を有する。

分野 0 は、全てのプロファイルに共通の規則の分野である。分野 0 の型の例は、「要求仕様」と「ドキュメント」である。要求仕様の `type` には、分野 0 の型「要求仕様」も記載した。この型を記載すると、要求の規則も要求仕様に適用される。

qmd は、Quarto で HTML に描画できる。リポジトリーのルートで、次のコマンドを実行する。

```
quarto render examples/waiso-auth/documentation/docs
```
