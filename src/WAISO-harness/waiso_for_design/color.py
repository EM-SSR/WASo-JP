"""WCAG 2.2 の相対輝度とコントラスト比（design/checks.md「contrast」）。sRGB の色だけをハーネスの Python で計算する。

ほかの色空間の色は、jobs/colors.py が colour-science で CIE XYZ（D65）の Y と sRGB の値に変換する。
"""


def linear(c):
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def luminance(rgb):
    """L = 0.2126 R + 0.7152 G + 0.0722 B。rgb は 0〜1 の sRGB の成分である。"""
    r, g, b = (linear(c) for c in rgb)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def ratio(l_fg, l_bg):
    """κ(f, b)。丸めない。"""
    hi, lo = max(l_fg, l_bg), min(l_fg, l_bg)
    return (hi + 0.05) / (lo + 0.05)


def composite(fg, alpha, bg):
    """不透明度 α の前景を、不透明な背景に重ねた sRGB の色 f' = α f + (1 − α) b（axe-core と同じ計算）。"""
    return [alpha * f + (1 - alpha) * b for f, b in zip(fg, bg)]


def hex_rgb(text):
    """'#rrggbb' を 0〜1 の成分にする。"""
    text = text.lstrip("#")
    return [int(text[i:i + 2], 16) / 255 for i in (0, 2, 4)]


# 用途 u → 規則ごとのしきい値は、規則のパラメーター thresholds に持つ（例：{"text": 4.5, "large-text": 3}）
USES = ("text", "large-text", "non-text")
