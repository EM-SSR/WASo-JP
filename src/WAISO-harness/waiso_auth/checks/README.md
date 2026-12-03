# checks

検査の登録と、分野によらない検査 $K_0$ である。各検査は `(対象のファイル, パラメーター)` を受け取り、指摘の列を返す。規則の表（docs/waiso/rules/）の「検査」の列が、登録した名前を指す。プロファイルは `register()` で検査を足す。名前が重なると、登録は失敗する。

| 名前 | モジュール | 対象 | パラメーター |
|---|---|---|---|
| titleblock | document.py | qmd のドキュメント | fields：ISO 7200 のデータフィールドの名前 |
| doctype | document.py | qmd のドキュメント | types：ISO 29845 のドキュメントの種類 |
| requirement | requirement.py | 要求仕様の qmd | id_pattern、endings（要求の文末の形）、weak_words |

パラメーターの `kinds` は、どの検査にも使える。指摘の `kind` が `kinds` にある指摘だけを、その規則の指摘にする。一つの検査を複数の規則が使うとき、規則ごとに受け持つ種類を分け、同じ指摘が二重に出るのを防ぐ。

| 検査 | kind |
|---|---|
| requirement | id、duplicate、ending、candidate |
| titleblock | missing、field |
| doctype | type |
