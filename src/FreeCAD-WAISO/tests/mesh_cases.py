"""mesh_reader の試験の要素。要素 1 個の inp と、手で計算した測度の値を作る。

節点は、ccx の inp の順に並べる。2 次の要素の中間節点は、辺の中点に置く。
"""

import math

CCX_TYPES = {
    "tria3": "S3", "tria6": "S6", "quad4": "S4", "quad8": "S8", "tetra4": "C3D4", "tetra10": "C3D10",
    "hexa8": "C3D8", "hexa20": "C3D20", "penta6": "C3D6", "penta15": "C3D15",
}

# 2 次の要素の中間節点が結ぶ、角の節点の組（ccx の順）。
MIDSIDE_EDGES = {
    "tria6": ((0, 1), (1, 2), (2, 0)),
    "quad8": ((0, 1), (1, 2), (2, 3), (3, 0)),
    "tetra10": ((0, 1), (1, 2), (2, 0), (0, 3), (1, 3), (2, 3)),
    "hexa20": ((0, 1), (1, 2), (2, 3), (3, 0), (4, 5), (5, 6), (6, 7), (7, 4), (0, 4), (1, 5), (2, 6), (3, 7)),
    "penta15": ((0, 1), (1, 2), (2, 0), (3, 4), (4, 5), (5, 3), (0, 3), (1, 4), (2, 5)),
}

# ccx は、1 行に 16 個までの値を読む。
VALUES_PER_LINE = 16

REGULAR_TETRA = ((1, 1, 1), (-1, 1, -1), (1, -1, -1), (-1, -1, 1))
CUBE = ((0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0), (0, 0, 1), (1, 0, 1), (1, 1, 1), (0, 1, 1))
SQUARE = ((0, 0, 0), (1, 0, 0), (1, 1, 0), (0, 1, 0))
EQUILATERAL = ((0, 0, 0), (1, 0, 0), (0.5, math.sqrt(3) / 2, 0))
TRAPEZOID = ((0, 0, 0), (2, 0, 0), (1.5, 1, 0), (0.5, 1, 0))
PARALLELOGRAM = ((0, 0, 0), (2, 0, 0), (3, 1, 0), (1, 1, 0))
ARROWHEAD = ((0, 0, 0), (2, 0, 0), (0.5, 0.5, 0), (0, 2, 0))
RIGHT_TRIANGLE = ((0, 0, 0), (1, 0, 0), (0, 1, 0))
CORNER_TETRA = ((0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1))
WARP_HEIGHT = 0.2
WARPED = ((0, 0, 0), (1, 0, 0), (1, 1, WARP_HEIGHT), (0, 1, 0))


def with_midside(kind, corners):
    edges = MIDSIDE_EDGES.get(kind, ())
    middles = [tuple((corners[a][axis] + corners[b][axis]) / 2 for axis in range(3)) for a, b in edges]
    return list(corners) + middles


def extruded(polygon, height=1.0):
    """平面の多角形を Z の向きに押し出した立体の角の節点を返す。"""
    return list(polygon) + [(x, y, z + height) for x, y, z in polygon]


def inp_text(kind, nodes):
    lines = ["*NODE, NSET=Nall"]
    lines += [f"{number}, {x!r}, {y!r}, {z!r}" for number, (x, y, z) in enumerate(nodes, start=1)]
    lines.append(f"*ELEMENT, TYPE={CCX_TYPES[kind]}, ELSET=Eall")
    lines += data_lines(["1"] + [str(number) for number in range(1, len(nodes) + 1)])
    return "\n".join(lines) + "\n"


def data_lines(values):
    """値を 1 行に 16 個までに分ける。続く行がある行は、コンマで終える。"""
    chunks = [values[start:start + VALUES_PER_LINE] for start in range(0, len(values), VALUES_PER_LINE)]
    return [", ".join(chunk) + "," for chunk in chunks[:-1]] + [", ".join(chunks[-1])]


