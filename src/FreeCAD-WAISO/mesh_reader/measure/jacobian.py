"""ヤコビアン J（ヤコビ行列の行列式）と、それから作る J_min と MAPDL のヤコビアン比 R_J。

形状関数の微分は、VTK のセルの InterpolateDerivs で求める。
2 次元の要素（三角形と四角形）の J は、2 本の接ベクトルの外積を、要素の法線に射影した値である。
法線は、角の節点から作る。三角形では 2 辺の外積、四角形では 2 本の対角線の外積である。
"""

import numpy
from vtkmodules.vtkCommonDataModel import vtkGenericCell

# MAPDL は、J の最大と最小の符号が違う要素のヤコビアン比を -100 にする。
OPPOSITE_SIGN_RATIO = -100.0


def shape_derivatives(kind, parametric_points):
    """形状関数の微分の配列（点の数 × 次元 × 節点の数）を返す。"""
    cell = vtkGenericCell()
    cell.SetCellType(kind.vtk_type)
    size = cell.GetNumberOfPoints()
    rows = []
    for point in parametric_points:
        derivatives = [0.0] * (kind.dimension * size)
        cell.InterpolateDerivs(list(point), derivatives)
        rows.append(numpy.reshape(derivatives, (kind.dimension, size)))
    return numpy.array(rows)


def node_parametric_points(kind):
    cell = vtkGenericCell()
    cell.SetCellType(kind.vtk_type)
    return numpy.reshape(cell.GetParametricCoords(), (-1, 3))


def center_parametric_point(kind):
    cell = vtkGenericCell()
    cell.SetCellType(kind.vtk_type)
    center = [0.0, 0.0, 0.0]
    cell.GetParametricCenter(center)
    return numpy.array([center])


def jacobians(kind, coordinates, parametric_points):
    """要素ごと、点ごとの J の配列（要素の数 × 点の数）を、VTK のパラメーターの座標で返す。"""
    derivatives = shape_derivatives(kind, parametric_points)
    tangents = numpy.einsum("sdn,cnk->csdk", derivatives, coordinates)
    if kind.dimension == 3:
        return numpy.linalg.det(tangents)
    normals = element_normals(kind, coordinates)
    return numpy.einsum("csk,ck->cs", numpy.cross(tangents[:, :, 0], tangents[:, :, 1]), normals)


def element_normals(kind, coordinates):
    corners = coordinates[:, :kind.corners]
    if kind.corners == 3:
        normal = numpy.cross(corners[:, 1] - corners[:, 0], corners[:, 2] - corners[:, 0])
    else:
        normal = numpy.cross(corners[:, 2] - corners[:, 0], corners[:, 3] - corners[:, 1])
    with numpy.errstate(invalid="ignore", divide="ignore"):
        return normal / numpy.linalg.norm(normal, axis=1, keepdims=True)


def minimum_jacobian(kind, coordinates):
    """J_min：ccx の積分点での J の最小。ccx のパラメーターの座標で測った値にする。"""
    values = jacobians(kind, coordinates, kind.integration_points)
    return values.min(axis=1) * kind.parametric_scale


def jacobian_ratio(kind, coordinates):
    """MAPDL のヤコビアン比 R_J = max J / min J。標本の点は MAPDL の表 12.4 の注による。

    最大と最小の符号が違うか、どちらかが 0 なら、-100 にする。0 を含めるのは、比が値を持たないからである。
    10 節点の四面体では、角の節点で作った直線の四面体の J の符号が違うときも、-100 にする。
    """
    values = jacobians(kind, coordinates, ratio_sample_points(kind))
    largest, smallest = values.max(axis=1), values.min(axis=1)
    opposite = (largest * smallest) <= 0
    if kind.name == "tetra10":
        straight = numpy.linalg.det(coordinates[:, 1:4] - coordinates[:, :1])
        opposite |= straight * largest <= 0
    with numpy.errstate(invalid="ignore", divide="ignore"):
        return numpy.where(opposite, OPPOSITE_SIGN_RATIO, largest / numpy.where(opposite, 1.0, smallest))


def ratio_sample_points(kind):
    nodes = node_parametric_points(kind)
    if kind.jacobian_ratio_samples == "nodes_and_center":
        return numpy.vstack([nodes, center_parametric_point(kind)])
    if kind.jacobian_ratio_samples == "corners_and_center":
        return numpy.vstack([nodes[:kind.corners], center_parametric_point(kind)])
    return nodes[:kind.corners]
