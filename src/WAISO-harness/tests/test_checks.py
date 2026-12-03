"""強いルールの検査を、違反を入れた例と違反のない例で確かめる（docs/waiso/bootstrap.md のフェーズ 3）。

実行：src/WAISO-harness で `python -m unittest discover tests`。KiCad 9 が要る。
"""
import shutil
import tempfile
import unittest
from pathlib import Path
from typing import ClassVar

from waiso_auth.checks import document, requirement
from waiso_for_pcb.checks import conductor, kicad, refdes

FIX = Path(__file__).parent / "fixtures"
SKIDL_COPY = {"lib_symbol_mismatch": "SKiDL が回路図に埋め込む記号の写しは、ライブラリーの記号と字面が違う"}


def write(text, suffix=".qmd"):
    with tempfile.NamedTemporaryFile("w", suffix=suffix, delete=False, encoding="utf-8") as f:
        f.write(text)
    return f.name


class Erc(unittest.TestCase):
    def test_power_flag_missing(self):
        kinds = {f["kind"] for f in kicad.erc(FIX / "led.kicad_sch", {"exclude": SKIDL_COPY})}
        self.assertEqual(kinds, {"power_pin_not_driven"})

    def test_exclusion_needs_reason(self):
        with self.assertRaises(ValueError):
            kicad.erc(FIX / "led.kicad_sch", {"exclude": {"lib_symbol_mismatch": ""}})


class Drc(unittest.TestCase):
    def run_on(self, name, params):
        with tempfile.TemporaryDirectory() as tmp:
            board = Path(tmp) / name
            shutil.copy(FIX / name, board)
            return kicad.drc(board, params)

    def test_outline(self):
        self.assertEqual({f["kind"] for f in self.run_on("board-no-outline.kicad_pcb", {})}, {"invalid_outline"})
        self.assertEqual(self.run_on("board-outline.kicad_pcb", {}), [])

    def test_rules_file(self):
        rules = conductor.rules([{"name": "POWER", "current": 1.0, "rise": 10, "copper_oz": 1}])
        self.assertIn("(constraint track_width (min 0.3mm))", kicad.write_rules(rules))
        self.assertEqual(self.run_on("board-outline.kicad_pcb", {"rules": rules}), [])

    def test_designer_rules_kept(self):
        own = '(version 1)\n(rule "designer" (constraint clearance (min 0.2mm)))\n'
        rules = conductor.rules([{"name": "POWER", "current": 1.0, "rise": 10, "copper_oz": 1}])
        merged = kicad.merge_rules(own, kicad.write_rules(rules))
        self.assertEqual(merged.count("(version 1)"), 1)
        self.assertLess(merged.index('"designer"'), merged.index('"幅 POWER"'))
        with tempfile.TemporaryDirectory() as tmp:
            board = Path(tmp) / "board-outline.kicad_pcb"
            shutil.copy(FIX / board.name, board)
            board.with_suffix(".kicad_dru").write_text(own, encoding="utf-8")
            self.assertEqual(kicad.drc(board, {"rules": rules}), [])
            self.assertEqual(board.with_suffix(".kicad_dru").read_text(encoding="utf-8"), own)


class Conductor(unittest.TestCase):
    def test_width(self):
        # 1 A、10 ℃、1 oz の外層で約 0.30 mm（約 12 mil）
        self.assertAlmostEqual(conductor.min_width_mm(1.0, 10, 1), 0.30, delta=0.01)

    def test_missing_parameter(self):
        found = conductor.check("netclasses", {"netclasses": [{"name": "POWER", "current": 1}]})
        self.assertEqual({f["message"] for f in found}, {"ネットクラス POWER に rise がない。",
                                                         "ネットクラス POWER に copper_oz がない。"})


class Refdes(unittest.TestCase):
    def test_classes(self):
        self.assertEqual(refdes.check(FIX / "led.net", {"classes": ["RA", "PG", "XD"]}), [])
        kinds = {f["kind"] for f in refdes.check(FIX / "led.net", {"classes": ["RA", "XD"]})}
        self.assertEqual(kinds, {"class"})

    def test_duplicate_and_format(self):
        net = write('(export (components (comp (ref "RA1")) (comp (ref "RA1")) (comp (ref "R_1"))))', ".net")
        self.assertEqual({f["kind"] for f in refdes.check(net, {})}, {"duplicate", "format"})


class Document(unittest.TestCase):
    def test_titleblock(self):
        ok = write("---\ntitle: 回路図\nidentification_number: D-1\n---\n本文\n")
        self.assertEqual(document.titleblock(ok, {"fields": ["title", "identification_number"]}), [])
        bad = write("---\ntitle: 回路図\n---\n本文\n")
        self.assertEqual(len(document.titleblock(bad, {"fields": ["title", "identification_number"]})), 1)

    def test_doctype(self):
        path = write("---\ndocument_type: 回路図\n---\n")
        self.assertEqual(document.doctype(path, {"types": ["回路図"]}), [])
        self.assertEqual(len(document.doctype(path, {"types": ["部品表"]})), 1)


class Requirement(unittest.TestCase):
    PARAMS: ClassVar[dict] = {"id_pattern": r"REQ-\d+", "endings": ("なければならない", "とする"), "weak_words": ["適切に"]}

    def test_clean(self):
        path = write("- REQ-1：電源の電圧は 5 V とする。\n")
        self.assertEqual(requirement.check(path, self.PARAMS), [])

    def test_violations(self):
        path = write("- REQ-1：電源は適切に設計する。\n- REQ-1：基板は 2 層とする。\n")
        kinds = {f["kind"] for f in requirement.check(path, self.PARAMS)}
        self.assertEqual(kinds, {"duplicate", "ending", "candidate"})


if __name__ == "__main__":
    unittest.main()
