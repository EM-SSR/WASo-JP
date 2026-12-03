"""MAPDL の形の検査が使う、要素の面と断面の多角形（MAPDL Theory Reference 2026 R1、12.1.2 節）。

面の頂点は、角の節点である。六面体の断面の頂点は、辺の中点か中間節点である。
四面体の断面の頂点は、1 本の辺の両端と、向かいの辺の直線の上の 1 個の点である。
節点の番号は VTK の順である。
"""

import numpy

HEXA_FACES = ((0, 1, 2, 3), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7))
# 六面体の断面は、同じ向きの 4 本の辺の中点を結ぶ四角形である。辺を、断面を回る順に並べる。
HEXA_SECTION_EDGES = (
    ((0, 1), (3, 2), (7, 6), (4, 5)),
    ((1, 2), (0, 3), (4, 7), (5, 6)),
    ((0, 4), (1, 5), (2, 6), (3, 7)),
)
# 20 節点の六面体の中間節点の番号（VTK の順）。
HEXA20_MIDSIDE = {
    (0, 1): 8, (1, 2): 9, (2, 3): 10, (0, 3): 11, (4, 5): 12, (5, 6): 13, (6, 7): 14, (4, 7): 15,
    (0, 4): 16, (1, 5): 17, (2, 6): 18, (3, 7): 19,
}
WEDGE_TRIANGLES = ((0, 1, 2), (3, 4, 5))
WEDGE_QUADS = ((0, 1, 4, 3), (1, 2, 5, 4), (2, 0, 3, 5))
TETRA_FACES = ((0, 1, 2), (0, 1, 3), (1, 2, 3), (0, 2, 3))
# 四面体の断面は、三角形である。頂点は、1 本の辺の両端と、向かいの辺の直線の上の 1 個の点である。
# その点は、向かいの辺の直線の上で、1 本目の辺の直線までの距離が最小の点である。
TETRA_EDGE_PAIRS = (((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2)),
                    ((2, 3), (0, 1)), ((1, 3), (0, 2)), ((1, 2), (0, 3)))


def quadrilaterals(kind, coordinates):
    """要素の四角形の面と断面を、配列（要素の数 × 4 × 3）の並びで返す。"""
    if kind.name in ("quad4", "quad8"):
        return [coordinates[:, :4]]
    if kind.name in ("hexa8", "hexa20"):
        return [coordinates[:, face] for face in HEXA_FACES] + hexa_sections(kind, coordinates)
    if kind.name in ("penta6", "penta15"):
        return [coordinates[:, face] for face in WEDGE_QUADS]
    return []


def quadrilateral_faces(kind, coordinates):
    """断面を除いた、四角形の面だけを返す。MAPDL の反りの係数は、面だけを使う。"""
    if kind.name in ("hexa8", "hexa20"):
        return [coordinates[:, face] for face in HEXA_FACES]
    return quadrilaterals(kind, coordinates)


def triangles(kind, coordinates):
    """要素の三角形の面と断面を、配列（要素の数 × 3 × 3）の並びで返す。"""
    if kind.name in ("tria3", "tria6"):
        return [coordinates[:, :3]]
    if kind.name in ("tetra4", "tetra10"):
        return [coordinates[:, face] for face in TETRA_FACES] + tetra_sections(coordinates)
    if kind.name in ("penta6", "penta15"):
        return [coordinates[:, face] for face in WEDGE_TRIANGLES]
    return []


def hexa_sections(kind, coordinates):
    return [numpy.stack([edge_point(kind, coordinates, edge) for edge in edges], axis=1)
            for edges in HEXA_SECTION_EDGES]


def edge_point(kind, coordinates, edge):
    """断面の頂点。中間節点があればその節点、なければ辺の中点である。"""
    if kind.name == "hexa20":
        return coordinates[:, HEXA20_MIDSIDE[tuple(sorted(edge))]]
    return (coordinates[:, edge[0]] + coordinates[:, edge[1]]) / 2


def tetra_sections(coordinates):
    return [numpy.stack([coordinates[:, edge[0]], coordinates[:, edge[1]],
                         closest_point(coordinates, opposite, edge)], axis=1)
            for edge, opposite in TETRA_EDGE_PAIRS]


def closest_point(coordinates, line, other):
    """直線 line の上で、直線 other までの距離が最小の点を返す。"""
    start, direction = coordinates[:, line[0]], coordinates[:, line[1]] - coordinates[:, line[0]]
    other_start, other_direction = coordinates[:, other[0]], coordinates[:, other[1]] - coordinates[:, other[0]]
    gap = start - other_start
    a, b, c = dot(direction, direction), dot(direction, other_direction), dot(other_direction, other_direction)
    d, e = dot(direction, gap), dot(other_direction, gap)
    with numpy.errstate(invalid="ignore", divide="ignore"):
        parameter = (b * e - c * d) / (a * c - b * b)
    return start + parameter[:, None] * direction


def dot(first, second):
    return numpy.einsum("ck,ck->c", first, second)