def ideal_cases():
    """理想の形の要素。期待する値は、理想の形での測度の値である。

    Verdict の値はマニュアルによる。MAPDL の値は、Theory Reference 12.1 節が理想の形に示す値である。
    """
    ideal = {"aspect_ratio": 1.0, "edge_ratio": 1.0, "scaled_jacobian": 1.0, "skew": 0.0, "equiangle_skew": 0.0,
             "mapdl_aspect_ratio": 1.0, "mapdl_jacobian_ratio": 1.0, "mapdl_parallel_deviation": 0.0}
    shapes = {"tria3": EQUILATERAL, "tria6": EQUILATERAL, "quad4": SQUARE, "quad8": SQUARE,
              "tetra4": REGULAR_TETRA, "tetra10": REGULAR_TETRA, "hexa8": CUBE, "hexa20": CUBE,
              "penta6": extruded(EQUILATERAL), "penta15": extruded(EQUILATERAL)}
    return {f"ideal_{kind}": (kind, with_midside(kind, shape), ideal) for kind, shape in shapes.items()}


def distorted_cases():
    """ゆがめた要素。期待する値は、mesh-quality.md「測度の式」の式から、このファイルで計算する。"""
    return {
        "right_triangle": ("tria3", RIGHT_TRIANGLE, right_triangle_values()),
        "corner_tetra": ("tetra4", CORNER_TETRA, corner_tetra_values()),
        "rectangle": ("quad4", ((0, 0, 0), (2, 0, 0), (2, 1, 0), (0, 1, 0)),
                      {"aspect_ratio": 2 * 6 / (4 * 2), "edge_ratio": 2.0, "mapdl_aspect_ratio": 2.0}),
        "parallelogram": ("quad4", PARALLELOGRAM,
                          {"skew": 1 / math.sqrt(2), "mapdl_maximum_corner_angle": 135.0,
                           "mapdl_parallel_deviation": 0.0, "mapdl_jacobian_ratio": 1.0}),
        "trapezoid_quad": ("quad4", TRAPEZOID, {"mapdl_jacobian_ratio": trapezoid_ratio()}),
        "trapezoid_hexa": ("hexa8", extruded(TRAPEZOID), {"mapdl_jacobian_ratio": trapezoid_ratio()}),
        "warped_quad": ("quad4", WARPED, {"mapdl_warping_factor": warped_factor()}),
        "arrowhead_quad": ("quad4", ARROWHEAD, {"mapdl_jacobian_ratio": -100.0}),
    }


def inverted_cases():
    """裏返した要素。上と下の面を入れ替えた立方体と、2 個の節点を入れ替えた四面体である。"""
    return {
        "inverted_hexa8": ("hexa8", list(CUBE[4:]) + list(CUBE[:4])),
        "inverted_hexa20": ("hexa20", with_midside("hexa20", list(CUBE[4:]) + list(CUBE[:4]))),
        "inverted_tetra4": ("tetra4", [REGULAR_TETRA[1], REGULAR_TETRA[0]] + list(REGULAR_TETRA[2:])),
        "inverted_tetra10": ("tetra10", with_midside("tetra10", [REGULAR_TETRA[1], REGULAR_TETRA[0]]
                                                     + list(REGULAR_TETRA[2:]))),
    }


def right_triangle_values():
    """直角二等辺三角形。q_AR = L_max / (2√3 r)、r = 面積 / 半周長。"""
    inradius = 0.5 / ((2 + math.sqrt(2)) / 2)
    return {"aspect_ratio": math.sqrt(2) / (2 * math.sqrt(3) * inradius), "edge_ratio": math.sqrt(2),
            "min_angle": 45.0, "max_angle": 90.0, "mapdl_maximum_corner_angle": 90.0}


def corner_tetra_values():
    """座標の軸の上に 3 個の節点を持つ四面体。q_AR = L_max / (2√6 r)、r = 3V / ΣS、q_SJ = √2 J / λ_max。"""
    surface = 3 * 0.5 + math.sqrt(3) / 4 * 2
    inradius = 3 * (1 / 6) / surface
    return {"aspect_ratio": math.sqrt(2) / (2 * math.sqrt(6) * inradius), "edge_ratio": math.sqrt(2),
            "scaled_jacobian": math.sqrt(2) * 1 / 2}


def trapezoid_ratio():
    """台形の角の J は、隣り合う 2 辺の外積で 2、2、1、1 である。R_J = 2 / 1。"""
    corner_jacobians = (2 * 1, 2 * 1, 1 * 1, 1 * 1)
    return max(corner_jacobians) / min(corner_jacobians)


def warped_factor():
    """w = WARP_HEIGHT、対角線の外積 n = (-w, -w, 2)。高さの差 w / |n|、射影した面積 |n| / 2。"""
    length = math.sqrt(2 * WARP_HEIGHT ** 2 + 4)
    return (WARP_HEIGHT / length) / math.sqrt(length / 2)
