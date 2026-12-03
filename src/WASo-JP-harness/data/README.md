# data：管理システムが読むデータ

| ファイル | 内容 | 読むモジュール |
|---|---|---|
| partition.tsv | ルールとエディター（W'、N、F）の割当て | rules.py |
| prohibited.tsv | 禁止の語と、用法で判定する語 | rules.py、strong.py |
| rarity.json | 語の珍しさのしきい値 | rarity.py |
| planted.jsonl | エディターのルールベースのカナリア。違反を 1 個含む段落、引用、ルール ID、ソース | canary.py |
| judge-canaries.tsv | ジャッジのルールベースのカナリア。明らかに誤った論法の反論の理由と、論法の種類 | canary.py |
| latin-names.tsv | 人間に向けた文で使ってよいラテン文字の名前 | chat.py |
