"""waiso_for_math の 8 個の検査の試験（design.md「試験の設計」）。入力は試験の中で作る。

math-symbols は LaTeXML、math-z の段の判定は fuzz、math-theorems は lake が要る。ないときは、その試験を飛ばす。
"""
import json
import shutil
import tempfile
import textwrap
import unittest
from pathlib import Path

import waiso_for_math.checks  # noqa: F401  検査を登録する
from waiso_auth import artifact
from waiso_auth.checks import registry
from waiso_for_math import NUMERIC, RECORD_KEYS, runner

LEAN = Path(__file__).resolve().parent / "fixtures" / "software" / "lean"
MATHML_NS = 'xmlns="http://www.w3.org/1998/Math/MathML"'


class MathChecksTest(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp())

    def file(self, name, text):
        path = self.dir / name
        path.write_text(textwrap.dedent(text), encoding="utf-8")
        return path

    def kinds(self, name, path, params=None):
        """判定の値を情報不足にした行を除いた、違反の行の kind。"""
        return sorted(r["kind"] for r in registry()[name](path, params or {}) if r.get("z") != "情報不足")

    @unittest.skipUnless(runner.tool("strawberry-perl", "perl", "site", "bin", "latexmlmath"), "LaTeXML がない")
    def test_symbols(self):
        self.file("table.qmd", "---\ntype: 記号表\nsymbols:\n  y: 幅\n---\n")
        bad = self.file("bad.qmd", "---\ntype: 定式化のドキュメント\nsymbol_tables: [table.qmd]\nsymbols:\n  y: 長さ\n---\n\n$x + y$\n")
        self.assertEqual(self.kinds("math-symbols", bad), ["duplicate-symbol", "undefined-symbol"])
        ok = self.file("ok.qmd", "---\ntype: 定式化のドキュメント\nsymbols:\n  x: 長さ\n  y: 幅\n---\n\n$x + \\sin y$\n")
        self.assertEqual(self.kinds("math-symbols", ok), [])
        # 規則の functions は、既定の関数の名前に追加する。\sin は、functions にない規則でも未定義の記号にならない
        self.assertEqual(self.kinds("math-symbols", ok, {"functions": ["lg"]}), [])

    def test_log(self):
        bad = self.file("log.qmd", "---\ntype: 定式化のドキュメント\n---\n\n$\\log x$ と $\\log_{10} x$\n")
        self.assertEqual(self.kinds("math-log", bad), ["log-base", "log-name"])
        self.assertEqual(self.kinds("math-log", self.file("ok.qmd", "---\ntype: 定式化のドキュメント\n---\n\n$\\lg x$\n")), [])

    def uncertainty(self, y, uc):
        return self.file("unc.qmd", f"""\
        ---
        type: 不確かさの評価
        uncertainty:
          - {{id: area, quantity: 面積, unit: m2, y: "{y}", uc: "{uc}", model: "a*b", correlated: false,
              inputs: [{{name: a, x: "2", u: "0.01"}}, {{name: b, x: "3", u: "0.01"}}]}}
        ---
        """)

    def test_uncertainty(self):
        self.assertEqual(self.kinds("math-uncertainty", self.uncertainty("6.000", "0.036")), [])
        self.assertEqual(self.kinds("math-uncertainty", self.uncertainty("1.234", "0.0123")),
                         ["combined", "digits", "rounding"])
        self.assertNotIn("digits", self.kinds("math-uncertainty", self.uncertainty("1.234", "0.0123"), {"max_digits": 3}))

    def test_recompute(self):
        def record(value):
            return self.file("num.json", json.dumps({"computations": [
                {"id": "c1", "expr": "a + b", "inputs": {"a": "0.1", "b": "0.2"}, "value": value,
                 "datatype": "binary64", "op": "add"}]}))
        self.assertEqual(self.kinds("math-recompute", record("0.3")), [])
        self.assertEqual(self.kinds("math-recompute", record("0.30000000000000004")), ["mismatch-op"])
        # 規則の kappa は、規則が受け持つ演算を決める。add を受け持たない規則（WT-15）は、この行を判定しない
        self.assertEqual(self.kinds("math-recompute", record("0.30000000000000004"), {"kappa": {"sin": 0.75}}), [])
        self.assertEqual(self.kinds("math-recompute", record("0.30000000000000004"), {"kappa": {"add": 0.5}}),
                         ["mismatch-op"])

    def test_z_nfc(self):
        self.assertEqual(self.kinds("math-z", self.file("ok.zed", "[NAME]\n")), [])
        self.assertEqual(self.kinds("math-z", self.file("bad.zed", "[NAME]\nx : e\u0301\n")), ["not-nfc"])

    @unittest.skipUnless(runner.tool("fuzz", "src", "fuzz.exe"), "fuzz がない")
    def test_z_with_fuzz(self):
        ok = self.file("ok.zed", "\\begin{zed}\n[NAME]\n\\end{zed}\n")
        self.assertEqual(self.kinds("math-z", ok), [])
        bad = self.file("bad.zed", "\\begin{zed}\n[NAME\n\\end{zed}\n")
        self.assertEqual(self.kinds("math-z", bad), ["syntax-error"])

    def test_ebnf(self):
        self.assertEqual(self.kinds("math-ebnf", self.file("ok.ebnf", "a = 'x', b ;\nb = 'y' | 'z' ;\n")), [])
        cycle = self.file("cycle.ebnf", "a = b - c ;\nb = 'x' ;\nc = c, 'x' ;\n")
        self.assertEqual(self.kinds("math-ebnf", cycle), ["exception"])
        self.assertEqual(self.kinds("math-ebnf", self.file("open.ebnf", "a = 'x'\n")), ["syntax-error"])

    def test_mathml(self):
        self.assertEqual(self.kinds("math-mathml", self.file("ok.mml", f"<math {MATHML_NS}><mi>x</mi></math>")), [])
        bad = self.file("bad.mml", "<math><merror><mtext>x</mtext></merror></math>")
        self.assertIn("namespace", self.kinds("math-mathml", bad))
        self.assertIn("merror", self.kinds("math-mathml", self.file("err.mml", f"<math {MATHML_NS}><merror><mtext>x</mtext></merror></math>")))

    def test_types(self):
        from waiso_for_neuralware import records

        self.assertEqual(RECORD_KEYS, records.COMMON)
        numeric = self.file("n.json", json.dumps({"computations": []}))
        evaluation = self.file("e.json", json.dumps({**{k: "x" for k in RECORD_KEYS}, "computations": []}))
        self.assertEqual(set(artifact.types(numeric)) & {NUMERIC}, {NUMERIC})
        self.assertNotIn(NUMERIC, artifact.types(evaluation))


