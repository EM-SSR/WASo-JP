# csvsum の計画のドキュメントの一覧

このディレクトリーには、詳細設計レビューに提出する 11 個の qmd がある。各 qmd は、マネジメント（MG）の例の成果物のうち、Quarto の Markdown のファイル（qmd）で記載したドキュメントである。ファイルの名前は、成果物の記号の英小文字である。レビューの決定の記録は、記号 revd とレビューの略語 cdr をつないだ名前にした。

成果物の記号は、`docs/waiso-auth/management/process.md` の成果物の表の記号である。このパスは、WASo-JP のリポジトリーのルートからの相対パスである。

このファイルで使用する略語は、次のとおりである。

| 略語 | 元の用語 |
|---|---|
| MG | Management。マネジメントのプロファイル |
| qmd | Quarto で描画する Markdown のファイル |
| YAML | qmd のヘッダーに使用するデータの形式 |
| HTML | ウェブページを記述する言語 |
| 15289 | 規格 `ISO/IEC/IEEE 15289`。ライフサイクルの情報項目の内容を規定する |

| ファイル | 記号 | 成果物 | 15289 の型 | 成熟度 |
|---|---|---|---|---|
| `conops.qmd` | CONOPS | 運用構想書 | 記述 | Baseline |
| `semp.qmd` | SEMP | システムズエンジニアリングの管理の計画 | 計画 | Final |
| `pmp.qmd` | PMP | プロジェクトの管理の計画 | 計画 | Final |
| `pt.qmd` | PT | 製品の木 | 記述 | Updated |
| `wbs.qmd` | WBS | 作業分解構成 | 記述 | Final |
| `wpd.qmd` | WPD | 作業パッケージの記述 | 記述 | Final |
| `cer.qmd` | CER | コストの見積りの報告 | 報告 | Final |
| `rpol.qmd` | RPOL | リスク管理の方針 | 方針 | Final |
| `rmp.qmd` | RMP | リスク管理の計画 | 計画 | Final |
| `rar.qmd` | RAR | リスク評価の報告 | 報告 | Updated |
| `revd-cdr.qmd` | REVD | 詳細設計レビューの決定の記録 | 記録 | Baseline |

表の成熟度の列は、詳細設計レビューで求める成熟度である。

各 qmd は、YAML のヘッダーの欄 `type` に、MG の型と 15289 の型の両方を有する。例えば、`semp.qmd` の `type` は「SEMP、計画」である。

Quarto は、qmd を 1 個ずつ HTML に描画する。例えば、リポジトリーのルートで、次のコマンドを実行する。

```
quarto render examples/waiso-auth/management/docs/semp.qmd
```

2026-11-30 に、Quarto 1.11.9 で、11 個の qmd の全てを描画できることを確認した。
