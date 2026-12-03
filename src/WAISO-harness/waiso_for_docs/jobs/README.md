# jobs — Docs の検査が走らせるスクリプト

管理システムのサーバーの Python には、外部のライブラリーがない。そこで、ここのスクリプトを、runner.py が別の環境で走らせる。スクリプトは waiso のパッケージを読み込まず、結果を標準出力の JSON で返す。

| ファイル | 走らせる環境 | 返す値 |
|---|---|---|
| blocks.py | uv の環境（markdown-it-py 4.3.0、mdit-py-plugins 0.7.0） | ブロックの列 |
| lid.py | uv の環境（fasttext-wheel 0.9.2）。モデルは lid.176.ftz（決定 68） | 行ごとの言語コード |
| nouns.mjs | Node.js。kuromoji 0.1.2 を npm のキャッシュから読む | 文ごとの、続く名詞の形態素の数の最大 |
