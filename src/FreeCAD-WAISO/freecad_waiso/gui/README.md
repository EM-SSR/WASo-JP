# gui

ワークベンチ WAISO のコマンドである。FreeCAD を GUI で起動したときだけ、InitGui.py が読む。

| 名前 | 中身 |
|---|---|
| commands.py | コマンドのクラスと登録。PMI のコマンドは、3D ビューで選んだ面と辺を参照にする |
| dialogs.py | コマンドが値を聞くダイアログ |

分け方：コマンドの手順（commands.py）と、Qt のダイアログ（dialogs.py）を分ける。

コマンドは、ドキュメントの取り消しの単位（トランザクション）を 1 個開く。次のときは、そのトランザクションを捨てる。

- ユーザーがダイアログを取り消した。
- コマンドが ValueError、KeyError、RuntimeError、OSError を投げた。このときは、誤りの文をダイアログで示す。
