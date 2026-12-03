# FreeCAD を測定した結果を受けた、アドオンへの決定

## 範囲

このファイルは、ユーザーの決定 27〜29 を列挙する。決定 27〜29 は、FreeCAD で測定した結果を受けた、アドオンへの決定である。ほかの決定のファイルは、[../decisions.md](../decisions.md) の索引にある。

## 参照するドキュメント

| ドキュメント | 内容 |
|---|---|
| [../cad/formalization.md](../cad/formalization.md) | waiso-for-cad の定式化 |
| [../cad/addon.md](../cad/addon.md) | FreeCAD のアドオンの設計 |
| [../questions.md](../questions.md) | 質問 1〜15 と、略語の表 |

このファイルで使う略語のうち、決定の文が元の用語を示さないものは、次のとおりである。ほかの略語の元の用語は、questions.md の略語の表にある。

| 略語 | 元の用語 |
|---|---|
| OCCT | Open CASCADE Technology。3D の形状を扱うライブラリー |
| PMI | 製品と製造の情報（Product and Manufacturing Information）。寸法、公差、データムなど |
| STEP | 製品データの交換の規格 ISO 10303（Standard for the Exchange of Product model data） |
| AP242、AP214、AP209 | STEP の応用規格（Application Protocol）の 242、214、209 |

## 決定

2026-11-24 に、メインエージェントは FreeCAD 1.1.4（OCCT 7.8.1）を D:\Programs\FreeCAD に入れて、次のことを測定した。

- STEP の出力（Import.export）は、設定の hSTEP の Scheme が AP242DIS でも、FILE_SCHEMA を AP214（AUTOMOTIVE_DESIGN）にする。
- 出力した STEP には、意味を持つ PMI（DIMENSIONAL_SIZE、GEOMETRIC_TOLERANCE、DATUM）と、検証用のプロパティー（GVP。Geometric Validation Properties）の実体がない。FreeCAD には、PMI を作る機能がない。
- FEM（有限要素法）の出力のモジュール（Mod/Fem/feminout）は、AP209 を出力できない。CalculiX の入力のファイル（inp）と結果のファイル（frd）は、FEM のソルバーが書く。
- TechDraw は、FreeCADCmd ではテンプレートを読めない。

決定 27 と 28 を選択した理由は、この測定した結果である。決定 29 の理由は、決定の文の中にある。移す前の ../decisions.md には、比べた案は書かれていない。

| 項目 | 決定 |
|---|---|
| 27. PMI と AP242 と GVP を書くアドオン | PMI と AP242 と GVP を書く FreeCAD のアドオンを作る。アドオンは、PMI を FreeCAD のオブジェクトのプロパティーに持つ。アドオンは、PMI と GVP を、OCCT が持つ XCAF（Extended Common Application Framework）に書く。PMI は GD&T（寸法と幾何公差。Geometric Dimensioning and Tolerancing）として、GVP は検証用のプロパティーとして書く。アドオンは、PMI と GVP を書いた XCAF のデータを、AP242 で出力する。freecad-mcp からも呼べる形にする。成果物は D:\work の下に、ほかの端末にも入れられる形で置く。インストール先のファイルを直接編集しない |
| 28. メッシュと解析の結果の検査 | メッシュと解析の結果は、次のファイルで検査する。<br>・CalculiX の inp<br>・CalculiX の frd<br>・VTK（Visualization Toolkit）のファイル<br>この検査も、決定 27 のアドオンに統合する。決定 7 のうち、AP209 の検査は外す |
| 29. アドオンとハーネスの書き手 | アドオンは src/WAISO-harness の外に置き、ライターが書く。src/WAISO-harness に置くハーネスのコードは、メインエージェントが書く。理由は、WASo-JP harness のフック（society/hooks.py の PROTECTED）が、src/WAISO-harness へのサブエージェントの書き込みを拒むことである |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-28 | 最初の版。../decisions.md の決定 27〜29 の節を移した。決定の内容は変えていない。それまでの変更は、../decisions.md の変更の履歴にある |
| 2026-11-28 | レビューの指摘に従い、決定 28 の検査に使う 3 種類のファイルを箇条書にした。選択した案は変えていない |
