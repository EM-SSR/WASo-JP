"""colour-science で、DTCG の色を CIE XYZ（D65）と sRGB と CIELAB にし、色の対の CIEDE2000 を計算する。

waiso_for_design/runner.py が、colour-science を入れた uv の環境で走らせる。waiso のパッケージを読み込まない。
入力は標準入力の JSON {"colors": {名前: DTCG の色}, "pairs": [[名前, 名前], ...]}、出力は標準出力の JSON である。
CIELAB の白色点は D65 である（checks.md「color-difference」の仮説）。ΔE00 は k_L = k_C = k_H = 1 である。
"""
import json
import sys

import colour
import numpy as np

# DTCG の colorSpace → colour-science の色空間の名前。srgb-linear と xyz は、それぞれの変換を別に書く
RGB_SPACES = {"srgb": "sRGB", "display-p3": "Display P3", "a98-rgb": "Adobe RGB (1998)",
              "prophoto-rgb": "ProPhoto RGB", "rec2020": "ITU-R BT.2020"}
D65 = colour.CCS_ILLUMINANTS["CIE 1931 2 Degree Standard Observer"]["D65"]
D50 = colour.CCS_ILLUMINANTS["CIE 1931 2 Degree Standard Observer"]["D50"]


def to_xyz(c):
    space, v = c["colorSpace"], np.array(c["components"], dtype=float)
    if space in RGB_SPACES:
        return colour.RGB_to_XYZ(v, RGB_SPACES[space], apply_cctf_decoding=True)
    if space == "srgb-linear":
        return colour.RGB_to_XYZ(v, "sRGB", apply_cctf_decoding=False)
    if space == "xyz-d65":
        return v
    if space == "xyz-d50":
        return colour.chromatic_adaptation(v, colour.xy_to_XYZ(D50), colour.xy_to_XYZ(D65), method="Bradford")
    if space == "lab":
        # CSS と DTCG の lab は、白色点が D50 である
        return colour.chromatic_adaptation(colour.Lab_to_XYZ(v, D50), colour.xy_to_XYZ(D50), colour.xy_to_XYZ(D65),
                                           method="Bradford")
    if space == "oklab":
        return colour.Oklab_to_XYZ(v)
    if space in ("hsl", "hwb", "lch", "oklch"):
        return to_xyz({"colorSpace": {"hsl": "srgb", "hwb": "srgb", "lch": "lab", "oklch": "oklab"}[space],
                       "components": list(convert_polar(space, v))})
    raise ValueError(f"色空間 {space} を変換できない。")


def convert_polar(space, v):
    if space == "hsl":
        return colour.HSL_to_RGB(v / [360, 100, 100])
    if space == "hwb":
        h, w, b = v / [360, 100, 100]
        return colour.HSV_to_RGB([h, 1 - w / (1 - b) if b < 1 else 0, 1 - b])
    lightness, chroma, hue = v
    rad = np.radians(hue)
    return [lightness, chroma * np.cos(rad), chroma * np.sin(rad)]


def main():
    data = json.load(sys.stdin)
    xyz = {name: to_xyz(c) for name, c in data["colors"].items()}
    lab = {name: colour.XYZ_to_Lab(v, D65) for name, v in xyz.items()}
    out = {"Y": {n: float(v[1]) for n, v in xyz.items()},
           "srgb": {n: [float(x) for x in colour.XYZ_to_RGB(v, "sRGB", apply_cctf_encoding=True)] for n, v in xyz.items()},
           "de00": [float(colour.delta_E(lab[a], lab[b], method="CIE 2000")) for a, b in data.get("pairs", [])]}
    json.dump(out, sys.stdout)


if __name__ == "__main__":
    main()