@unittest.skipUnless(shutil.which("lake"), "lake がない")
class TheoremsTest(unittest.TestCase):
    def test_statement_changed_after_approval(self):
        from waiso_for_math import statements
        from waiso_for_software import formats

        work = Path(tempfile.mkdtemp())
        project = work / "lean"
        shutil.copytree(LEAN, project, ignore=shutil.ignore_patterns(".lake"))
        formats.write_sarif(work / "proof.sarif", "lean", [{"rule": "sorryAx", "file": "Calc.add_comm'", "line": 1,
                                                          "level": "error", "message": "sorry"}])
        (work / "doc.qmd").write_text("---\ntype: 定式化のドキュメント\n---\n\n::: {#thm-em}\n排中律。\n:::\n\n"
                                      "::: {#thm-comm}\n加法の交換法則。\n:::\n", encoding="utf-8")
        record = work / "thm.qmd"
        record.write_text("---\ntype: 定理と証明の対応の記録\ndocuments: [doc.qmd]\nproject: lean\nproof: proof.sarif\n"
                          "theorems:\n  - {label: thm-em, lean: Calc.em'}\n  - {label: thm-comm, lean: Calc.add_comm'}\n---\n",
                          encoding="utf-8")
        check = registry()["math-theorems"]
        self.assertEqual(sorted(r["kind"] for r in check(record, {})), ["not-approved", "proof-rejected"])
        statements.approve(record, "thm-em", "試験")
        self.assertEqual([r["kind"] for r in check(record, {})], ["proof-rejected"])
        source = project / "Calc.lean"
        source.write_text(source.read_text(encoding="utf-8").replace("(p : Prop) : p ∨ ¬p", "(p : Prop) : ¬p ∨ p")
                          .replace("Classical.em p", "(Classical.em p).symm"), encoding="utf-8")
        self.assertEqual(sorted(r["kind"] for r in check(record, {})), ["proof-rejected", "statement-changed"])


if __name__ == "__main__":
    unittest.main()
