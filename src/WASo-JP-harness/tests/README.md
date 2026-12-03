# tests — WASo-JP harness の試験

このディレクトリーには、society のモジュールの試験を置く。試験は、src/WASo-JP-harness で次のコマンドで走らせる。

```
py -3.12 -m unittest discover tests -v
```

| ファイル | 試験する内容 |
|---|---|
| test_chat.py | society/chat.py の、人間に向けた文の校閲と、メインエージェントのチャットの監視 |
| test_profiles.py | Docs、MG、Math を加えた後の読み込みの順序、ツールの名前、型から決める分野、ログの範囲、作業中に移る条件 |
| test_canary.py | society/canary.py の、全ての回のエディターのカナリア、提出の前のカナリアの除去、ジャッジのカナリアと判定のやり直し、生成的カナリアの採否、統計のビュー |
| test_instance.py | society/instance.py の、状態のディレクトリーとポートの読み方、空いたポートの選び方、ほかのリポジトリーのサーバーの見分け方 |
| sigma.py | 試験の Σ を作る `fresh()` と、試験のサーバーを起動する `serve()`。名前が test で始まらないので、試験として集めない |
| conftest.py | pytest のための設定。同じ管理システムのハーネスと、このディレクトリーを読み込みのパスに入れる |
| test_operations.py | 合格基準の条件 1：3 個の操作の事前条件、遷移、遷移の記録、dry_run |
| test_guard.py | 条件 2：形 A と集合 Ξ |
| test_human_api.py | 条件 3：形 B（人間の鍵、Origin、ペアリング） |
| test_reach.py | 条件 4：完全情報の可視化のデータの側 |
| test_trials.py | 条件 5 と 6：SUS と TLX の得点、合否、前の版との比較、課題の終わりの条件 |
| test_history.py | 遷移の記録のトリガー、書き込みの回数、GET /api/events |
| test_tools.py | society/tools.py の MCP のツール。フックが付ける呼び手、タスク、メッセージ、レビューと反論、待機、停止したエージェントの書き込みの拒否 |
| test_hooks.py | society/hooks.py のフックのイベント。サブエージェントの起動と結び付け、保護したファイル、強いルール、終了の制限、表示する報告 |
| test_server.py | society/server.py の HTTP の要求、静的なファイル、人間の操作の API、MCP と /hook の中継。society/launch.py のサーバーの起動と spawn.lock |
| test_censor.py | society/censor.py のレビューの回、続きの回の条件、カナリアの見逃しのやり直し、反論の置き換え、ログ、用語集と原文の選び方 |
| test_compose.py | society/compose.py のコンテクストの編集、版、取消し、版の検査 |
| test_flow.py | society/flow.py のエージェントの図と、メインエージェントに渡すテキスト |
| test_media.py | society/media.py の画像、SVG、音声、動画の扱い。ffmpeg と Chromium の呼び出しは置き換える |
| test_strong.py | society/strong.py の強いルール（lint の実行は置き換える）、society/rarity.py の珍しい語（KenLM のモデルは実物）、society/plugins.py のハーネスの読み込み |
| test_relay.py | hooks/ の中継のスクリプト（hook.py、user.py、ensure.py） |
| gui_fixture.py | 管理 GUI の試験が読む状態のデータ gui/tests/fixtures/state.json を、試験の Σ から書き出すスクリプト。`py -3.12 tests/gui_fixture.py` で作り直す。名前が test で始まらないので、試験として集めない |
