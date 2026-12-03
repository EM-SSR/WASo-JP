# neuralware：waiso-for-neuralware の設計の一覧

## 範囲

このディレクトリーには、ニューラルウェアを審査するプロファイル waiso-for-neuralware の設計を置く。次の事項は、[decisions.md](../decisions.md) の決定による。

- プロファイルの規格：決定 35
- Software のプロファイルの上に作成すること：決定 38
- AI の 3 工程の成果物を承認するレビュー：決定 40
- しきい値を成果物が記載すること：決定 42
- 大規模言語モデル（LLM）で LLM を評価するときの記録：決定 43
- ニューラルウェアの範囲：決定 47

次のものは、Software のプロファイルが規定する。このディレクトリーのファイルは、これらについて [software/](../software/README.md) を参照する。

- 言語のアダプター
- 重要度の分類
- ECSS（欧州宇宙標準化協力機構）のレビューの列

ソースは、決定 24 の置き方に合わせて、src/WAISO-harness/waiso_for_neuralware に置く（仮説）。このディレクトリーのファイルは、ソースの実装に合わせて記載する。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [decisions.md](../decisions.md) | 決定 35、38、40、42、43、47 |
| [profiles/generalization.md](../profiles/generalization.md) | 3 個のプロファイルを追加するときの一般化 |
| [software/](../software/README.md) | プロファイル waiso-for-software の設計 |
| [survey/](../survey/README.md) | 調査 neuralware-standards と neuralware-models |

## ファイル

| パス | 内容 |
|---|---|
| [formalization.md](formalization.md) | プロファイル Neuralware の式。次の節からなる。<br>・規格<br>・Software との関係<br>・成果物の形式と型<br>・検査<br>・工程と成果物 |
| [checks.md](checks.md) | 14 個の検査に共通する規定。次の事項を記載する。<br>・ツールと版（実装の runner.py の PINS と同じ）<br>・指摘の形と判定の値<br>・情報不足の行<br>・規則のパラメーター<br>・評価の記録の共通のキーと、型の決定の方法 |
| [artifact-checks.md](artifact-checks.md) | 成果物と記録の構造を確認する 5 個の検査。<br>・モデルの形式（nw-format）<br>・成果物の項目（nw-items）<br>・LLM を判定者にした評価の記録（nw-judge-swap、nw-judge-reference、nw-judge-consistency） |
| [metrics.md](metrics.md) | 評価されるモデルの性能を表す量を、評価の記録から計算する 9 個の検査。量は次のとおりである。<br>・分類の性能<br>・校正の誤差<br>・攻撃の成功率<br>・公平性<br>・量子化の誤差<br>・参照モデルに対する比<br>・破損への頑健性<br>・NeuroBench の量<br>・推論ごとのエネルギー |
| [process.md](process.md) | Neuralware の工程と成果物の表。Software の表の 25 行を引き継ぎ、Neuralware の 11 行を追加する。各レビューで成果物に求める成熟度を規定する |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-25 | 最初の版 |
| 2026-11-25 | checks.md の内容の説明を、修正した checks.md に合わせた |
