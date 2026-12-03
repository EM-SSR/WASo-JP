# freecad_waiso

FreeCAD の中で動く部分である。FreeCAD は、Mod/FreeCAD-WAISO を sys.path に入れるので、`import freecad_waiso` で読める。

| 名前 | 中身 |
|---|---|
| api.py | ユーザーと freecad-mcp が呼ぶ関数 |
| pmi/ | PMI、保存したビュー、GVP のオブジェクトとプロパティー |
| export/ | AP242 の書き出し $W_{242}$ のうち、FreeCAD の中で動く部分 |
| gui/ | ワークベンチ WAISO のコマンド |

分け方：[addon.md](../../../docs/waiso-auth/cad/addon.md) の部分ごとに分ける。pmi/ は「PMI と GVP のプロパティー」に、export/ は「AP242 の書き出し」に当たる。gui/ は、FreeCAD を GUI で起動したときだけ読む。

この `__init__.py` と pmi/vocabulary.py は、FreeCAD を import しない。xcaf_writer が、FreeCAD の外から pmi/vocabulary.py を読むからである。
