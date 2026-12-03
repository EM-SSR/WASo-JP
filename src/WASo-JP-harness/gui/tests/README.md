# gui/tests：管理 GUI の JavaScript の試験

Node.js の組み込みの試験の実行で、管理 GUI のモジュールを試す。document と window を使うモジュールは、jsdom で開いた index.html の上で試す。jsdom は npm のキャッシュに置き、プロジェクトのディレクトリーには置かない（npm-packages.txt、決定 74）。

言語のアダプターは、npm-packages.txt のパッケージの場所を NODE_PATH に入れて、試験を走らせる。リポジトリーのルートで、次のコマンドで走らせる。

```
set PYTHONPATH=src/WAISO-harness;src/WASo-JP-harness;src/WASo-organize-harness
py -3.12 -m waiso_for_software.adapters javascript src/WASo-JP-harness/gui src/WASo-JP-harness/build/sw/gui
```

| ファイル | 試験する内容 |
|---|---|
| window.mjs | 試験の環境。jsdom で index.html を開き、ブラウザーの大域の名前を置く。サーバーの代わりに fixtures/state.json を GET の応答として返し、POST を記録する。CDN の mermaid の代わりを、モジュールの読み込みのフックで置く |
| fixtures/state.json | 試験の Σ の状態。tests/gui_fixture.py が書き出す |
| machines.test.mjs | modules/machines.js の状態と辺。全ての辺の両端が状態の列か ⊥ であること、state-machine.md の全ての状態があること、定義の外の辺と状態 |
| model.test.mjs | modules/model.js の normalizeState と answerState |
| api.test.mjs | modules/api.js の request。403 の forbidden の印と、400 の理由 |
| app.test.mjs | app.js のペアリング、サーバープッシュの状態、タブ、古い状態の破棄、終了の許可、拒否の帯、エージェントの選択、状態機械と遷移の履歴、テキストのダイアログ |
| app-poll.test.mjs | app.js の G0 の試験の形（?mode=poll）、ペアリングの拒否、ほかのハーネスのビュー、ビューの更新の失敗 |
| views.test.mjs | メッセージ、タスク、指示、レビュー、停止と質問のダイアログの操作と、失敗の知らせ |
| context.test.mjs | コンテクストの編集、連結の順序の図のキーとドラッグ、部分の本文、版の読み込みと取消し |
| flow.test.mjs | エージェントの図、拡大と移動、全体図、表示の設定、描けない定義 |
| trial.test.mjs | 試験のビュー、SUS と TLX の質問紙、区間の測定 |
