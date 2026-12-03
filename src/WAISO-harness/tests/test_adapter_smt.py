"""SMT のアダプターの試験 S1〜S7（docs/waiso-auth/software/languages-smt.md「試験の設計」）。

S1〜S4 は、この端末の Z3、cvc5、Ethos を実行する。ツールがない端末では飛ばす。
"""
import json
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from waiso_for_software import adapters
from waiso_for_software.adapters import ToolMissing, smt
from waiso_for_software.formats import sarif

# 主張の否定の閉じた文。nlqsat は自由な定数を持つ文に unknown を返すので、declare-const を使わない。
# 順に ∀x. x² ≥ 0（真）、∀x. x² > 0（x = 0 で偽）、∀x. x ≤ 0（偽）
NONNEGATIVE_SQUARE = "(assert (not (forall ((x Real)) (>= (* x x) 0.0))))"
POSITIVE_SQUARE = "(assert (not (forall ((x Real)) (> (* x x) 0.0))))"
NONPOSITIVE = "(assert (not (forall ((x Real)) (<= x 0.0))))"


def _have(*tools):
    try:
        for tool in tools:
            adapters.locate(*tool)
        return True
    except ToolMissing:
        return False


class SmtProject(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp())
        self.out = self.root / "out"
        (self.root / "comparator.json").write_text(json.dumps({"theorem_names": ["t"]}), encoding="utf-8")

    def tearDown(self):
        shutil.rmtree(self.root, ignore_errors=True)

    def claim(self, negation):
        text = f"(set-logic NRA)\n{negation}\n(check-sat)\n"
        (self.root / "t.smt2").write_text(text, encoding="utf-8")

    def rules(self, solver):
        report = adapters.produce(solver, self.root, self.out, only={"proof"})
        return [(r.rule, r.level) for r in sarif(report["proof"])]


@unittest.skipUnless(_have(smt.Z3_SOLVER), "Z3 がない")
class Z3Test(SmtProject):
    def test_s1_passing(self):
        self.claim(NONNEGATIVE_SQUARE)
        self.assertEqual(self.rules("z3"), [])

    def test_s2_undecided(self):
        self.claim(POSITIVE_SQUARE)
        self.assertEqual(self.rules("z3"), [("決定できない", "error")])

    def test_s7_missing_input(self):
        self.assertEqual(self.rules("z3"), [("入力がない", "error")])


@unittest.skipUnless(_have(smt.CVC5_SOLVER, smt.ETHOS, smt.CPC), "cvc5 か Ethos がない")
class Cvc5Test(SmtProject):
    def test_s3_passing_with_checked_certificate(self):
        self.claim(NONNEGATIVE_SQUARE)
        self.assertEqual(self.rules("cvc5"), [])

    def test_s4_counterexample(self):
        self.claim(NONPOSITIVE)
        self.assertEqual(self.rules("cvc5"), [("反例", "error")])


class ConvTest(SmtProject):
    def native(self, item):
        path = self.root / "cvc5-proof.json"
        path.write_text(json.dumps({"t": item}), encoding="utf-8")
        return path

    def test_s5_trust_step_is_a_warning(self):
        target = smt.conv_cvc5(self.native({"input": True, "response": "unsat", "ethos": "incomplete"}),
                               self.root / "proof.sarif")
        self.assertEqual([(r.rule, r.level) for r in sarif(target)], [("trust のステップ", "warning")])

    def test_rejected_certificate(self):
        target = smt.conv_cvc5(self.native({"input": True, "response": "unsat", "ethos": None}),
                               self.root / "proof.sarif")
        self.assertEqual([r.rule for r in sarif(target)], ["証明書のチェックの失敗"])

    def test_s6_tool_missing(self):
        self.claim(NONNEGATIVE_SQUARE)
        with mock.patch.object(adapters.tools, "find", side_effect=FileNotFoundError("ない")):
            for solver in ("z3", "cvc5"):
                report = adapters.produce(solver, self.root, self.out, only={"proof"})
                self.assertTrue(str(report["proof"]).startswith("ツールがない"), report)

    def test_response_and_proof_body(self):
        self.assertEqual(smt.response("unsat\n(\n"), "unsat")
        self.assertIsNone(smt.response("(error \"x\")\n"))
        self.assertEqual(smt.proof_body("unsat\n(\n(step a)\n)\n"), "(step a)")


if __name__ == "__main__":
    unittest.main()
