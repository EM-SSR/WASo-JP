# organize

Python のパッケージである。式は docs/organize/formalization.md、規則は docs/organize/rules.md に従う。

| モジュール | 仕事 |
|---|---|
| \_\_init\_\_.py | パスと、指摘の組 |
| \_\_main\_\_.py | 端末での検査（`python -m organize scan [ルート]`） |
| rules.py | rules.md の表を読む。エディターに渡す節を作る |
| scan.py | 強い規則の指摘の集合 $\hat V_Q(r)$ |
| tree.py | ディレクトリーとファイルの検査（D-1〜D-5、F-1） |
| lang_python.py、lang_js.py | コードの検査（F-2、C-1、C-2） |
| naming.py | 名前の検査（N-1〜N-3） |
| plan.py | 工程と成果物（P-1〜P-4）と、その状態機械 |
| plugin.py | 管理システムへのつなぎ。MCP のツール、API、フックの指摘、GUI のビュー |

しきい値を変えるときは、formalization.md の式と、tree.py、lang_*.py、naming.py の定数をそろえる。
