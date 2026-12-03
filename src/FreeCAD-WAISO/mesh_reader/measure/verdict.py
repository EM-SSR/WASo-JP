"""Verdict の測度を、VTK の vtkMeshQuality で要素ごとに計算する。"""

import numpy
from vtkmodules.util.numpy_support import numpy_to_vtk, numpy_to_vtkIdTypeArray, vtk_to_numpy
from vtkmodules.vtkCommonCore import vtkPoints
from vtkmodules.vtkCommonDataModel import vtkCellArray, vtkUnstructuredGrid
from vtkmodules.vtkFiltersVerdict import vtkMeshQuality

# vtkMeshQuality は、LinearApproximation を有効にすると、2 次の要素を角の節点で計算した値を
# この名前の配列に書く。そのとき、配列 Quality では、2 次の要素の値は NaN になる。
# Verdict が 2 次の要素の式を持つ測度は、LinearApproximation を無効にして、配列 Quality から読む。
LINEAR_APPROXIMATION_ARRAY = "Quality (Linear Approx)"
QUALITY_ARRAY = "Quality"


def kind_grid(points, kind, connectivity):
    """1 個の κ の要素だけを持つ非構造格子を作る。"""
    vtk_points = vtkPoints()
    vtk_points.SetData(numpy_to_vtk(numpy.ascontiguousarray(points), deep=True))
    count, size = connectivity.shape
    cells = vtkCellArray()
    cells.SetData(numpy_to_vtkIdTypeArray(numpy.arange(0, (count + 1) * size, size), deep=True),
                  numpy_to_vtkIdTypeArray(numpy.ascontiguousarray(connectivity.ravel()), deep=True))
    grid = vtkUnstructuredGrid()
    grid.SetPoints(vtk_points)
    grid.SetCells(kind.vtk_type, cells)
    return grid


def verdict_values(grid, kind):
    """測度の名前から、要素ごとの値の配列への辞書を返す。"""
    values = {measure: quality(grid, kind, measure, corners=False) for measure in kind.verdict_native}
    values.update({measure: quality(grid, kind, measure, corners=True) for measure in kind.verdict_corners})
    return values


def quality(grid, kind, measure, corners):
    meter = vtkMeshQuality()
    meter.SetInputData(grid)
    camel = "".join(word.capitalize() for word in measure.split("_"))
    getattr(meter, f"Set{kind.verdict_prefix}QualityMeasureTo{camel}")()
    meter.SetLinearApproximation(corners)
    meter.Update()
    name = LINEAR_APPROXIMATION_ARRAY if corners else QUALITY_ARRAY
    return vtk_to_numpy(meter.GetOutput().GetCellData().GetArray(name)).astype(float)
