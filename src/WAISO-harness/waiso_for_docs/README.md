# waiso_for_docs — ドキュメントのプロファイル

ドキュメントのプロファイル $\Pi_{\text{Docs}}$ の実装である。設計は [docs/waiso-auth/documentation/design.md](../../../docs/waiso-auth/documentation/design.md) に、検査の式は [checks.md](../../../docs/waiso-auth/documentation/checks.md) にある。Docs は、プロファイルの依存の木の根である（決定 53）。

| パス | 役割 |
|---|---|
| \_\_init\_\_.py | 分野の名前 DOMAIN、型の集合 TYPES、工程の表のパス、工程のモデルの名前 |
| blocks.py | ブロックの列と見出しの木。jobs/blocks.py の結果を、ファイルの SHA-256 ごとに使い回す |
| prose.py | 地の文と、文、段落、行への分け方 |
| items.py | 必須の項目 $R(y)$ と、$\mathrm{miss}(\delta)$。MG の検査も使う |
| deliv.py | 成果物の条件 $\mathrm{deliv}(\delta)$ |
| runner.py | jobs/ のスクリプトの版と、走らせる関数 |
| plugin.py | 管理システムへの接続。工程の表の登録と、API の deliv |
| jobs/ | 外部のライブラリーを使うスクリプト。一覧は jobs/README.md |
| checks/ | 10 個の検査。一覧は checks/README.md |

試験は、src/WAISO-harness/tests/test_docs.py にある。
