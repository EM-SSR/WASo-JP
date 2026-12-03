"""Rocq のアダプターの試験 R1〜R8（docs/waiso-auth/software/languages-rocq.md「試験の設計」）。

R1〜R6 は、この端末の Rocq Platform を実行する。Rocq がない端末では飛ばす。
"""
import json
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from waiso_for_software import adapters
from waiso_for_software.adapters import ToolMissing, rocq
from waiso_for_software.formats import sarif


def _have_rocq():
    try:
        adapters.locate(*rocq.ROCQ)
        return True
    except ToolMissing:
        return False


class RocqProject(unittest.TestCase):
    """A.v、_CoqProject（-Q . W）、comparator.json の 1 ファイルのプロジェクト。"""

    def setUp(self):
        self.root = Path(tempfile.mkdtemp())
        self.out = self.root / "out"
        (self.root / "_CoqProject").write_text("-Q . W\nA.v\n", encoding="utf-8")

    def tearDown(self):
        shutil.rmtree(self.root, ignore_errors=True)

    def project(self, source, names=("W.A.t",), spec=True):
        (self.root / "A.v").write_text(source, encoding="utf-8")
        if spec:
            (self.root / "comparator.json").write_text(
                json.dumps({"theorem_names": list(names), "permitted_axioms": []}), encoding="utf-8")

    def proof(self):
        report = adapters.produce("rocq", self.root, self.out, only={"proof"})
        return report["proof"]

    def rules(self, path):
        return sorted((r.rule, r.file) for r in sarif(path))


@unittest.skipUnless(_have_rocq(), "Rocq Platform がない")
class ProofTest(RocqProject):
    def test_r1_passing_proof(self):
        self.project("Theorem t : 1 + 1 = 2. Proof. reflexivity. Qed.\n")
        self.assertEqual(self.rules(self.proof()), [])

    def test_r2_failing_proof(self):
        self.project("Theorem t : 1 + 1 = 3. Proof. reflexivity. Qed.\n")
        self.assertEqual(self.rules(self.proof()), [("カーネルのチェックの失敗", "W.A.t"),
                                                    ("カーネルのチェックの失敗", "_CoqProject"),
                                                    ("カーネルのチェックの失敗", "_CoqProject")])

    def test_r3_admitted(self):
        self.project("Theorem t : forall n, n + 0 = n. Proof. Admitted.\n")
        self.assertEqual(self.rules(self.proof()), [("Admitted", "W.A.t")])

    def test_r4_axiom_not_permitted(self):
        self.project("Axiom ax : False.\nTheorem t : 1 = 2. Proof. destruct ax. Qed.\n")
        results = sarif(self.proof())
        self.assertEqual([(r.rule, r.file) for r in results], [("許可にない公理", "W.A.t")])
        self.assertIn("ax", results[0].message)

    def test_r5_unchecked_declaration(self):
        self.project("#[bypass_check(guard)] Fixpoint f (n : nat) : nat := f n.\n"
                     "Theorem t : f 0 = f 0. Proof. reflexivity. Qed.\n")
        self.assertEqual(self.rules(self.proof()), [("チェックを外した宣言", "W.A.t")])

    def test_r6_missing_theorem(self):
        self.project("Theorem t : 1 + 1 = 2. Proof. reflexivity. Qed.\n", names=("W.A.u",))
        self.assertEqual(self.rules(self.proof()), [("カーネルのチェックの失敗", "W.A.u")])


class MissingTest(RocqProject):
    def test_r7_tool_missing(self):
        self.project("Theorem t : 1 + 1 = 2. Proof. reflexivity. Qed.\n")
        with mock.patch.object(adapters.tools, "find", side_effect=FileNotFoundError("rocq がない")):
            report = adapters.produce("rocq", self.root, self.out, only={"lint", "type", "proof"})
        self.assertTrue(all(str(v).startswith("ツールがない") for v in report.values()), report)

    def test_r8_comparator_missing(self):
        self.project("Theorem t : 1 + 1 = 2. Proof. reflexivity. Qed.\n", spec=False)
        report = adapters.produce("rocq", self.root, self.out, only={"proof"})
        self.assertTrue(str(report["proof"]).startswith("ツールがない"), report)


class ParseTest(unittest.TestCase):
    def test_assumptions_of_closed_axioms_and_unchecked(self):
        self.assertEqual(rocq.assumptions(None), (None, set()))
        self.assertEqual(rocq.assumptions("Closed under the global context\n"), (set(), set()))
        self.assertEqual(rocq.assumptions("Axioms:\nax : False\n"), ({"ax"}, set()))
        self.assertEqual(rocq.assumptions("Axioms:\nf is assumed to be guarded.\n"), (set(), {"f"}))

    def test_module_uses_the_deepest_binding(self):
        root = Path(tempfile.mkdtemp())
        try:
            (root / "_CoqProject").write_text("-Q . W\n-R sub W.S\nsub/B.v\nA.v\n", encoding="utf-8")
            project = rocq.Project(root)
            self.assertEqual(project.module("A.v"), "W.A")
            self.assertEqual(project.module("sub/B.v"), "W.S.B")
        finally:
            shutil.rmtree(root, ignore_errors=True)


if __name__ == "__main__":
    unittest.main()
