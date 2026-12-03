"""Isabelle のアダプターの試験 I1〜I8（docs/waiso-auth/software/languages-isabelle.md「試験の設計」）。

I1〜I6 は、この端末の Isabelle2026 を実行する。Isabelle がない端末では飛ばす。1 件に数十秒かかる。
"""
import json
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from waiso_for_software import adapters
from waiso_for_software.adapters import ToolMissing, isabelle
from waiso_for_software.formats import sarif


def _have_isabelle():
    try:
        isabelle.Isabelle()
        return True
    except ToolMissing:
        return False


class IsabelleProject(unittest.TestCase):
    """ROOT（session W = HOL + theories A）、A.thy、comparator.json のプロジェクト。"""

    def setUp(self):
        self.root = Path(tempfile.mkdtemp())
        self.out = self.root.parent / f"{self.root.name}-out"

    def tearDown(self):
        shutil.rmtree(self.root, ignore_errors=True)
        shutil.rmtree(self.out, ignore_errors=True)

    def project(self, body, options=""):
        (self.root / "ROOT").write_text(f"session W = HOL +{options}\n  theories\n    A\n", encoding="utf-8")
        (self.root / "A.thy").write_text(f"theory A\n  imports Main\nbegin\n{body}\nend\n", encoding="utf-8")
        (self.root / "comparator.json").write_text(
            json.dumps({"session": "W", "theorem_names": ["A.t"], "permitted_axioms": []}), encoding="utf-8")

    def rules(self, quantity="proof"):
        report = adapters.produce("isabelle", self.root, self.out, only={quantity})
        return sorted({(r.rule, Path(r.file).name if "/" in r.file or "\\" in r.file else r.file)
                       for r in sarif(report[quantity])})


@unittest.skipUnless(_have_isabelle(), "Isabelle がない")
class ProofTest(IsabelleProject):
    def test_i1_passing(self):
        self.project('lemma t: "1 + 1 = (2::nat)" by simp')
        self.assertEqual(self.rules(), [])

    def test_i2_failing(self):
        self.project('lemma t: "1 + 1 = (3::nat)" by simp')
        self.assertEqual(self.rules(), [("カーネルのチェックの失敗", "ROOT"), ("定理がない", "A.t")])

    def test_i3_sorry(self):
        self.project('lemma t: "1 + 1 = (3::nat)" sorry')
        self.assertEqual(self.rules(), [("カーネルのチェックの失敗", "ROOT"), ("定理がない", "A.t")])

    def test_i4_sorry_with_quick_and_dirty(self):
        self.project('lemma t: "1 + 1 = (3::nat)" sorry', options=" options [quick_and_dirty]")
        self.assertEqual(self.rules(), [("sorry", "A.t"), ("証明を省く設定", "ROOT")])

    def test_i5_oops(self):
        self.project('lemma t: "1 + 1 = (2::nat)" oops')
        self.assertEqual(self.rules(), [("定理がない", "A.t")])
        self.assertIn(("oops", "A.thy"), self.rules("lint"))

    def test_i6_axiom_not_permitted(self):
        self.project('axiomatization where ax: "False"\nlemma t: "1 = (2::nat)" using ax by simp')
        self.assertIn(("許可にない公理", "A.thy"), self.rules())


class MissingTest(IsabelleProject):
    def test_i8_tool_missing(self):
        self.project('lemma t: "1 + 1 = (2::nat)" by simp')
        with mock.patch.object(adapters.tools, "find", side_effect=FileNotFoundError("isabelle がない")):
            report = adapters.produce("isabelle", self.root, self.out, only={"lint", "type", "proof"})
        self.assertTrue(all(str(v).startswith("ツールがない") for v in report.values()), report)


class ParseTest(unittest.TestCase):
    def test_messages_and_oracles(self):
        log = ('Output (line 4 of "/tmp/WAISO_Check/Check_0.thy"):\noracles:\n  skip_proof\n'
               'Error (line 2 of "/tmp/A.thy"):\nUndefined fact\n')
        self.assertEqual(isabelle.oracles(log, 0), {"skip_proof"})
        self.assertIsNone(isabelle.oracles(log, 1))
        self.assertEqual([m[0] for m in isabelle.messages(log)], ["Output", "Error"])

    def test_cygwin_path(self):
        self.assertEqual(isabelle.cygwin("D:/Programs/x"), "/cygdrive/d/Programs/x")


if __name__ == "__main__":
    unittest.main()
