# 回路と基板を作る Python

このディレクトリーには、LED の表示灯の回路図、ネットリスト、基板の設計データを作る Python を置いている。作ったファイルは、../kicad/ に置く。

このファイルで使う略語は、次のとおりである。

| 略語 | 元の用語 |
|---|---|
| LED | 発光ダイオード（Light Emitting Diode） |
| SCH、PCB | 成果物の記号。回路図と、基板の設計データを指す（docs/waiso-auth/pcb/process.md の成果物の表） |

このディレクトリーのファイルは、次のとおりである。

| ファイル | 中身 | 動かす Python |
|---|---|---|
| led_indicator.py | 成果物 SCH の回路（版 B）。SKiDL 3.0.0 で回路を書き、回路図（led-indicator.kicad_sch）とネットリスト（led-indicator.net）を作る。表題欄の値を書き、電源の印を部品表の書き出しから除く | Python 3.12 と SKiDL 3.0.0 |
| led_indicator_pcb.py | 成果物 PCB の基板の設計データ（版 B）。ネットリストのネットをパッドに付け、外形、文字、配線、ネットクラス、表題欄を置く（led-indicator.kicad_pcb、led-indicator.kicad_pro） | KiCad 9 に入っている Python（pcbnew） |

led_indicator.py を先に動かす。led_indicator_pcb.py は、led_indicator.py が作ったネットリストと回路図を読む。手順は、../README.md の「使う手順」にある。
