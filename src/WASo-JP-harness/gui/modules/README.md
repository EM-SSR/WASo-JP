# modules

管理 GUI のビューと部品である。ビューは `createXxx(root, ctx)` で作り、`update(state)` を持つオブジェクトを返す。ctx は app.js が渡す共通の操作（api、notify、selectAgent など）である。

| ファイル | 中身 |
|---|---|
| api.js | サーバーの API |
| dom.js | DOM を組み立てる関数 |
| model.js | 状態の名前と、/api/state を読む純粋な関数 |
| summary.js | 上の帯 |
| graph.js | エージェントの木から、表示する範囲と mermaid の定義を作る純粋な関数 |
| flow.js | グラフのビュー。graph.js の定義を mermaid で描き、ノードの操作を受ける |
| panzoom.js | 図の拡大、縮小、移動。ホイール、タッチパッド、ドラッグ、ピンチ、キーを受ける |
| minimap.js | グラフの全体図と、いま見ている範囲の枠 |
| agents.js | 選んだエージェントの詳細と一覧 |
| context.js | コンテクストの表示と編集 |
| contextmap.js | コンテクストの図。連結の式、部分の帯、保存済みと編集中の順序の比較 |
| contextlayout.js | コンテクストの図に使う純粋な関数（部分の位置、受け付ける順序の数、入れ替わった対の数、並べ替え） |
| messages.js | メッセージの一覧と、確認待ちの判断 |
| tasks.js | タスク |
| reviews.js | 終わっていないレビューと、確認待ちの承認か取下げ（1 件ずつか、まとめて） |
| instructions.js | メインエージェントへの指示 |
| stats.js | 統計のビュー。GET /api/stats の、カナリアへの気付き、反論の判定、生成的カナリア、メッセージ、レビュー、エージェントの表 |
| machines.js | 状態機械の状態の列と、定義した遷移の辺。純粋な定数と関数（gui/tests/machines.test.mjs） |
| statemachine.js | 状態機械のビュー。状態ごとの対象の数、辺ごとの遷移の数、定義の外の状態と辺、状態の対象の表 |
| history.js | 遷移の履歴のビュー。GET /api/history を絞り込みの条件で表にする |
| operations.js | エージェントの停止（確認のダイアログ）と、根拠の説明の要求のダイアログ。質問の一覧と回答の状態 |
| versions.js | コンテクストの版の一覧と、変更の取消し |

graph.js、model.js、contextlayout.js は DOM を使わないので、node で確かめられる。
