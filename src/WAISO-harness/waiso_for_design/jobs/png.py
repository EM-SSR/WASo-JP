"""Pillow で、PNG の領域ごとに、背景の色（領域の内側に沿った幅 1 画素の縁の最頻値）と前景の色の有無を求める。

waiso_for_design/runner.py が、Pillow を入れた uv の環境で走らせる。waiso のパッケージを読み込まない。
入力は標準入力の JSON {"path": PNG のパス, "regions": [{"id", "box": [x, y, w, h], "fg": "#rrggbb"}]}、出力は標準出力の JSON。
"""
import json
import sys
from collections import Counter

from PIL import Image


def main():
    data = json.load(sys.stdin)
    image = Image.open(data["path"]).convert("RGBA")
    out = []
    for region in data["regions"]:
        x, y, w, h = region["box"]
        crop = image.crop((x, y, x + w, y + h))
        pixels = list(crop.getdata())
        border = [crop.getpixel((i, j)) for i in range(w) for j in range(h) if i in (0, w - 1) or j in (0, h - 1)]
        transparent = sum(p[3] != 255 for p in pixels)
        counts = Counter("#{:02x}{:02x}{:02x}".format(*p[:3]) for p in border)
        top = max(counts.values()) if counts else 0
        # 最頻値が複数あるときは、16 進の文字列で最小の値にする（checks.md「形式ごとの色の対」）
        background = min(c for c, k in counts.items() if k == top) if counts else None
        fg = region["fg"].lower()
        found = any("#{:02x}{:02x}{:02x}".format(*p[:3]) == fg for p in pixels)
        out.append({"id": region["id"], "background": background, "foreground_found": found, "transparent": transparent})
    json.dump(out, sys.stdout)


if __name__ == "__main__":
    main()
