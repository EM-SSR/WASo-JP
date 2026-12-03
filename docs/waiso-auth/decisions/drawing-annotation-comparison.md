# 2D 図面の注記の比べ方への決定

## 範囲

このファイルは、ユーザーの決定 31 と 32 を列挙する。決定 31 と 32 は、2D 図面の注記の比べ方への決定である。ほかの決定のファイルは、[../decisions.md](../decisions.md) の索引にある。

## 参照するドキュメント

記号は、[../cad/drawing.md](../cad/drawing.md) による。

| ドキュメント | 内容 |
|---|---|
| [../cad/drawing.md](../cad/drawing.md) | 2D 図面の検査の定式化 |
| [../questions.md](../questions.md) | 質問 1〜15 と、略語の表 |

このファイルで使う略語のうち、決定の文が元の用語を示さないものは、次のとおりである。ほかの略語の元の用語は、questions.md の略語の表にある。

| 略語 | 元の用語 |
|---|---|
| PMI | 製品と製造の情報（Product and Manufacturing Information）。寸法、公差、データムなど |
| CAx-IF | CAx Implementor Forum。STEP の実装者が、データの交換を試行し、推奨手順を出す団体 |
| AP242 | STEP の応用規格（Application Protocol）の 242 |
| DXF | Drawing Exchange Format。2D 図面の交換の形式 |
| qmd | Quarto の Markdown のファイル |
| YAML | YAML Ain't Markup Language。qmd の先頭の欄を書く形式 |

## 決定

2026-11-24 に、メインエージェントは、2D 図面の検査を作る前に、CAx-IF が出した PMI の推奨手順 4.1 を読んだ。8.4 節によると、AP242 の表示の PMI は、ポリラインかテセレーションの図形である。表 18 の名前は、表示の種類を表し、意味を運ばない。そのため、AP242 から注記を文字列で取り出す決定 16 の方法は、表示の図形からは使えない。また、DXF の $\psi_{\text{2D=3D}}$ には相手の 3D モデルが必要である。しかし、DXF のファイルは相手を指さない。

決定 31 と 32 を決定したきっかけは、この読んだ結果である。移す前の ../decisions.md には、比べた案と選択した理由は書かれていない。

| 項目 | 決定 |
|---|---|
| 31. AP242 の表示と意味の比べ方 | 次の 2 個の比べ方の両方を使う。<br>・表示の注記と意味の PMI を、DMIA（draughting_model_item_association）の結び付きと表 18 の型で比べる<br>・送り手が「equivalent unicode string」の検証用のプロパティーを書いたときは、その文字列も比べる<br>式は [cad/drawing.md](../cad/drawing.md) の「ψ_2D=3D（AP242）」にある |
| 32. DXF の相手の 3D モデル | qmd が、YAML の欄 drawings で、DXF と STEP の組を指す。組がないとき、規則の判定の値は情報不足になる |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-28 | 最初の版。../decisions.md の決定 31 と 32 の節を移した。決定の内容は変えていない。それまでの変更は、../decisions.md の変更の履歴にある |
| 2026-11-28 | レビューの指摘に従い、決定 32 の最初の文に主語「qmd」を書いた。決定 31、32 の前の段落で、決定 16 の方法の書き方を修正した。選択した案は変えていない |
