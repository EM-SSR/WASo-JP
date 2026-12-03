"""CAD のプロファイルの検査を確かめる（docs/waiso-auth/bootstrap.md のフェーズ 5）。

形状の検査には FreeCAD の FreeCADCmd が、step-syntax には NIST の sfa-cl が必要である。
報告書の検査は、tests/fixtures/cad-report.qmd の値を書き換えた写しで、違反を入れる。
"""
import shutil
import tempfile
import unittest
from pathlib import Path

from waiso_auth.checks import MissingData
from waiso_for_cad import steps
from waiso_for_cad.checks import (
    drawing,
    mesh,
    part21,
    report,
    sfa,
    shape,
    step,
    validation,
)

FIX = Path(__file__).parent / "fixtures"
STEP = FIX / "nist_ctc_01_asme1_ap242-e1.stp"
DXF = FIX / "nist_ctc_01_drawing.dxf"
REPORT = FIX / "cad-report.qmd"
GEOM = {"thresholds": {"G-CU-TI": 0.02, "G-SU-TI": 0.2, "G-SU-CR": 0.5, "G-FA-EG": 0.02, "G-ED-FG": 2}}


class ReportChecks(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()

    def tearDown(self):
        self.tmp.cleanup()

    def variant(self, old, new):
        path = Path(self.tmp.name) / "report.qmd"
        path.write_text(REPORT.read_text(encoding="utf-8").replace(old, new, 1), encoding="utf-8")
        return path

    def test_celik_case_1(self):
        # 表 1 の r32 = 1.333 は、格子の寸法の比 4/3 を丸めた表示である。4/3 で解くと、表の p と φ_ext に一致する
        got = report.gci_values(1.5, 4 / 3, 6.063, 5.972, 5.863)
        self.assertEqual((round(got["p"], 2), round(got["phi_ext"], 4), round(got["gci"], 3)), (1.53, 6.1685, 0.022))

    def test_clean_report(self):
        for check in (report.record, report.gci, report.vv20, report.input_range, report.units):
            with self.subTest(check=check.__name__):
                self.assertEqual(check(REPORT, {}), [])

    def test_violations(self):
        cases = [(report.record, ("  solver: CalculiX 2.22。既定の収束の判定基準\n", ""), "missing"),
                 (report.gci, ('gci: "0.022"', 'gci: "0.030"'), "recompute"),
                 (report.gci, ('r32: "1.3333"', 'r32: "1.2"'), "ratio"),
                 (report.vv20, ('u_val: "0.157"', 'u_val: "0.160"'), "recompute"),
                 (report.vv20, ('k_cov: "2"', 'k_cov: "1.5"'), "coverage"),
                 (report.input_range, ('range: ["0", "200"]', 'range: ["0", "50"]'), "range"),
                 (report.units, ("    unit: mm\n", ""), "unit")]
        for check, (old, new), kind in cases:
            with self.subTest(check=check.__name__, kind=kind):
                self.assertIn(kind, {f["kind"] for f in check(self.variant(old, new), {})})

    def test_zero_difference_is_missing_data(self):
        with self.assertRaises(MissingData):
            report.gci_values(1.5, 1.333, 6.0, 6.0, 5.9)

    def test_steps_done(self):
        self.assertEqual(steps.done(REPORT), 4)
        self.assertEqual([steps.required("ANA", k) for k in ("SRR", "PDR", "CDR")], [3, 6, 9])
        self.assertEqual(steps.required("MDL", "CDR"), 0)


class StepChecks(unittest.TestCase):
    def test_types_and_sender_gvp(self):
        self.assertEqual(step.types(STEP), {"3D モデル", "2D 図面（AP242）"})
        sent = step.gvp(STEP)
        self.assertIsNotNone(sent["volume"])
        self.assertIsNone(sent["area"])

    def test_syntax_clean_and_broken(self):
        self.assertEqual(sfa.step_syntax(STEP, {}), [])
        with tempfile.TemporaryDirectory() as tmp:
            lines = STEP.read_text(encoding="latin-1").splitlines()
            i = next(n for n, line in enumerate(lines) if line.startswith("#10="))
            lines[i] = lines[i].rstrip(";")
            broken = Path(tmp) / "broken.stp"
            broken.write_text("\n".join(lines), encoding="latin-1")
            self.assertIn("error", {f["kind"] for f in sfa.step_syntax(broken, {})})

    def test_schema(self):
        with tempfile.TemporaryDirectory() as tmp:
            ap214 = Path(tmp) / "ap214.stp"
            ap214.write_text(STEP.read_text(encoding="latin-1").replace(
                "AP242_MANAGED_MODEL_BASED_3D_ENGINEERING_MIM_LF", "AUTOMOTIVE_DESIGN", 1), encoding="latin-1")
            self.assertEqual(step.types(ap214), {"3D モデル"})


class ShapeChecks(unittest.TestCase):
    def test_nist_ctc_01(self):
        self.assertEqual(shape.brep(STEP, {}), [])
        self.assertEqual({f["kind"] for f in shape.freecad_bop(STEP, {})}, {"CurveOnSurfaceMode"})
        self.assertEqual({f["kind"] for f in shape.geom_quality(STEP, GEOM)}, {"G-ED-FG"})
        # この部品の面の広がりの最小は、測ると 7.07 mm である
        self.assertTrue(shape.geom_quality(STEP, {"thresholds": {"G-SU-TI": 7.1}}))
        self.assertEqual(shape.gvp_mass(STEP, {}), [])
        self.assertEqual(shape.gvp_centroid(STEP, {}), [])

    def test_gvp_mismatch(self):
        with tempfile.TemporaryDirectory() as tmp:
            copy = Path(tmp) / "moved.stp"
            shutil.copy(STEP, copy)
            text = copy.read_text(encoding="latin-1")
            copy.write_text(text.replace("VOLUME_MEASURE(14644822.6361138)", "VOLUME_MEASURE(15000000.0)"),
                            encoding="latin-1")
            self.assertEqual({f["kind"] for f in shape.gvp_mass(copy, {})}, {"volume"})


class ValidationChecks(unittest.TestCase):
    """送り手の検証用のプロパティー n_s と、実体から数え直した n_r を比べる（cad/formalization.md の gvp-assembly、pmi）。"""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()

    def tearDown(self):
        self.tmp.cleanup()

    def test_owner(self):
        # NIST の部品の幾何公差とデータムは、参照をたどると、どれも部品の形状（PRODUCT_DEFINITION_SHAPE）に着く
        model = part21.entities(STEP)
        pmi_items = [n for n, parts in model.items() if validation._is_tolerance(parts) or "DATUM" in parts]
        self.assertTrue(pmi_items)
        self.assertNotIn(None, {validation.owner(model, n) for n in pmi_items})

    def variant(self, old="", new="", extra=""):
        text = STEP.read_text(encoding="latin-1")
        if old:
            text = text.replace(old, new, 1)
        head, end, tail = text.rpartition("ENDSEC;")
        path = Path(self.tmp.name) / "variant.stp"
        path.write_text(head + extra + end + tail, encoding="latin-1")
        return path

    def test_counts(self):
        # NIST の CTC 01 は、表 22 の 6 個の数を書く。数え直した値は全て一致する
        self.assertEqual(validation.pmi(STEP, {}), [])
        changed = self.variant("'number of geometric tolerances',6.", "'number of geometric tolerances',7.")
        self.assertEqual([f["kind"] for f in validation.pmi(changed, {})], ["number of geometric tolerances"])

    def test_datum_references(self):
        model = part21.entities(STEP)
        self.assertEqual(validation.datum_references(model, 21), "A,B,C")
        prop = ("#900001=PROPERTY_DEFINITION('pmi validation property','',#21);"
                "#900002=REPRESENTATION('',(#900003),#4269);"
                "#900003=DESCRIPTIVE_REPRESENTATION_ITEM('datum references','{}');"
                "#900004=PROPERTY_DEFINITION_REPRESENTATION(#900001,#900002);")
        self.assertEqual(validation.pmi(self.variant(extra=prop.format("A,B,C")), {}), [])
        self.assertEqual([f["kind"] for f in validation.pmi(self.variant(extra=prop.format("A,C,B")), {})],
                         ["datum references"])

    def test_children(self):
        with self.assertRaises(MissingData):
            validation.gvp_assembly(STEP, {})
        prop = ("#900001=PROPERTY_DEFINITION('assembly validation property','',#900010);"
                "#900002=REPRESENTATION('number of children',(#900003),#4269);"
                "#900003=INTEGER_REPRESENTATION_ITEM('number of children',{}.);"
                "#900004=PROPERTY_DEFINITION_REPRESENTATION(#900001,#900002);"
                "#900005=NEXT_ASSEMBLY_USAGE_OCCURRENCE('1','','',#900010,#900011,$);"
                "#900006=NEXT_ASSEMBLY_USAGE_OCCURRENCE('2','','',#900010,#900012,$);")
        self.assertEqual(validation.gvp_assembly(self.variant(extra=prop.format(2)), {}), [])
        self.assertEqual(len(validation.gvp_assembly(self.variant(extra=prop.format(3)), {})), 1)


class DrawingChecks(unittest.TestCase):
    """2D 図面の ψ_286 と ψ_2D=3D（cad/drawing.md）。"""

    def test_ap242_links(self):
        # CTC 01 の 23 個の表示は、全て意味の PMI に結び付き、表 18 の型も合う
        self.assertEqual(drawing.drawing_ap242(STEP, {}), [])
        with tempfile.TemporaryDirectory() as tmp:
            copy = Path(tmp) / "renamed.stp"
            text = STEP.read_text(encoding="latin-1")
            copy.write_text(text.replace("REPRESENTATION_ITEM('diameter dimension')", "REPRESENTATION_ITEM('flatness')", 1),
                            encoding="latin-1")
            self.assertEqual({f["kind"] for f in drawing.drawing_ap242(copy, {})}, {"型"})

    def test_classes(self):
        with self.assertRaises(MissingData):
            drawing.drawing_ap242(STEP, {"psi": "286"})
        self.assertEqual(drawing.CLASS.findall("Ø20 H7/g6、M6、R5"), [("H", "7"), ("g", "6")])

    def test_dxf_matches_step(self):
        # 図面の 8 個の寸法の値は、CTC 01 の意味の寸法の値の多重集合と同じである
        self.assertEqual(drawing.paired_step(DXF).resolve(), STEP.resolve())
        self.assertEqual(drawing.drawing_dxf(DXF, {}), [])
        self.assertEqual(drawing.drawing_dxf(DXF, {"psi": "286", "classes": ["H7"]}), [])


class MeshChecks(unittest.TestCase):
    """mesh-count と mesh-quality。tetra.inp は正四面体 1 個で、mesh-report.qmd がその数を挙げる。"""

    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.dir = Path(self.tmp.name)

    def tearDown(self):
        self.tmp.cleanup()

    def copy(self, report_old="", report_new="", inp_old="", inp_new=""):
        shutil.copy(FIX / "tetra.inp", self.dir / "tetra.inp")
        report = (FIX / "mesh-report.qmd").read_text(encoding="utf-8")
        (self.dir / "mesh-report.qmd").write_text(report.replace(report_old, report_new, 1) if report_old else report,
                                                 encoding="utf-8")
        if inp_old:
            inp = self.dir / "tetra.inp"
            inp.write_text(inp.read_text(encoding="utf-8").replace(inp_old, inp_new, 1), encoding="utf-8")
        return self.dir / "tetra.inp"

    def test_count(self):
        self.assertEqual(mesh.mesh_count(FIX / "tetra.inp", {}), [])
        wrong = self.copy('nodes: "4"', 'nodes: "5"')
        self.assertEqual([f["kind"] for f in mesh.mesh_count(wrong, {})], ["nodes"])

    def test_quality(self):
        bounds = {"tetra4": {"aspect_ratio": [1, 3], "scaled_jacobian": [0.5, 1]}}
        self.assertEqual(mesh.mesh_quality(FIX / "tetra.inp", {"bounds": bounds, "negative": True}), [])
        tight = {"tetra4": {"aspect_ratio": [None, 0.9]}}
        self.assertEqual([f["kind"] for f in mesh.mesh_quality(FIX / "tetra.inp", {"bounds": tight})], ["aspect_ratio"])
        with self.assertRaises(MissingData):
            mesh.mesh_quality(FIX / "tetra.inp", {"bounds": {"hexa8": {"aspect_ratio": [1, 4]}}})
        # 出典に値のない族の規則（bounds が空）は、どのメッシュでも所見を出さない
        self.assertEqual(mesh.mesh_quality(FIX / "tetra.inp", {"bounds": {}}), [])

    def test_inverted(self):
        # 節点 2 と 3 を入れ替えると、要素が裏返り、積分点のヤコビアンが負になる
        inverted = self.copy(inp_old="1, 1, 2, 3, 4", inp_new="1, 1, 3, 2, 4")
        self.assertIn("negative", {f["kind"] for f in mesh.mesh_quality(inverted, {"negative": True})})
