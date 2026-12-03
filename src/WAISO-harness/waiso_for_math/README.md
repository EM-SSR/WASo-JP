# waiso_for_math：数学のプロファイル

数学のプロファイル $\Pi_{\text{Math}}$ の実装である。親は SW である（決定 54）。設計は [docs/waiso-auth/math/design.md](../../../docs/waiso-auth/math/design.md) に、検査の式は [checks.md](../../../docs/waiso-auth/math/checks.md) にある。

| パス | 役割 |
|---|---|
| \_\_init\_\_.py | 分野の名前、親の分野、型、評価の記録の共通のキー、工程の表のパス |
| formulas.py | qmd の数式の LaTeX と行の番号 |
| digits.py | 10 進の文字列の有効数字の桁数と、最後の数字の位 |
| grammar.py | ISO/IEC 14977 の EBNF を読む再帰下降のパーサーと、除外の依存のグラフ |
| branches.py | 定理と証明の対応の記録の行を、枝ごとの行（枝の種類、宣言の名前、プロジェクト、SARIF）として読む。既存の欄 lean の行は枝 lean の行にする（design-branches.md） |
| printers/ | 枝の系統（Lean、Rocq、Isabelle、SMT、SOS）ごとの、定理の形式の文の出力。printers/README.md |
| statements.py | 定理の形式の文、その SHA-256、人間の承認の書き込み。承認は、ラベルと枝の行に書き、画面で読んだ文の SHA-256 と照合する |
| runner.py | jobs/ のスクリプトの版と、外部のツール（LaTeXML、fuzz、RelaxNG のスキーマ）の呼出し |
| plugin.py | 管理システムへの接続。工程の表の登録（Software の表の 13 行を含む）、定理の文の API と管理 GUI のビュー |
| jobs/ | 外部のライブラリーを使うスクリプト。jobs/README.md |
| checks/ | 8 個の検査。一覧は checks/README.md |

試験は、src/WAISO-harness/tests/test_math.py と test_math_branches.py にある。枝ごとの文と承認の試験は、test_theorem_branches.py にある（入力は tests/fixtures/math/branches/）。
