# waiso

規格のデータの Python のパッケージである。依存の木の根で、ほかのパッケージを読み込まない。

| モジュール | 仕事 |
|---|---|
| \_\_init\_\_.py | パス |
| standards.py | 規格の一覧 $\mathcal{S}$（data/standards.tsv）と、規格ごとの無料の原文 |
| rules.py | 規則の表 $Q^{\circ}$（docs/waiso/rules/*.md）の行。判定者、分野、重大、件数の 4 列がない表は、既定の値で読む。承認の状態は waiso_auth が持つ |
| plugin.py | 管理システムへのつなぎ。ツール waiso_standards と、「規格」のビュー |
