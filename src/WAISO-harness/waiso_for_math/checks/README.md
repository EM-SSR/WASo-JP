# checks — Math の 8 個の検査

検査は (ファイル, パラメーター) を受け取り、waiso_auth.checks.finding の形の行に value を加えた列を返す。一部の値を計算できないときは、その kind の行を判定の値 z を情報不足にして返す。\_\_init\_\_.py が、検査と型と拡張子の規則を waiso_auth に登録する。

| ファイル | 検査 |
|---|---|
| symbols.py | math-symbols、math-log |
| numbers.py | math-uncertainty、math-recompute |
| formal.py | math-z、math-ebnf、math-mathml |
| theorems.py | math-theorems |

設計の 8 本のファイルを、入力の種類ごとの 4 本にまとめた。
