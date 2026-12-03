# 製造のデータ（LED の表示灯）

2026-11-24 に、人間が依頼 4 を承認した後に、docs/fab.qmd の「書き出しの計画」の命令で書き出した製造のデータである。kicad-cli は KiCad 10.0.8 のものを使った。

| パス | 中身 |
|---|---|
| gerber/ | 銅、レジスト、メタルマスク、シルク印刷、外形の各層のガーバーと、ジョブのファイル。一覧は gerber/README.md にある |
| drill/ | ドリルのデータ（Excellon）と、ドリルの地図（Gerber X2）。一覧は drill/README.md にある |
| LED-IND-PCB-B.d356 | 電気試験のネットリスト（IPC-D-356） |
| LED-IND-PCB-B-pos.csv | 表面の部品の実装の座標 |
| LED-IND-PCB-B-bom.csv | 部品表 |
