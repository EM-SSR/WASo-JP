# 通知を設定する画面の音声（sounds）

このディレクトリーには、通知の音を置く。

| ファイル | 成果物の記号 | 識別番号 | 改訂の記号 | 中身 |
|---|---|---|---|---|
| notify.wav | SND | NTF-SET-SND | A | 通知の音。2 個の音を重ねたチャイム |

このファイルで使う略語は、次のとおりである。

| 略語 | 元の用語 |
|---|---|
| WAV | 音声のファイルの形式（Waveform Audio File Format） |
| PCM | パルス符号変調（Pulse Code Modulation） |
| LUFS | フルスケールを基準にしたラウドネスの単位（Loudness Units relative to Full Scale） |
| dBTP | true-peak のレベルの単位（decibels True Peak） |

## 音の形式と値

| 項目 | 値 |
|---|---|
| 形式 | WAV（リニア PCM、16 ビット） |
| 標本化の周波数 | 48 kHz |
| チャンネル | 1 個 |
| 長さ | 1.2 秒 |
| 統合したラウドネス | −23.00 LUFS |
| true-peak のレベル | −12.21 dBTP |

音は、880 Hz と 1,318.5 Hz の正弦波を、指数で減衰させて重ねた。1,318.5 Hz の音は、0.2 秒後に鳴り始める。音を作る手順は、[scripts/README.md](../scripts/README.md) にある。
