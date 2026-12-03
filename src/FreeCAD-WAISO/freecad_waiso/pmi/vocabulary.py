"""PMI のプロパティーが取る値の一覧。

このモジュールは FreeCAD を import しない。FreeCAD の外で動く xcaf_writer も、
同じ一覧を読む。
"""

PMI_TYPES = ("dimension", "geometric_tolerance", "datum")

# addon.md の「寸法の種類」の 4 個。
DIMENSION_KINDS = ("length", "diameter", "radius", "angle")

# ISO 1101 の表 2 の幾何特性。並びは ISO 1101 の表の順である。
TOLERANCE_CHARACTERISTICS = (
    "straightness",
    "flatness",
    "roundness",
    "cylindricity",
    "line_profile",
    "surface_profile",
    "parallelism",
    "perpendicularity",
    "angularity",
    "position",
    "concentricity",
    "coaxiality",
    "symmetry",
    "circular_runout",
    "total_runout",
)

PROJECTION_TYPES = ("parallel", "central")

REFERENCE_ELEMENTS = ("Face", "Edge")

# 交換の形式の版。FreeCAD 側と xcaf_writer 側で、この値が同じことを確かめる。
PAYLOAD_VERSION = 1


def split_element_name(name):
    """FreeCAD の部分形状の名前 "Face3" を ("Face", 3) にする。番号は 1 から始まる。"""
    element = name.rstrip("0123456789")
    if element not in REFERENCE_ELEMENTS or element == name:
        raise ValueError(f"参照 {name} は、面（FaceN）か辺（EdgeN）でない。")
    return element, int(name[len(element):])
