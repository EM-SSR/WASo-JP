# software：waiso-for-software の設計の一覧

## 範囲

このディレクトリーには、ソフトウェアを審査するプロファイル waiso-for-software の設計を置く。次の事項は、[decisions.md](../decisions.md) の決定による。

- プロファイルの規格：決定 34
- 重要度の分類の単位：決定 45
- 審査する言語：決定 46

waiso-for-neuralware は、このプロファイルの上に作成する（決定 38）。ソースは、決定 24 の置き方に合わせて、src/WAISO-harness/waiso_for_software に置く（仮説）。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [decisions.md](../decisions.md) | 決定 34、38、45、46 |
| [profiles/generalization.md](../profiles/generalization.md) | 3 個のプロファイルを追加するときの一般化 |
| [survey/](../survey/README.md) | 調査 software-standards と software-languages |

## ファイル

| パス | 内容 |
|---|---|
| [formalization.md](formalization.md) | プロファイル Software の式。次の節からなる。<br>・規格<br>・成果物の形式と型<br>・言語のアダプター<br>・検査<br>・重要度の分類<br>・工程と成果物 |
| [languages.md](languages.md) | 言語のアダプターの内容。次のものを記載する。<br>・5 個の言語（Python、C と C++、Rust、Haskell、Lean）のツール、版、ライセンス<br>・ツールの出力と、共通の形式への変換<br>・ツールがないときの判定の値<br>・Lean の証明の検査<br>・言語を追加するときに記載するもの |
| [languages-lean.md](languages-lean.md) | languages.md の節「Lean の証明の検査」を分割したもの。Lean の証明の検査の手順と判定 |
| [process.md](process.md) | Software の工程と成果物の表。各レビューで成果物に求める成熟度を規定する |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-24 | 最初の版 |
| 2026-11-30 | languages.md の節「Lean の証明の検査」を分割した languages-lean.md の行を追加した |
