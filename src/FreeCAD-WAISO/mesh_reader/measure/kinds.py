"""要素の種類 κ の表。

κ の名前は、mesh-quality.md「形式と要素の種類」の表の行に当たる。
VTK の節点の順と、CalculiX（ccx）の inp の節点の順は同じである。FreeCAD の節点の順は、これと違う。
積分点の座標は、ccx 2.24 の src/gauss.f の値を、VTK のパラメーターの座標に写した値である。
"""

from dataclasses import dataclass
from itertools import product

# ccx の gauss.f の 2 点と 3 点のガウスの点（区間 [-1, 1]）。
GAUSS_2 = 0.577350269189626
GAUSS_3 = 0.774596669241483
# ccx の gauss3d5（4 点の四面体の規則）の座標。
TETRA_A = 0.138196601125011
TETRA_B = 0.585410196624968

TRIANGLE_MEASURES = ("aspect_ratio", "edge_ratio", "scaled_jacobian", "min_angle", "max_angle", "equiangle_skew")
QUAD_MEASURES = ("aspect_ratio", "edge_ratio", "scaled_jacobian", "min_angle", "max_angle", "skew",
                 "equiangle_skew", "warpage")
TETRA_MEASURES = ("aspect_ratio", "edge_ratio", "scaled_jacobian", "min_angle", "equiangle_skew")
HEXA_MEASURES = ("edge_ratio", "scaled_jacobian", "skew", "equiangle_skew")
WEDGE_MEASURES = ("edge_ratio", "scaled_jacobian", "equiangle_skew")


def interval_points(gauss_values):
    """区間 [-1, 1] の点を、VTK の区間 [0, 1] に写す。"""
    return tuple((value + 1) / 2 for value in gauss_values)


TWO = interval_points((-GAUSS_2, GAUSS_2))
THREE = interval_points((-GAUSS_3, 0.0, GAUSS_3))
CENTER = (0.5,)
TRIANGLE_ONE = ((1 / 3, 1 / 3),)
TRIANGLE_THREE = ((1 / 6, 1 / 6), (2 / 3, 1 / 6), (1 / 6, 2 / 3))


def grid_points(axes, dimension):
    """各軸の点の直積を返す。2 次元の要素では、3 個目の座標を 0 にする。"""
    return tuple(point + (0.0,) * (3 - dimension) for point in product(axes, repeat=dimension))


def wedge_points(triangle_points, heights):
    return tuple((r, s, t) for t in heights for r, s in triangle_points)


@dataclass(frozen=True)
class Kind:
    """要素の種類 κ。

    to_freecad：FreeCAD の順の i 番目の節点が、ccx の順の何番目かを示す。
    importInpMesh.read_inp（FreeCAD 1.1.4）の並べ替えの表と同じである。
    verdict_native：vtkMeshQuality がその要素の節点の全てで計算する測度。
    verdict_corners：vtkMeshQuality が角の節点で計算する測度（LinearApproximation の配列）。
    integration_points：ccx がその κ の型で使う積分点の和集合。
    parametric_scale：ccx のパラメーターの座標によるヤコビアンと、VTK の座標によるヤコビアンの比。
    jacobian_ratio_samples：MAPDL がヤコビアン比を標本に取る点。None は、MAPDL が計算しない要素。
    """

    name: str
    vtk_type: int
    dimension: int
    corners: int
    verdict_prefix: str
    verdict_native: tuple
    verdict_corners: tuple
    integration_points: tuple
    parametric_scale: float
    jacobian_ratio_samples: str
    to_freecad: tuple = ()


KINDS = (
    Kind("tria3", 5, 2, 3, "Triangle", TRIANGLE_MEASURES, (), tuple(point + (0.0,) for point in TRIANGLE_ONE),
         1.0, None),
    Kind("tria6", 22, 2, 3, "Triangle", ("scaled_jacobian",),
         tuple(m for m in TRIANGLE_MEASURES if m != "scaled_jacobian"),
         tuple(point + (0.0,) for point in TRIANGLE_THREE), 1.0, "corners"),
    Kind("quad4", 9, 2, 4, "Quad", QUAD_MEASURES, (), grid_points(TWO, 2) + grid_points(CENTER, 2),
         0.25, "corners"),
    Kind("quad8", 23, 2, 4, "Quad", (), QUAD_MEASURES, grid_points(THREE, 2) + grid_points(TWO, 2),
         0.25, "corners_and_center"),
    Kind("tetra4", 10, 3, 4, "Tet", TETRA_MEASURES, (), ((0.25, 0.25, 0.25),), 1.0, None, (1, 0, 2, 3)),
    Kind("tetra10", 24, 3, 4, "Tet", ("scaled_jacobian",),
         tuple(m for m in TETRA_MEASURES if m != "scaled_jacobian"),
         ((TETRA_A, TETRA_A, TETRA_A), (TETRA_B, TETRA_A, TETRA_A), (TETRA_A, TETRA_B, TETRA_A),
          (TETRA_A, TETRA_A, TETRA_B)),
         1.0, "corners", (1, 0, 2, 3, 4, 6, 5, 8, 7, 9)),
    Kind("hexa8", 12, 3, 8, "Hex", HEXA_MEASURES, (), grid_points(TWO, 3) + grid_points(CENTER, 3),
         0.125, "corners", (5, 6, 7, 4, 1, 2, 3, 0)),
    Kind("hexa20", 25, 3, 8, "Hex", (), HEXA_MEASURES, grid_points(THREE, 3) + grid_points(TWO, 3),
         0.125, "nodes_and_center",
         (5, 6, 7, 4, 1, 2, 3, 0, 13, 14, 15, 12, 9, 10, 11, 8, 17, 18, 19, 16)),
    Kind("penta6", 13, 3, 6, "Wedge", WEDGE_MEASURES, (), wedge_points(TRIANGLE_ONE, TWO),
         0.5, "corners", (4, 5, 3, 1, 2, 0)),
    Kind("penta15", 26, 3, 6, "Wedge", (), WEDGE_MEASURES, wedge_points(TRIANGLE_THREE, THREE),
         0.5, "corners", (4, 5, 3, 1, 2, 0, 10, 11, 9, 7, 8, 6, 13, 14, 12)),
)

KINDS_BY_NAME = {kind.name: kind for kind in KINDS}
KINDS_BY_VTK_TYPE = {kind.vtk_type: kind for kind in KINDS}

# 品質を測らない要素（はり）の、VTK の型の名前。数だけを数える。
UNMEASURED_VTK_TYPES = {3: "seg2", 21: "seg3"}


def vtk_order(kind, freecad_nodes):
    """FreeCAD の順の節点を、ccx の順（VTK の順と同じ）に並べ直す。"""
    if not kind.to_freecad:
        return list(freecad_nodes)
    ccx_nodes = [None] * len(freecad_nodes)
    for freecad_index, ccx_index in enumerate(kind.to_freecad):
        ccx_nodes[ccx_index] = freecad_nodes[freecad_index]
    return ccx_nodes


def kind_name(vtk_type):
    if vtk_type in KINDS_BY_VTK_TYPE:
        return KINDS_BY_VTK_TYPE[vtk_type].name
    return UNMEASURED_VTK_TYPES.get(vtk_type, f"vtk_cell_{vtk_type}")
