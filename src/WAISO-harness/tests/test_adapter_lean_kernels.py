"""Lean の独立なカーネルのアダプターの試験 L1〜L7（docs/waiso-auth/software/languages-lean.md「独立なカーネル」）。

lake と、ソースからビルドした lean4lean を実行する。ない端末では飛ばす。lean4lean は標準のライブラリーもチェックするので、1 件に数分かかる。
L7（.olean を読み込めない）は、ソースからビルドした lean4lean で解決したので、ツールチェーンの lean4lean を使わないことを試験する。
"""
import json
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from waiso_for_software import adapters
from waiso_for_software.adapters import ToolMissing, lean_kernels
from waiso_for_software.formats import sarif


def _have_lean4lean():
    try:
        adapters.locate(*lean_kernels.LEAN4LEAN)
        adapters.require("lake")
        return True
    except ToolMissing:
        return False


class LeanProject(unittest.TestCase):
    """lakefile.toml、W.lean（import W.A）、W/A.lean、comparator.json のプロジェクト。"""

    def setUp(self):
        self.root = Path(tempfile.mkdtemp())
        (self.root / "W").mkdir()
        (self.root / "lean-toolchain").write_text("leanprover/lean4:v4.36.0\n", encoding="utf-8")
        (self.root / "lakefile.toml").write_text('name = "w"\ndefaultTargets = ["W"]\n[[lean_lib]]\nname = "W"\n',
                                                 encoding="utf-8")
        (self.root / "W.lean").write_text("import W.A\n", encoding="utf-8")

    def tearDown(self):
        shutil.rmtree(self.root, ignore_errors=True)

    def project(self, body, names=("t",)):
        (self.root / "W" / "A.lean").write_text(body, encoding="utf-8")
        (self.root / "comparator.json").write_text(
            json.dumps({"theorem_names": list(names), "permitted_axioms": []}), encoding="utf-8")

    def rules(self, tool):
        report = adapters.produce(tool, self.root, self.root / "out", only={"proof"})
        return sorted({(r.rule, r.file) for r in sarif(report["proof"])})


@unittest.skipUnless(_have_lean4lean(), "lake か lean4lean がない")
class KernelTest(LeanProject):
    def test_l1_passing(self):
        self.project("theorem t : 1 + 1 = 2 := rfl\n")
        for tool in ("nanoda", "lean4lean"):
            self.assertEqual(self.rules(tool), [], tool)

    def test_l2_failing(self):
        self.project("theorem t : 1 + 1 = 3 := rfl\n")
        self.assertIn(("カーネルのチェックの失敗", "lakefile"), self.rules("nanoda"))

    def test_l3_sorry(self):
        self.project("theorem t : 1 + 1 = 3 := by sorry\n")
        self.assertIn(("sorryAx", "t"), self.rules("nanoda"))

    def test_l4_axiom_not_permitted(self):
        self.project("axiom ax : False\ntheorem t : 1 = 2 := ax.elim\n")
        self.assertIn(("許可にない公理", "t"), self.rules("nanoda"))

    def test_l5_missing_theorem(self):
        self.project("theorem t : 1 + 1 = 2 := rfl\n", names=("u",))
        self.assertEqual(self.rules("nanoda"), [("エクスポートの失敗", "u")])


class MissingTest(LeanProject):
    def test_l6_tool_missing(self):
        self.project("theorem t : 1 + 1 = 2 := rfl\n")
        with mock.patch.object(adapters, "require", side_effect=ToolMissing("lake がない")):
            report = adapters.produce("nanoda", self.root, self.root / "out", only={"proof"})
        self.assertTrue(str(report["proof"]).startswith("ツールがない"), report)

    def test_l7_uses_the_lean4lean_built_from_source(self):
        self.assertTrue(all("lean4lean-src" in p for p in lean_kernels.LEAN4LEAN[2]))


class ParseTest(unittest.TestCase):
    def test_leaves_drop_module_prefixes(self):
        self.assertEqual(lean_kernels.leaves(["W", "W.A", "W.B", "V"]), ["W.A", "W.B", "V"])

    def test_names_build_dotted_strings(self):
        rows = [{"in": 1, "str": {"pre": 0, "str": "W"}}, {"in": 2, "str": {"pre": 1, "str": "ax"}},
                {"in": 3, "num": {"pre": 2, "i": 7}}]
        self.assertEqual(lean_kernels.names(rows), {0: "", 1: "W", 2: "W.ax", 3: "W.ax.7"})


if __name__ == "__main__":
    unittest.main()
