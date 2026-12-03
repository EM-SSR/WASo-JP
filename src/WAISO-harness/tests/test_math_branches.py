"""waiso_for_math の、情報不足になる分岐、外部のツールがないときの分岐、管理システムへの接続の試験。"""
import json
import tempfile
import textwrap
import unittest
from pathlib import Path
from unittest import mock

import waiso_for_math.checks  # noqa: F401  検査を登録する
from waiso_auth import thresholds
from waiso_auth.checks import MissingData, registry
from waiso_for_math import digits, grammar, plugin, runner, statements
from waiso_for_math.checks import formal, numbers

MATHML_NS = 'xmlns="http://www.w3.org/1998/Math/MathML"'


class BranchesTest(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp())

    def file(self, name, text):
        path = self.dir / name
        path.write_text(textwrap.dedent(text), encoding="utf-8")
        return path

    def test_correlated_and_missing_uncertainty(self):
        path = self.file("u.qmd", """\
        ---
        type: 不確かさの評価
        uncertainty:
          - {id: r, y: "6.000", uc: "0.036", model: "a*b", correlated: true, inputs: [{name: a, x: "2", u: "0.01"}]}
        ---
        """)
        rows = registry()["math-uncertainty"](path, {})
        self.assertEqual([(r["kind"], r.get("z")) for r in rows], [("combined", "情報不足")])
        with self.assertRaises(MissingData):
            registry()["math-uncertainty"](self.file("e.qmd", "---\ntype: 不確かさの評価\n---\n"), {})

    def test_recompute_branches(self):
        record = self.file("n.json", json.dumps({"computations": [
            {"id": "c1", "expr": "a", "inputs": {"a": "1"}, "value": "1", "datatype": "decimal64", "op": "add"},
            {"id": "c2", "expr": "sqrt(a) * 2", "inputs": {"a": "2"}, "value": "2.8284271247461903"}]}))
        rows = registry()["math-recompute"](record, {})
        self.assertEqual([(r["kind"], r.get("z")) for r in rows], [("mismatch-op", "情報不足")])
        with self.assertRaises(MissingData):
            registry()["math-recompute"](self.file("x.json", "{}"), {})

    def test_composite_error_judged_with_artifact_threshold(self):
        def record(value):
            return self.file("c.json", json.dumps({"computations": [
                {"id": "c", "expr": "sqrt(a) * 2", "inputs": {"a": "2"}, "value": value, "datatype": "binary64"}]}))

        def doc(written, value):
            record(value)
            return self.file("d.qmd", f"""\
            ---
            type: 定式化のドキュメント
            thresholds:
              WT-17: {{value: 1.0e-12, written: {written}}}
            results:
              WT-17: {{value: 0, records: [c.json], evaluated: 2026-11-28T12:00:00}}
            ---
            """)

        # 成果物に書いた v = 0 と、記録から計算した v̂ の差を許す幅
        params = {"threshold": "artifact", "compare": "<=", "tolerance": 1.0e-15}
        check = registry()["math-recompute"]
        self.assertFalse(thresholds.judge("WT-17", doc("2026-11-28T10:00:00", "2.8284271247461903"), params, check)[0])
        self.assertTrue(thresholds.judge("WT-17", doc("2026-11-28T10:00:00", "2.8300000"), params, check)[0])
        self.assertTrue(thresholds.judge("WT-17", doc("2026-11-28T13:00:00", "2.8284271247461903"), params, check)[0])
        with self.assertRaises(MissingData):
            check(self.file("e.qmd", "---\ntype: 定式化のドキュメント\n---\n"), {"records": [self.file("o.json", json.dumps(
                {"computations": [{"id": "c", "op": "add"}]}))]})

    def test_zero_value_and_digits(self):
        self.assertEqual(numbers.composite_error([{"value": "0"}], [{"f": "0"}]), 0)
        self.assertEqual(numbers.composite_error([{"value": "1"}], [{"f": "0"}]), numbers.Decimal("Infinity"))
        with self.assertRaises(MissingData):
            digits.decimal("abc")

    def test_z_without_fuzz_and_stage_names(self):
        path = self.file("z.zed", "\\begin{zed}\n[NAME]\n\\end{zed}\n")
        with mock.patch.object(runner, "fuzz", return_value=None):
            rows = registry()["math-z"](path, {})
        self.assertEqual({r.get("z") for r in rows}, {"情報不足"})
        self.assertEqual(formal.stage_of("Unknown character"), "lexical-error")
        self.assertEqual(formal.stage_of("\\begin{schema} without \\end"), "mark-up-error")
        self.assertEqual(formal.stage_of("Identifier x is not declared"), "type-error")

    def test_ebnf_syntax_errors(self):
        for text in ("", "a 'x' ;", "a = ( 'x' ;", "a = 'x' ; @"):
            with self.subTest(text=text), self.assertRaises(grammar.EbnfError):
                grammar.parse(text)
        g = grammar.parse("a = b - c ;\nb = 'x' ;\n")
        self.assertIn("定義がない", grammar.exception_problem(g, g.exceptions[0][1]))
        self.assertIsNone(grammar.exception_problem(grammar.parse("a = 2 * 'x' , [ b ] ;\nb = { 'y' } ;"), {"b"}))

    def test_mathml_branches(self):
        broken = self.file("b.mml", "<math")
        self.assertEqual([r["kind"] for r in registry()["math-mathml"](broken, {})], ["not-well-formed"])
        ok = self.file("ok.mml", f"<math {MATHML_NS}><mi>x</mi></math>")
        with mock.patch.object(runner, "schema", return_value=None):
            rows = registry()["math-mathml"](ok, {})
        self.assertEqual([(r["kind"], r.get("z")) for r in rows], [("schema", "情報不足")])
        invalid = self.file("i.mml", f"<math {MATHML_NS}><notmathml/></math>")
        self.assertIn("schema", [r["kind"] for r in registry()["math-mathml"](invalid, {})])

    def test_theorems_missing_fields(self):
        with self.assertRaises(MissingData):
            registry()["math-theorems"](self.file("t.qmd", "---\ntype: 定理と証明の対応の記録\n---\n"), {})
        record = self.file("r.qmd", "---\ntype: 定理と証明の対応の記録\ndocuments: [d.qmd]\nproject: lean\nproof: p.sarif\n---\n")
        (self.dir / "lean").mkdir()
        with self.assertRaises(MissingData):
            registry()["math-theorems"](record, {})

    def test_theorems_in_a_formulation_document(self):
        doc = "---\ntype: 定式化のドキュメント\n---\n\n::: {#thm-one}\n文。\n:::\n"
        (self.dir / "alone").mkdir()
        alone = self.file("alone/d.qmd", doc)
        self.assertEqual([r["kind"] for r in registry()["math-theorems"](alone, {})], ["no-record"])
        listed = self.file("d.qmd", doc)
        self.file("r.qmd", "---\ntype: 定理と証明の対応の記録\ndocuments: [d.qmd]\nproject: lean\nproof: p.sarif\n"
                           "theorems:\n  - {label: thm-one, lean: A.one}\n---\n")
        # 記録が見付かると、記録の判定を使う。この記録の project に comparator.json がないので、その行の z が情報不足になる
        found = registry()["math-theorems"](listed, {})
        self.assertEqual([(r["kind"], r.get("z")) for r in found], [("no-formal-proof", "情報不足")])

    def test_statements_and_tools_missing(self):
        with mock.patch("shutil.which", return_value=None), self.assertRaises(MissingData):
            statements.stmt(self.dir, "x")
        with self.assertRaises(MissingData):
            statements.split(self.file("n.qmd", "本文だけ\n"))
        with self.assertRaises(ValueError):
            statements.approve(self.file("r.qmd", "---\ntheorems: []\n---\n"), "thm-x", "試験")
        with mock.patch.object(runner, "tool", return_value=None):
            self.assertIsNone(runner.fuzz(self.dir / "z.zed"))
            with self.assertRaises(MissingData):
                runner.mathml.__wrapped__("x")

    def test_plugin_paths(self):
        self.file("d.qmd", "---\ntype: 定式化のドキュメント\n---\n\n::: {#thm-a}\n文。\n:::\n")
        record = self.file("r.qmd", "---\ntype: 定理と証明の対応の記録\ndocuments: [d.qmd]\nproject: lean\nproof: p.sarif\n"
                                    "theorems:\n  - {label: thm-a, lean: A.a}\n---\n")
        rel = str(record.relative_to(plugin.REPO)) if plugin.REPO in record.parents else str(record)
        with mock.patch.object(statements, "stmt", return_value="A.a : True"):
            rows = plugin.api_get("/api/waiso-for-math/statements", f"record={rel}")
            self.assertEqual((rows[0]["label"], rows[0]["stmt"]), ("thm-a", "A.a : True"))
            approved = plugin.api_post("/api/waiso-for-math/statements/approve", {"record": rel, "label": "thm-a"})
        self.assertEqual(approved["status"], "承認")
        self.assertEqual(thresholds.header(record)["theorems"][0]["statement_sha256"], statements.digest("A.a : True"))
        self.assertIsNone(plugin.api_get("/api/waiso-for-math/other", ""))
        self.assertIsNone(plugin.api_post("/api/waiso-for-math/other", {}))
        self.assertEqual((plugin.handlers(), plugin.hook_notes("x", {})), ({}, []))
        self.assertIsNotNone(plugin.gui_file("views.js"))
        self.assertIsNone(plugin.gui_file("../plugin.py"))


if __name__ == "__main__":
    unittest.main()
