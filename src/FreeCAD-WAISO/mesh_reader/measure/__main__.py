"""節点、要素、結果の欄の数と、O(δ) の測度の最小と最大を、JSON で標準出力に書く。

使い方：python -m mesh_reader.measure <交換のファイル.json か、vtk か vtu のファイル>
このモジュールは、VTK 9.7.2 と NumPy を持つ uv の環境で動く（mesh_reader/runner.py）。
"""

import json
import sys

import numpy

from .jacobian import minimum_jacobian
from .kinds import KINDS_BY_NAME
from .mapdl import mapdl_values
from .mesh import load_mesh
from .verdict import kind_grid, verdict_values

# Verdict は、値の上限と下限を ±1.0e30（VERDICT_DBL_MAX）で切る。JSON は無限大を持てないので、
# MAPDL の測度の無限大も、同じ値で切る。
VALUE_LIMIT = 1.0e30


def main(arguments):
    mesh = load_mesh(arguments[0])
    result = {
        "nodes": mesh.node_count,
        "elements": mesh.element_count,
        "element_types": mesh.element_types,
        "fields": mesh.fields,
        "quality": quality_rows(mesh),
    }
    print(json.dumps(result, ensure_ascii=False, allow_nan=False))


def quality_rows(mesh):
    """O(δ) の (κ, 測度, 最小, 最大) の列を返す。全ての要素で値のない測度は、列に入れない。"""
    rows = []
    for name, connectivity in mesh.connectivity.items():
        for measure, values in kind_values(mesh.points, KINDS_BY_NAME[name], connectivity).items():
            finite = values[~numpy.isnan(values)]
            if finite.size:
                rows.append([name, measure, limited(finite.min()), limited(finite.max())])
    return rows


def kind_values(points, kind, connectivity):
    coordinates = points[connectivity]
    values = verdict_values(kind_grid(points, kind, connectivity), kind)
    values.update(mapdl_values(kind, coordinates))
    values["j_min"] = minimum_jacobian(kind, coordinates)
    return values


def limited(value):
    return float(min(max(value, -VALUE_LIMIT), VALUE_LIMIT))


if __name__ == "__main__":
    main(sys.argv[1:])
