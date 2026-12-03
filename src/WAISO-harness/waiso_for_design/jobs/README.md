# jobs

検査が uv の環境で走らせるスクリプトである。どのスクリプトも waiso のパッケージを読み込まない。runner.py の PINS が、入れるライブラリーと版を決める。

| ファイル | ライブラリー | 入力と出力 | 中身 |
|---|---|---|---|
| colors.py | colour-science | 標準入力の JSON {colors, pairs} → {Y, srgb, de00} | DTCG の色を CIE XYZ（D65）、sRGB、CIELAB（D65）にし、色の対の CIEDE2000 を計算する |
| audio.py | soundfile、pyebur128 | WAV のパス → {channels, mask, seconds, lufs, tp} | 統合したラウドネスと、チャンネルごとの true-peak |
| png.py | Pillow | 標準入力の JSON {path, regions} → 領域ごとの {background, foreground_found, transparent} | 領域の縁の最頻値の色と、前景の色の画素の有無 |
| page.py | Playwright | 標準入力の JSON {path, kind, viewport, axe} → {axe, non_text, cut_before, cut_after} か {svg} | 画面の axe-core の結果、非テキストの対、文字の間隔を広げる前後の切れた要素。SVG の text と図形の前景と背景 |

page.py が集めるのは生の値だけである。コントラスト比としきい値の判定は checks/ が行う。
