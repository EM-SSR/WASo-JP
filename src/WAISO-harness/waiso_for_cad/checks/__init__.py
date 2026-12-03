"""CAD の検査 K'_CAD と、成果物の型 Y_CAD。読み込むと waiso_auth に登録する。"""
from waiso_auth import artifact
from waiso_auth.checks import register
from waiso_for_cad.checks import drawing, mesh, report, sfa, shape, step, validation

register({
    "step-syntax": sfa.step_syntax, "brep": shape.brep, "freecad-check": shape.freecad_check,
    "freecad-bop": shape.freecad_bop, "geom-quality": shape.geom_quality, "gvp-mass": shape.gvp_mass,
    "gvp-centroid": shape.gvp_centroid, "report-record": report.record, "report-gci": report.gci,
    "report-vv20": report.vv20, "report-range": report.input_range, "report-units": report.units,
    "pmi": validation.pmi, "gvp-assembly": validation.gvp_assembly,
    "drawing-ap242": drawing.drawing_ap242, "drawing-dxf": drawing.drawing_dxf,
    "mesh-count": mesh.mesh_count, "mesh-quality": mesh.mesh_quality,
}, "CAD")
_step = artifact.Detector(step.types, step.TYPES)
artifact.register({".step": _step, ".stp": _step, ".dxf": {"2D 図面（DXF）"}, ".pdf": {"2D 図面（PDF）"},
                   **{s: {"メッシュと解析の結果"} for s in (".inp", ".frd", ".vtk", ".vtu")}}, "CAD")
artifact.register_types({"解析の報告書"}, "CAD")
