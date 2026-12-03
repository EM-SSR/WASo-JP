# KiCad 9 のファイル

このディレクトリーには、LED の表示灯の KiCad 9 のファイルを置いている。どのファイルも、../circuit/ の Python が作る。手で直さない。

このファイルで使う略語は、次のとおりである。

| 略語 | 元の用語 |
|---|---|
| LED | 発光ダイオード（Light Emitting Diode） |
| SCH、PCB | 成果物の記号。回路図と、基板の設計データを指す（docs/waiso-auth/pcb/process.md の成果物の表） |

このディレクトリーのファイルは、次のとおりである。

| ファイル | 中身 | 作る Python |
|---|---|---|
| led-indicator.kicad_sch | 成果物 SCH の回路図（版 B） | ../circuit/led_indicator.py |
| led-indicator.net | 成果物 SCH のネットリスト（版 B） | ../circuit/led_indicator.py |
| led-indicator.kicad_pcb | 成果物 PCB の基板の設計データ（版 B） | ../circuit/led_indicator_pcb.py |
| led-indicator.kicad_pro | KiCad のプロジェクトの設定。ネットクラス（Default、PWR15、PWR30、PWR50）と、ネットの割当て（+5V を PWR15） | ../circuit/led_indicator_pcb.py |
