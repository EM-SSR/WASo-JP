# 定式化に残った選択と、CAD の成果物の作り方への決定

## 範囲

このファイルは、ユーザーの決定 16〜26 を列挙する。決定 16〜26 は、決定 1〜15 の後で定式化が保持した 10 の選択と、CAD の成果物の作り方への決定である。ほかの決定のファイルは、[../decisions.md](../decisions.md) の索引にある。

## 参照するドキュメント

記号は、[../generalization.md](../generalization.md) による。略語の元の用語は、generalization.md と questions.md の略語の表にある。

| ドキュメント | 内容 |
|---|---|
| [../generalization.md](../generalization.md) | 要件の一般化。「記号と略語」の表 |
| [../questions.md](../questions.md) | 質問 1〜15 と、略語の表 |
| [../formalization/README.md](../formalization/README.md) | 分野によらない定式化 |
| [../cad/formalization.md](../cad/formalization.md) | waiso-for-cad の定式化 |

## 決定

2026-11-23 に、ユーザーは、定式化に残った選択と、CAD の成果物の作り方を決定した。移す前の ../decisions.md には、比べた案は書かれていない。選択した理由として書かれているのは、決定 19 と 26 のユーザーの言葉である。

| 項目 | 決定 |
|---|---|
| 16. 2D 図面の形式 | 次の 3 形式の全てで受け取る。<br>・PDF<br>・DXF<br>・AP242 の、表示の PMI と保存したビュー<br>DXF と AP242 からは注記を文字列で取り出し、$\psi_{\text{286}}$ と $\psi_{\text{2D=3D}}$ をプログラムで判定する。PDF の注記は LLM か人間が読む |
| 17. $\mathcal{S}'_{\text{CAD}}$ に追加する規格 | 次の規格と資料を追加する。<br>・製図の規格：ISO 128、129-1、5457、10209、7573、6433、16792<br>・STEP と形状の品質の規格：ISO 10303-21、10303-242、10303-59<br>・CAx-IF の推奨手順 |
| 18. NASA、FDA、NIST、CAx-IF、NAFEMS、日本計算工学会の $\pi(s)$ | これらの資料も $\pi(s) = \text{可}$ である |
| 19. 重大の印 $\mathrm{maj}(q)$ | 違反が成果物の意図した結果を損なう規則（17021-1 の 3.12）に、$\mathrm{maj}(q) = 1$ を付ける。ユーザーの言葉は「重大な誤りなら重大にすべき」である。規則の版 1 を書くライターが、規則ごとに理由と共に付ける。人間が、その印を承認する |
| 20. FreeCAD の検査の範囲 | Part CheckGeometry に、BOPAlgo_ArgumentAnalyzer の 9 モードを追加する |
| 21. メッシュの検査 | 節点と要素の数の一致に加えて、要素の品質（アスペクト比、ヤコビアンなど）を検査する。しきい値は、ブートストラップのフェーズで調査のライターが調査し、出典と共に規則の表に書く |
| 22. FDA 2023 の 9 段の手順とレビューの対応 | 手順 1〜3 を SRR までに、4〜6 を PDR までに、7〜9 を CDR までに完了する |
| 23. ツールを入れる場所 | ツールは D:\Programs の下に入れる（D:\Programs\FreeCAD、D:\Programs\SFA）。KiCad は D:\Programs\KiCAD にある。OCCT の Python 用ライブラリーは、uv の --with で追加する。この uv は、waso の MCP サーバーを起動する |
| 24. ディレクトリーと名前 | ソースは、src/WAISO-harness の下に、次の 4 個のパッケージとして置く。<br>・waiso<br>・waiso_auth<br>・waiso_for_pcb<br>・waiso_for_cad<br>ドキュメントのために、docs/waiso-auth の下に pcb/ と cad/ を置く。docs/waiso は、waiso（規格のデータ）のドキュメントとして残る。スキル waiso は、規格のデータのスキルとして残る |
| 25. NASA と FDA の和訳の範囲 | NASA-STD-7009B と、FDA の 2016 年と 2023 年のガイダンスは、全文を和訳する |
| 26. CAD の成果物の作り方 | CAD の成果物は FreeCAD で作る。ライターは freecad-mcp（github.com/neka-nat/freecad-mcp）で FreeCAD を操作する。STEP のファイルを直接編集しない。STEP は FreeCAD から出力し、検査に使う。ユーザーの言葉は「普通に FreeCAD とか CAD 越しにやるべき」である |

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-28 | 最初の版。../decisions.md の決定 16〜26 の節を移した。決定の内容は変えていない。それまでの変更は、../decisions.md の変更の履歴にある |
| 2026-11-28 | レビューの指摘に従い、決定 24 の 2 文で主語と述語の呼応を修正した。選択した案は変えていない |
