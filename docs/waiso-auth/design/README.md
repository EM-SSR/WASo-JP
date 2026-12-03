# design：waiso-for-design の設計の一覧

## 範囲

このディレクトリーには、デザインを審査し、提供するプロファイル waiso-for-design の設計を置く。[decisions.md](../decisions.md) の決定 24 の置き方に従い、このディレクトリーを docs/waiso-auth の下に置く。pcb/ と cad/ も、同じ場所にある。このファイルは、このディレクトリーのファイルの一覧である。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [decisions.md](../decisions.md) | ユーザーの決定。Design のプロファイルに関わる決定は、33、36、37、39、41、42、44 である |
| [profiles/generalization.md](../profiles/generalization.md) | 3 個のプロファイルを追加するときの一般化 |
| [design-standards](../survey/design-standards.md) | デザインの規格の調査 |

## ファイル

| パス | 内容 |
|---|---|
| [formalization.md](formalization.md) | プロファイル Design の式。次の節からなる。<br>・規格<br>・成果物の形式<br>・検査の一覧<br>・判定者<br>・提供の流れ<br>・工程と成果物 |
| [checks.md](checks.md) | 8 個の検査の式と、検査が使用するツールの版。検査ごとに、次のことを記載する。<br>・入力の形式と、取り出す値<br>・式<br>・しきい値と出典<br>・指摘の形 |
| [checks-findings.md](checks-findings.md) | checks.md の節「指摘の形と判定の値」を分割したもの |
| [headers.md](headers.md) | 検査が参照する評価の報告書と検査の結果の記録の YAML の欄 |
| [process.md](process.md) | Design の工程と成果物の表。各レビューで成果物に求める成熟度を規定する。各レビューで完了する ISO 9241-210 の活動も規定する |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-24 | 最初の版 |
| 2026-11-25 | headers.md を追加した |
| 2026-11-30 | checks.md の節を分割した checks-findings.md の行を追加した |
