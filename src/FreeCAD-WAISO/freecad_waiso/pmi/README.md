# pmi

PMI $p$、保存したビュー $w$、GVP $G(M)$ を、FreeCAD のオブジェクトに持つ（[addon.md](../../../../docs/waiso-auth/cad/addon.md)「PMI と GVP のプロパティー」）。

| 名前 | 中身 |
|---|---|
| vocabulary.py | プロパティーが取る値の一覧と、部分形状の名前の分け方。FreeCAD を import しない |
| feature.py | PMI と保存したビューの FeaturePython のプロキシーと、プロパティーの定義 |
| create.py | PMI と保存したビューを、ドキュメントに足す関数 |
| gvp.py | 立体の体積、表面積、重心を計算し、立体のプロパティーに書く |

分け方：オブジェクトの型の定義（feature.py）と、オブジェクトを作る手順（create.py）を分ける。.FCStd を開くとき、FreeCAD はプロキシーを作り直す。作り直すときは、feature.py のモジュールのパスとクラスの名前を使う。そのため、feature.py の名前は変えない。

PMI のオブジェクトは App::FeaturePython である。$p = (\tau(p), g(p), v(p), a(p))$ の各項は、次のプロパティーに当たる。

| 項 | プロパティー |
|---|---|
| $\tau(p)$ | PmiType |
| $g(p)$ | References。位置の寸法では SecondReferences も |
| $v(p)$ | 型ごとのプロパティー（寸法、幾何公差、データム） |
| $a(p)$ | AnnotationOrigin、AnnotationNormal、AnnotationXDirection、TextPosition |
