# waiso_for_management — マネジメントのプロファイル

マネジメントのプロファイル $\Pi_{\text{MG}}$ の実装である。親は Docs である（決定 53）。設計は [docs/waiso-auth/management/design.md](../../../docs/waiso-auth/management/design.md) に、検査の式は [checks.md](../../../docs/waiso-auth/management/checks.md) と [rules.md](../../../docs/waiso-auth/management/rules.md) にある。

| パス | 役割 |
|---|---|
| \_\_init\_\_.py | 分野の名前、親の分野、13 個のレビューの列、型、工程の表のパス |
| plan.py | 計画 $\mathcal{P}$ のデータと、TPL と日程のファイルからの読み込み |
| cpm.py | 位相の順序、前進と後退の計算、総余裕、資源の使用量 |
| evm.py | 出来高の値と、EAC の式の評価 |
| jcl.py | コストと日程の同時信頼水準の標本の推定 |
| parameters.py | 成果物が書く計算の値と、その判定の値 |
| tailoring.py | テーラリングの表の値 $x(\delta, k)$ と、成熟度の表の計算し直し |
| tasks.py | タスクの 4 個の記録、TPL の読み込みと書き出し、作業中に移る条件 |
| runner.py | jobs/ のスクリプトの版と、走らせる関数 |
| plugin.py | 管理システムへの接続。ツール waiso_plan、API、管理 GUI のビュー |
| jobs/ | 日程のファイルを MPXJ で読むスクリプト。jobs/README.md |
| checks/ | 13 個の検査。一覧は checks/README.md |

試験は、src/WAISO-harness/tests/test_management.py にある。
