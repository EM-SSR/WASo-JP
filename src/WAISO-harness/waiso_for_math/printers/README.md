# printers

枝の系統ごとに、定理の形式の文 $\mathrm{stmt}_b(P, \lambda)$ を出力する（docs/waiso-auth/math/design-branches-printers.md）。\_\_init\_\_.py の stmt(系統, プロジェクト, 名前) が、系統の関数を呼び、空白を正規化する。

| モジュール | 系統と枝 | 名前 $\lambda$ | 外部のツール |
|---|---|---|---|
| lean.py | lean、lean4lean、nanoda | Lean の宣言の名前 | lake |
| rocq.py | geocoq、rocq-qe、rocq | Rocq の定数の修飾名 | Rocq Platform（adapters/rocq.py の build） |
| isabelle.py | isabelle | 理論の名前.定理の名前 | Isabelle（adapters/isabelle.py の Isabelle） |
| smt.py | z3、cvc5 | .smt2 のファイルの、プロジェクトからの相対パス | なし |
| sos.py | sos | 証明書のファイルの、プロジェクトからの相対パス | なし |

ツールがないか、文を出力できないとき、関数は MissingData を送る。math-theorems は、その行を statement-changed の z = 情報不足にする。

## 落とし穴

- Isabelle の build_log は、セッションの名前で最後のビルドの記録を読む。isabelle.py は名前を実行ごとに変える。
- SMT の文は、主張の否定を最後の (assert (not φ)) にしたファイルだけを受け付ける。z3 と cvc5 の枝は同じファイルを参照するので、文が同じになる。これは翻訳の共有で、リークの判定（REQ-11）の入力である。
