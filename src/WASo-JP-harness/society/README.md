# society：管理システムのサーバーのモジュール

| モジュール | 仕事 |
|---|---|
| __init__.py | パスの定数（HARNESS、REPO、DATA）とホスト |
| __main__.py | `python -m society serve` と `python -m society mcp`（MCP の中継） |
| instance.py | 1 個の起動の、状態のディレクトリーとポート。呼ぶたびに環境変数とファイルから読む。ほかのリポジトリーのサーバーとポートが重なったら、空いたポートを選ぶ |
| launch.py | サーバーへの接続と起動。GET /api/identity で、同じリポジトリーのサーバーかを確かめる |
| store.py | 状態 Σ の SQLite の接続、読み書き、書き込みの回数 ν、遷移の記録の e と actor（`cause`） |
| schema.py | Σ の表、遷移の記録のトリガー、統計のビュー（stats_*）の定義 |
| history.py | 遷移の記録 H と events の読み出し（GET /api/history） |
| push.py | GET /api/events のサーバープッシュ（Server-Sent Events） |
| operations.py | 人間の操作：エージェントの停止と、根拠の説明の要求 |
| routes.py | 人間の POST の API のうち、3 個の操作と試験の振り分け |
| guard.py | 形 A：停止したエージェントと、管理システムに達する経路を含むツールの呼出しの拒否 |
| human_api.py | 形 B：人間だけが実行できる操作の API の認可（ペアリングと人間の鍵） |
| trials.py | 管理 GUI の試験：試験の Σ、課題、得点、合否、前の版との比較 |
| tools.py | MCP のツール |
| hooks.py | フックのイベントの処理 |
| censor.py | 検閲とレビューの回、反論と判定 |
| canary.py | エディターとジャッジのカナリア。ルールベースと生成的の 2 種類のソース |
| compose.py | コンテクスト $C_a$ の組立て、各部分の位置と長さ、版の記録と変更の取消し |
| rules.py | エディターごとのルールの本文 |
| strong.py、rarity.py | 強いルールの検査と、KenLM による語の珍しさ |
| chat.py | 人間に向けた文の校閲と、メインエージェントのチャットの監視 |
| media.py | 画像、音声、動画の対象を、エディターとジャッジが確かめられる形にする |
| flow.py | mermaid の図とテキストの状態 |
| plugins.py | 同じ管理システムを使うハーネスの読込み |
| server.py | HTTP サーバー（/mcp、/hook、/api、管理 GUI） |

カナリアの式は docs/society/canary.md に、フェーズ 4 の設計は docs/society/design.md に、全体の式は docs/society/formalization.md にある。
