# 通知を設定する画面のドキュメント（docs）

このディレクトリーには、通知を設定する画面をデザインするときに書いた、Quarto Markdown（qmd）のドキュメントを置く。評価の報告書と検査の結果の記録は、このディレクトリーに置かず、examples/waiso-auth/design/ の直下に置いた。ハーネスの検査は、成果物のディレクトリーから親のディレクトリーへ順にたどり、この 2 種類の qmd を探すからである。

| ファイル | 成果物の記号 | 識別番号 | 中身 |
|---|---|---|---|
| ctx.qmd | CTX | NTF-SET-CTX | 利用の状況の記述 |
| urq.qmd | URQ、SYRS | NTF-SET-URQ | ユーザーの要求と要求仕様 |
| sdp.qmd | SDP | NTF-SET-SDP | 開発の計画 |
| revp.qmd | REVP | NTF-SET-REVP | レビューの計画 |
| verp.qmd | VERP | NTF-SET-VERP | 検証の計画 |
| verr.qmd | VERR | NTF-SET-VERR | 検証の報告 |
| usrd.qmd | USRD | NTF-SET-USRD | デザインの取扱説明書 |
| docl.qmd | DOCL | NTF-SET-DOCL | ドキュメントの一覧 |
| hdr.qmd | HDR | NTF-SET-HDR | 各ドキュメントのヘッダーの値 |

成果物の記号は、docs/waiso-auth/design/process.md の成果物の表で定めた記号である。このパスは、WASo-JP のリポジトリーのルートからの相対パスである。

## ヘッダーの欄 type

Design の検査は、欄 type の値から、成果物の型を決める。欄 type は、各 qmd の YAML のヘッダーにある。値は、「、」で区切った型の列である。

| ファイル | type |
|---|---|
| ctx.qmd | 利用の状況の記述、ドキュメント |
| urq.qmd | ユーザーの要求、要求仕様、ドキュメント |
| ほかの qmd | ドキュメント |

欄 type が「ドキュメント」を含む qmd には、document の規則（docs/waiso/rules/document-items.md）も当たる。

## 略語

| 略語 | 元の用語 |
|---|---|
| qmd | Quarto が読む Markdown のファイルの形式（Quarto Markdown） |
| YAML | qmd のヘッダーに使うデータの形式（YAML Ain't Markup Language） |
