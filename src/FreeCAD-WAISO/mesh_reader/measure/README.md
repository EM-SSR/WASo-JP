# measure の説明書

## 範囲

measure は、mesh_reader のうち、VTK（Visualization Toolkit）9.7.2 と NumPy 2.5.4 を持つ uv の環境で動く部分である。このファイルの ccx は CalculiX CrunchiX、MAPDL は Ansys Mechanical APDL（APDL は Ansys Parametric Design Language）である。measure は、交換のファイルか VTK のファイルを読み、次のものを JSON（JavaScript Object Notation）で書く。

- 節点の数と要素の数
- 結果の欄ごとに、値を持つ節点の数
- 要素の品質の測度 $O(\delta)$

結果の JSON の形と、族ごとの測度は、[../README.md](../README.md) にある。

## 使い方

mesh_reader/runner.py が、uv の環境で次のコマンドを実行する。

```
python -m mesh_reader.measure <交換のファイル.json か、vtk か vtu のファイル>
```

## ファイルの一覧

| 名前 | 中身 |
|---|---|
| `__main__.py` | 最初に動くモジュール。測度を要素の種類ごとに集め、最小と最大を JSON に書く |
| kinds.py | 要素の種類 $\kappa$ の表。VTK の型、節点の順の並べ替え、Verdict の測度、ccx の積分点、MAPDL の標本の点 |
| mesh.py | 交換のファイルか VTK のファイルを読み、節点の座標の配列と、要素ごとの節点の添え字の配列を作る |
| verdict.py | vtkMeshQuality で Verdict の測度を計算する |
| jacobian.py | VTK の形状関数の微分から、J、j_min、MAPDL のヤコビアン比を計算する |
| faces.py | MAPDL の形の検査が使う、要素の面と断面の多角形 |
| mapdl.py | MAPDL のアスペクト比、平行の偏り、最大の角、反りの係数 |

## 分け方

測度の出典ごとに、ファイルを分ける。Verdict の測度は verdict.py に、MAPDL の測度は mapdl.py と jacobian.py に置く。j_min は、MAPDL のヤコビアン比と同じく J から作るので、jacobian.py に置く。Verdict の測度の計算と MAPDL の測度の計算は、どちらも、読み込み（mesh.py）と要素の種類の表（kinds.py）を使う。

要素ごとの計算は、NumPy の配列で、要素の種類ごとにまとめて行う。Verdict の測度は、vtkMeshQuality が C++ で計算する。

## 参照するドキュメント

- [../README.md](../README.md)：mesh_reader の説明書。族ごとの測度と、MAPDL の本文から決まらない点の扱い
- [docs/waiso-auth/cad/addon.md](../../../../docs/waiso-auth/cad/addon.md)：$O(\delta)$ の式

## 変更の履歴

| 日付 | 変更 |
|---|---|
| 2026-11-24 | 初版 |
