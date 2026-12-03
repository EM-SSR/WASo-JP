"""MAPDL の形の検査の測度（MAPDL Theory Reference 2026 R1、12.1 節）。

Verdict にない測度だけを、ここで計算する。要素の値は、面と断面の値の最悪である。
三角形のアスペクト比は計算しない。12.1.4 節の最後の式が画像で、本文から読めないからである。
そのため、MAPDL のアスペクト比は、四角形の面と断面だけを持つ要素（四角形と六面体）で計算する。
"""

import numpy

from .faces import quadrilateral_faces, quadrilaterals, triangles
from .jacobian import jacobian_ratio


def mapdl_values(kind, coordinates):
    """測度の名前から、要素ごとの値の配列への辞書を返す。値のない測度は、辞書に入れない。"""
    quads = quadrilaterals(kind, coordinates)
    polygons = quads + triangles(kind, coordinates)
    values = {"mapdl_maximum_corner_angle": worst(maximum_corner_angle(polygon) for polygon in polygons)}
    if quads:
        values["mapdl_parallel_deviation"] = worst(parallel_deviation(quad) for quad in quads)
        values["mapdl_warping_factor"] = worst(warping_factor(quad) for quad in quadrilateral_faces(kind, coordinates))
    if quads and kind.name in ("quad4", "quad8", "hexa8", "hexa20"):
        values["mapdl_aspect_ratio"] = worst(aspect_ratio(quad) for quad in quads)
    if kind.jacobian_ratio_samples:
        values["mapdl_jacobian_ratio"] = jacobian_ratio(kind, coordinates)
    return values


def worst(arrays):
    """面と断面の値のうち、最大を要素の値にする。この 4 個の測度は、値が大きいほど悪い。"""
    return numpy.max(numpy.stack(list(arrays)), axis=0)


def unit(vectors):
    with numpy.errstate(invalid="ignore", divide="ignore"):
        return vectors / numpy.linalg.norm(vectors, axis=-1, keepdims=True)


def angle_degrees(first, second):
    """2 本のベクトルの間の角。arccos は 0° と 180° の近くで桁を落とすので、arctan2 で求める。"""
    sine = numpy.linalg.norm(numpy.cross(first, second), axis=-1)
    cosine = numpy.einsum("...k,...k->...", first, second)
    with numpy.errstate(invalid="ignore"):
        angle = numpy.degrees(numpy.arctan2(sine, cosine))
    zero = (numpy.linalg.norm(first, axis=-1) == 0) | (numpy.linalg.norm(second, axis=-1) == 0)
    return numpy.where(zero, numpy.nan, angle)


def maximum_corner_angle(polygon):
    """12.1.8、12.1.9 節：角の節点の位置で、隣り合う 2 辺の間の角の最大。"""
    following = numpy.roll(polygon, -1, axis=1) - polygon
    preceding = numpy.roll(polygon, 1, axis=1) - polygon
    return angle_degrees(following, preceding).max(axis=1)


def parallel_deviation(quad):
    """12.1.6、12.1.7 節：向かい合う 2 辺の、向きをそろえた単位ベクトルの間の角の大きい方。"""
    first = angle_degrees(quad[:, 1] - quad[:, 0], quad[:, 2] - quad[:, 3])
    second = angle_degrees(quad[:, 2] - quad[:, 1], quad[:, 3] - quad[:, 0])
    return numpy.maximum(first, second)


def warping_factor(quad):
    """12.1.11 節：辺の高さの差 2h を、射影した面積の平方根で割った値。

    平均の法線は 2 本の対角線の外積である。対角線は法線に直交するので、角の高さは対角の 2 個ずつで等しく、
    2h は隣り合う 2 個の角の高さの差になる。射影した面積は、対角線の外積の大きさの半分である。
    シェルの厚さの係数は計算しない。メッシュのファイルが厚さを持たないからである。
    """
    normal = numpy.cross(quad[:, 2] - quad[:, 0], quad[:, 3] - quad[:, 1])
    area = numpy.linalg.norm(normal, axis=1) / 2
    height_difference = numpy.abs(numpy.einsum("ck,ck->c", quad[:, 1] - quad[:, 0], unit(normal)))
    with numpy.errstate(invalid="ignore", divide="ignore"):
        return height_difference / numpy.sqrt(area)


def aspect_ratio(quad):
    """12.1.5 節：辺の中点を結ぶ 2 本の線を中心にした 2 個の長方形の、辺の比の最大。

    射影する平面は、角の平均の位置を通り、角の法線の平均と直交する。
    """
    flat = project_to_mean_plane(quad)
    middle = (flat + numpy.roll(flat, -1, axis=1)) / 2
    return numpy.maximum(rectangle_ratio(middle[:, 0], middle[:, 2], middle[:, 1]),
                         rectangle_ratio(middle[:, 1], middle[:, 3], middle[:, 0]))


def project_to_mean_plane(quad):
    following = numpy.roll(quad, -1, axis=1) - quad
    preceding = numpy.roll(quad, 1, axis=1) - quad
    normal = unit(unit(numpy.cross(following, preceding)).mean(axis=1))
    offset = numpy.einsum("cnk,ck->cn", quad - quad.mean(axis=1, keepdims=True), normal)
    return quad - offset[:, :, None] * normal[:, None, :]


def rectangle_ratio(start, end, side_point):
    """線の長さと、線から残りの中点までの距離の 2 倍を、長方形の 2 辺にする。

    4 個の中点は平行四辺形をなすので、線から残りの 2 個の中点までの距離は等しい。
    """
    length = numpy.linalg.norm(end - start, axis=1)
    width = 2 * numpy.linalg.norm(numpy.cross(side_point - start, unit(end - start)), axis=1)
    with numpy.errstate(invalid="ignore", divide="ignore"):
        return numpy.maximum(length / width, width / length)
