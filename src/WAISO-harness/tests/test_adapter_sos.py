"""SOS の証明書のアダプターの試験 Q1〜Q6（docs/waiso-auth/software/languages-sos.md「試験の設計」）。

Q7（Python がない）は、検査器がハーネスと同じ Python の中で動くので成立しない。
"""
import json
import shutil
import tempfile
import unittest
from pathlib import Path

from waiso_for_software import adapters
from waiso_for_software.formats import sarif

BASIS = [[0], [1]]
SQUARE_PLUS_ONE = [[[2], "1"], [[0], "1"]]


class SosTest(unittest.TestCase):
    def setUp(self):
        self.root = Path(tempfile.mkdtemp())
        (self.root / "comparator.json").write_text(json.dumps({"theorem_names": ["t"]}), encoding="utf-8")

    def tearDown(self):
        shutil.rmtree(self.root, ignore_errors=True)

    def judge(self, f=SQUARE_PLUS_ONE, q=(("1", "0"), ("0", "1")), text=None):
        if text is None:
            text = json.dumps({"vars": ["x"], "f": f, "g": [],
                               "sigma": [{"mult": 0, "basis": BASIS, "Q": [list(r) for r in q]}]})
        if text is not False:
            (self.root / "t.sos").write_text(text, encoding="utf-8")
        report = adapters.produce("sos", self.root, self.root / "out", only={"proof"})
        return [(r.rule, r.message) for r in sarif(report["proof"])]

    def test_q1_passing(self):
        self.assertEqual(self.judge(), [])

    def test_q2_not_positive_semidefinite(self):
        found = self.judge(f=[[[2], "1"], [[1], "4"], [[0], "1"]], q=(("1", "2"), ("2", "1")))
        self.assertEqual(found, [("半正定値でない行列", "j = 0、ピボット k = 2")])

    def test_q3_identity_mismatch(self):
        found = self.judge(q=(("1", "0"), ("0", "2")))
        self.assertEqual([rule for rule, _ in found], ["恒等式の不一致"])
        self.assertIn("[2]", found[0][1])

    def test_q4_not_symmetric(self):
        self.assertEqual([rule for rule, _ in self.judge(q=(("1", "1"), ("0", "1")))], ["対称でない行列"])

    def test_q5_unreadable(self):
        text = json.dumps({"vars": ["x"], "f": SQUARE_PLUS_ONE, "sigma": [{"mult": 0, "basis": [[0]], "Q": [["x"]]}]})
        self.assertEqual([rule for rule, _ in self.judge(text=text)], ["証明書を読み込めない"])

    def test_q6_missing_certificate(self):
        self.assertEqual([rule for rule, _ in self.judge(text=False)], ["入力がない"])

    def test_multiplier_term_uses_the_hypothesis(self):
        # x ≥ 0 ⇒ x³ ≥ 0：x³ = g_1 · x²（g_1 = x、z = (x)、Q = (1)）
        text = json.dumps({"vars": ["x"], "f": [[[3], "1"]], "g": [[[[1], "1"]]],
                           "sigma": [{"mult": 1, "basis": [[1]], "Q": [["1"]]}]})
        self.assertEqual(self.judge(text=text), [])


if __name__ == "__main__":
    unittest.main()
