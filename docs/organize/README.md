# organize

プロジェクトの構造化のハーネス WASo-organize-harness の設計である。WASo-JP harness と管理システムを共有し、プロジェクトの構造（工程、成果物、ディレクトリー、ファイル、コメント、識別子）を規則で検査する。

| ファイル | 内容 |
|---|---|
| [formalization.md](formalization.md) | 記号、テストの式、工程の状態機械、管理システムとのつなぎ方 |
| [rules.md](rules.md) | 規則の本体。ID、規則、判定に参照する範囲 |
| [rationale.md](rationale.md) | 規則ごとの理由と出典 |

## 決定された点（2026-11-19）

| 質問 | 決定 |
|---|---|
| 工程のモデル | ECSS-E-ST-40C のレビュー（SRR、PDR、CDR、QR、AR、ORR）と付属書 Q の成果物 |
| 管理 GUI の配色 | WASo 独自。白、黒、灰色を基本にし、判断が必要である状態と誤りに色を付ける |
| グラフの描画 | mermaid のまま。GUI の側で、畳む、まとめる、選択したエージェントの周りに絞る、拡大と縮小と移動、表示するノードの最大値を追加する |

規則の出典は docs/sources にある。調査した経過は、リポジトリーの外の tmp_work/project-organize-research にある。
