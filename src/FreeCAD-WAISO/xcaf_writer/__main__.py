"""交換のファイルから、製品データの交換の規格 ISO 10303（STEP）の AP242 のファイルを書く。

このモジュールは、FreeCAD の外の Python で動く。
交換のファイルは、FreeCAD の中のアドオン（freecad_waiso/export/payload.py）が書く
JSON（JavaScript Object Notation）のファイルである。
OCCT は Open CASCADE Technology、XCAF は OCCT の Extended Common Application Framework である。
BREP は、OCCT が立体の形状を書く境界表現（Boundary Representation）のファイルである。
立体ごとの BREP のファイルは、交換のファイルと同じディレクトリーにある。

使い方：python -m xcaf_writer <交換のファイル.json> <出力.step>
カレントディレクトリーは、アドオンのルート（freecad_waiso と xcaf_writer を持つディレクトリー）にする。
結果は JSON で標準出力に書く。
"""

import json
import sys

from .dimtol import DimensionToleranceWriter
from .document import XcafModel
from .gvp import add_gvp
from .part21_patch import patch_step_file
from .payload import load_payload
from .pmi_validation import pmi_validation_specs
from .step_file import count_entities, write_step
from .views import add_views, saved_view_specs


def build_model(payload):
    """交換のファイルの S(M)、P(M)、V(M)、G(M) から XCAF のドキュメントを組む。"""
    model = XcafModel()
    gvp_count = 0
    for solid in payload["solids"]:
        label = model.add_solid(solid["label"], solid["brep"])
        gvp_count += add_gvp(label, solid["gvp"])
    dimension_tolerance_writer = DimensionToleranceWriter(model)
    dimension_tolerance_writer.add_all(payload["pmi"])
    view_count = add_views(model, payload["views"], dimension_tolerance_writer.labels)
    written = dict(dimension_tolerance_writer.counts, solids=len(model.solid_labels), gvp=gvp_count, views=view_count)
    return model, written, dimension_tolerance_writer.presented_types


def main(arguments):
    payload_path, step_path = arguments
    payload = load_payload(payload_path)
    model, written, presented_types = build_model(payload)
    fixes, representations = write_step(model.document, step_path, presented_types, model.solid_shapes)
    views = saved_view_specs(model, payload["views"], representations)
    patches = patch_step_file(step_path, views, pmi_validation_specs(payload, representations))
    result = {"step": step_path, "xcaf": written, "fixes": fixes, "patches": patches, "file": count_entities(step_path)}
    print(json.dumps(result, ensure_ascii=False))


if __name__ == "__main__":
    main(sys.argv[1:])
