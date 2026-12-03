"""R_fmt の節点の座標 X、要素の集合、結果の欄 F を、配列にする。

入力は、freecad_read.py が書いた交換のファイル（inp と frd）か、VTK のファイル（vtk と vtu）である。
要素の節点は、節点の配列の添え字で持つ。添え字は、VTK の順に並べる。
"""

import json
from collections import Counter
from dataclasses import dataclass
from pathlib import Path

import numpy
from vtkmodules.util.numpy_support import vtk_to_numpy
from vtkmodules.vtkIOLegacy import vtkDataSetReader
from vtkmodules.vtkIOXML import vtkXMLUnstructuredGridReader

from .kinds import KINDS_BY_NAME, kind_name, vtk_order


@dataclass
class Mesh:
    """メッシュの配列。

    points は、節点の座標の配列（節点の数 × 3）である。
    connectivity は、κ の名前から、要素ごとの節点の添え字の配列への辞書である。
    """

    points: numpy.ndarray
    connectivity: dict
    element_types: dict
    fields: dict

    @property
    def node_count(self):
        return len(self.points)

    @property
    def element_count(self):
        return sum(self.element_types.values())


def load_mesh(path):
    path = Path(path)
    if path.suffix.lower() == ".json":
        return mesh_from_exchange(json.loads(path.read_text(encoding="utf-8")))
    return mesh_from_vtk(read_vtk(path))


def mesh_from_exchange(exchange):
    node_ids = list(exchange["nodes"])
    index = {node: position for position, node in enumerate(node_ids)}
    points = numpy.array([exchange["nodes"][node] for node in node_ids], dtype=float).reshape(-1, 3)
    connectivity = {}
    for name, elements in exchange["elements"].items():
        if name in KINDS_BY_NAME:
            rows = [vtk_order(KINDS_BY_NAME[name], nodes) for nodes in elements.values()]
            connectivity[name] = numpy.array([[index[str(node)] for node in row] for row in rows], dtype=int)
    element_types = {name: len(elements) for name, elements in exchange["elements"].items()}
    return Mesh(points, connectivity, element_types, exchange["fields"])


def read_vtk(path):
    """vtu は XML の読み込みで、vtk は旧形式の読み込みで読む。"""
    if path.suffix.lower() == ".vtu":
        reader = vtkXMLUnstructuredGridReader()
    else:
        reader = vtkDataSetReader()
    reader.SetFileName(str(path))
    reader.Update()
    grid = reader.GetOutput()
    if grid is None or not grid.IsA("vtkUnstructuredGrid"):
        raise ValueError(f"{path} は、非構造格子（UNSTRUCTURED_GRID）のファイルでない。")
    return grid


def mesh_from_vtk(grid):
    if grid.GetNumberOfCells() == 0:
        raise ValueError("VTK のファイルに要素がない。")
    points = vtk_to_numpy(grid.GetPoints().GetData()).astype(float)
    types = vtk_to_numpy(grid.GetCellTypesArray())
    offsets = vtk_to_numpy(grid.GetCells().GetOffsetsArray())
    flat = vtk_to_numpy(grid.GetCells().GetConnectivityArray())
    connectivity = {}
    for vtk_type in numpy.unique(types):
        name = kind_name(int(vtk_type))
        if name in KINDS_BY_NAME:
            cells = numpy.flatnonzero(types == vtk_type)
            connectivity[name] = numpy.stack([flat[offsets[cell]:offsets[cell + 1]] for cell in cells])
    element_types = dict(Counter(kind_name(int(vtk_type)) for vtk_type in types))
    return Mesh(points, connectivity, element_types, point_field_counts(grid))


def point_field_counts(grid):
    """節点の欄ごとに、値を持つ節点の数を返す。値の成分のどれかが NaN の節点は、値を持たないとする。"""
    data = grid.GetPointData()
    counts = {}
    for position in range(data.GetNumberOfArrays()):
        array = data.GetArray(position)
        if array is not None:
            values = vtk_to_numpy(array).reshape(array.GetNumberOfTuples(), -1).astype(float)
            counts[array.GetName()] = int(numpy.sum(~numpy.isnan(values).any(axis=1)))
    return counts
