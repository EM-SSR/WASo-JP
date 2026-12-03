# jobs — Math の検査が走らせるスクリプト

| ファイル | 走らせる環境 | 返す値 |
|---|---|---|
| uncertainty.py | uv の環境（SymPy 1.14.0） | 行ごとの合成標準不確かさ $\hat u_c$ |
| recompute.py | uv の環境（mpmath 1.3.0） | 行ごとの真の値 $f_c$ と $u_F(f_c)$。式は、構文の木をたどって数、名前、演算、mpmath の関数だけを評価する |
| mathml.py | uv の環境（lxml 6.2.0） | 整形式か、根の名前空間、RelaxNG のスキーマの判定、merror の数 |
