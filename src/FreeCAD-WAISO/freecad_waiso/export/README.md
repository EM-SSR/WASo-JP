# export

[addon.md](../../../../docs/waiso-auth/cad/addon.md)「AP242 の書き出し」の $W_{242}$ のうち、FreeCAD の中で動く部分である。

| 名前 | 中身 |
|---|---|
| step_export.py | 書き出しの最初の段。ユーザーが呼ぶ `export_ap242` と、FreeCAD の「エクスポート」が呼ぶ `export` を持つ |
| payload.py | $S(M)$ を BREP（境界表現。Boundary Representation）のファイルに、$P(M)$、$V(M)$、$G(M)$ を交換のファイル（JSON）に書く |
| runner.py | uv で、FreeCAD の外の Python と xcaf_writer を起動する |

分け方：書き出しの手順を次の 3 段に分け、1 段を 1 ファイルに置く。

1. 書き出しを始める（step_export.py）
2. 交換のファイルを書く（payload.py）
3. 外の Python を起動する（runner.py）

交換のファイルの形は payload.py が決め、xcaf_writer/payload.py が読む。形を変えるときは、pmi/vocabulary.py の PAYLOAD_VERSION を上げる。
