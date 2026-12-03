"""定理の枝ごとの文と承認の試験（docs/waiso-auth/math/design-branches-tests.md、変更 H6）。

枝ごとの 5 件（承認済み、未承認、文の変更、証明なし、証明の却下）を 9 個の枝の種類で実行し、共通の C-2〜C-15 を実行する。
C-1 は test_math.py の test_statement_changed_after_approval である。ツールがない系統の試験は飛ばす。
"""
import json
import shutil
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import waiso_for_math.checks  # noqa: F401  読み込むと検査が登録される
from waiso_auth.checks import MissingData, registry
from waiso_for_math import plugin, statements
from waiso_for_math.checks import theorems
from waiso_for_math.printers import smt as smt_printer
from waiso_for_math.printers import sos as sos_printer
from waiso_for_software import adapters, formats
from waiso_for_software.adapters import ToolMissing, isabelle, rocq

FIXTURES = Path(__file__).parent / "fixtures"
BRANCH_FIXTURES = FIXTURES / "math" / "branches"


def _available(check):
    try:
        check()
        return True
    except ToolMissing:
        return False


HAVE = {"lean": _available(lambda: adapters.require("lake")),
        "rocq": _available(lambda: adapters.locate(*rocq.ROCQ)),
        "isabelle": _available(isabelle.Isabelle), "smt": True, "sos": True}


def _replace(path, old, new):
    path.write_text(path.read_text(encoding="utf-8").replace(old, new), encoding="utf-8")


# 系統 → （入力のディレクトリー、宣言の名前、文を変えるソースのファイル、変更の前の文字列、後の文字列）
FAMILIES = {
    "lean": (FIXTURES / "software" / "lean", "Calc.add_zero", "Calc.lean", "(n : Nat) : n + 0 = n", "(m : Nat) : m + 0 = m"),
    "rocq": (BRANCH_FIXTURES / "rocq", "W.A.t", "A.v", "1 + 1 = 2", "2 = 1 + 1"),
    "isabelle": (BRANCH_FIXTURES / "isabelle", "A.t", "A.thy", '"1 + 1 = (2::nat)"', '"(2::nat) = 1 + 1"'),
    "smt": (BRANCH_FIXTURES / "smt", "t", "t.smt2", "(>= (* x x) 0.0)", "(>= (* x x x x) 0.0)"),
    "sos": (BRANCH_FIXTURES / "sos", "t", "t.sos", '[[0], "1"]]', '[[0], "2"]]'),
}
BRANCH_FAMILY = {"lean": "lean", "lean4lean": "lean", "nanoda": "lean", "geocoq": "rocq", "rocq-qe": "rocq",
                 "rocq": "rocq", "isabelle": "isabelle", "z3": "smt", "cvc5": "smt", "sos": "sos"}
DOCUMENT = "---\ntype: 定式化のドキュメント\n---\n\n::: {#thm-a}\n定理 A。\n:::\n\n::: {#thm-b}\n定理 B。\n:::\n"


class Workspace:
    """一時のディレクトリーに、ドキュメント、系統ごとのプロジェクトの写し、SARIF、記録を作る。"""

    def __init__(self):
        self.dir = Path(tempfile.mkdtemp())
        (self.dir / "doc.qmd").write_text(DOCUMENT, encoding="utf-8")

    def project(self, family):
        target = self.dir / family
        if not target.exists():
            shutil.copytree(FAMILIES[family][0], target, ignore=shutil.ignore_patterns(".lake", "*.vo*", "*.glob"))
        return target

    def sarif(self, branch, results=()):
        path = self.dir / f"{branch}.sarif"
        formats.write_sarif(path, branch, list(results))
        return path

    def record(self, rows, head_extra=""):
        lines = [f"  - {json.dumps(r, ensure_ascii=False)}" for r in rows]
        path = self.dir / "thm.qmd"
        path.write_text("---\ntype: 定理と証明の対応の記録\ndocuments: [doc.qmd]\n" + head_extra
                        + "theorems:\n" + "\n".join(lines) + "\n---\n本文。\n", encoding="utf-8")
        return path

    def row(self, branch, label="thm-a", name=None):
        family = BRANCH_FAMILY[branch]
        self.project(family)
        return {"label": label, "branch": branch, "name": name or FAMILIES[family][1], "project": family,
                "proof": f"{branch}.sarif"}

    def change_statement(self, family):
        _, _, source, old, new = FAMILIES[family]
        _replace(self.dir / family / source, old, new)

    def close(self):
        shutil.rmtree(self.dir, ignore_errors=True)


def kinds(record):
    """thm-a の行の（枝、kind、z）。"""
    found = []
    for f in registry()["math-theorems"](record, {}):
        if f["value"] == "thm-a":
            branch = f["message"].split("の枝 ")[1].split(" ")[0]
            found.append((branch, f["kind"], f.get("z")))
    return sorted(found)


class BranchCases(unittest.TestCase):
    """枝ごとの 5 件。"""

    def setUp(self):
        self.work = Workspace()

    def tearDown(self):
        self.work.close()

    def run_cases(self, branch):
        family = BRANCH_FAMILY[branch]
        name = FAMILIES[family][1]
        self.work.sarif(branch)
        record = self.work.record([self.work.row(branch)])
        with self.subTest(branch=branch, case="未承認"):
            self.assertEqual(kinds(record), [(branch, "not-approved", None)])
        with self.subTest(branch=branch, case="承認済み"):
            statements.approve(record, "thm-a", "試験", branch)
            self.assertEqual(kinds(record), [])
        with self.subTest(branch=branch, case="証明なし"):
            other = self.work.dir / "other.qmd"
            shutil.copy(self.work.record([self.work.row(branch, name="WAISO.missing")]), other)
            self.assertEqual(kinds(other), [(branch, "no-formal-proof", None)])
            record = self.work.record([self.work.row(branch)])
            statements.approve(record, "thm-a", "試験", branch)
        with self.subTest(branch=branch, case="証明の却下"):
            self.work.sarif(branch, [{"rule": "sorryAx", "file": name, "line": 1, "level": "error", "message": "x"}])
            self.assertEqual(kinds(record), [(branch, "proof-rejected", None)])
            self.work.sarif(branch)
        with self.subTest(branch=branch, case="文の変更"):
            self.work.change_statement(family)
            self.assertEqual(kinds(record), [(branch, "statement-changed", None)])

    def test_each_branch(self):
        for branch, family in BRANCH_FAMILY.items():
            if not HAVE[family]:
                continue
            self.work.close()
            self.work = Workspace()
            self.run_cases(branch)


class CommonCases(unittest.TestCase):
    def setUp(self):
        self.work = Workspace()

    def tearDown(self):
        self.work.close()

    @unittest.skipUnless(HAVE["lean"] and HAVE["rocq"], "lake か Rocq がない")
    def test_c2_one_accepted_and_one_unapproved_branch(self):
        self.work.sarif("lean")
        self.work.sarif("geocoq")
        record = self.work.record([self.work.row("lean"), self.work.row("geocoq")])
        statements.approve(record, "thm-a", "試験", "lean")
        self.assertEqual(kinds(record), [("geocoq", "not-approved", None)])

    def test_c3_theorem_without_rows(self):
        self.work.sarif("z3")
        record = self.work.record([self.work.row("z3")])
        found = [f["kind"] for f in registry()["math-theorems"](record, {}) if f["value"] == "thm-b"]
        self.assertEqual(found, ["no-record"])

    @unittest.skipUnless(HAVE["lean"], "lake がない")
    def test_c4_missing_tool_is_insufficient_only_for_its_branch(self):
        self.work.sarif("lean")
        self.work.sarif("geocoq")
        record = self.work.record([self.work.row("lean"), {**self.work.row("geocoq"), "status": "承認",
                                                            "statement_sha256": "0"}])
        statements.approve(record, "thm-a", "試験", "lean")
        with mock.patch.object(rocq, "build", side_effect=ToolMissing("rocq がない")):
            self.assertEqual(kinds(record), [("geocoq", "statement-changed", "情報不足")])

    def test_c5_to_c7_malformed_rows(self):
        self.work.sarif("z3")
        z3 = self.work.row("z3")
        for rows in ([z3, z3], [{**z3, "branch": "coq"}], [{**z3, "lean": "x"}]):
            with self.subTest(rows=rows), self.assertRaises(MissingData):
                registry()["math-theorems"](self.work.record(rows), {})

    def test_c8_smt_statement_ignores_comments_options_and_names(self):
        plain = "(set-logic NRA)\n(assert (not (forall ((x Real)) (>= (* x x) 0.0))))\n(check-sat)\n"
        noisy = ("; 主張の否定\n(set-option :produce-proofs true)\n(set-logic   NRA)\n"
                 "(assert (! (not (forall ((x Real))\n   (>= (* x x) 0.0))) :named goal))\n(check-sat)\n")
        self.assertEqual(smt_printer.statement(plain), smt_printer.statement(noisy))

    def test_c9_last_assert_must_be_a_negation(self):
        with self.assertRaises(MissingData):
            smt_printer.statement("(set-logic NRA)\n(assert (forall ((x Real)) (>= (* x x) 0.0)))\n(check-sat)\n")

    def test_c10_sos_statement_ignores_term_order_and_duplicates(self):
        one = {"vars": ["x"], "f": [[[2], "1"], [[1], "2"], [[0], "1"]], "g": []}
        two = {"vars": ["x"], "f": [[[0], "1"], [[1], "1"], [[2], "1"], [[1], "1"]], "g": []}
        self.assertEqual(sos_printer.statement(one), sos_printer.statement(two))

    def test_c11_get_elements_have_branch_name_and_error(self):
        self.work.sarif("z3")
        record = self.work.record([self.work.row("z3"), {**self.work.row("sos"), "name": "missing"}])
        elements = plugin.statement_rows(str(record))
        self.assertTrue(all({"branch", "name", "error"} <= set(e) for e in elements))
        self.assertTrue(any(e["error"] for e in elements if e["branch"] == "sos"))

    def test_c12_changed_digest_is_refused_and_record_is_kept(self):
        self.work.sarif("z3")
        record = self.work.record([self.work.row("z3")])
        before = record.read_text(encoding="utf-8")
        with self.assertRaises(ValueError):
            plugin.api_post("/api/waiso-for-math/statements/approve",
                            {"record": str(record), "label": "thm-a", "branch": "z3", "sha256": "0" * 64})
        self.assertEqual(record.read_text(encoding="utf-8"), before)

    @unittest.skipUnless(HAVE["lean"], "lake がない")
    def test_c13_old_record_without_branch(self):
        self.work.project("lean")
        self.work.sarif("lean")
        record = self.work.record([{"label": "thm-a", "lean": FAMILIES["lean"][1]}],
                                  head_extra="project: lean\nproof: lean.sarif\n")
        plugin.api_post("/api/waiso-for-math/statements/approve", {"record": str(record), "label": "thm-a"})
        self.assertEqual(kinds(record), [])

    def test_c14_approval_keeps_body_and_other_rows(self):
        self.work.sarif("z3")
        self.work.sarif("sos")
        record = self.work.record([self.work.row("z3"), self.work.row("sos")])
        statements.approve(record, "thm-a", "試験", "z3")
        self.assertTrue(record.read_text(encoding="utf-8").endswith("---\n本文。\n"))
        rows = {r["branch"]: r for r in theorems.thresholds.header(record)["theorems"]}
        self.assertNotIn("status", rows["sos"])
        self.assertEqual(rows["z3"]["status"], "承認")

    @unittest.skipUnless(HAVE["lean"] and HAVE["rocq"], "lake か Rocq がない")
    def test_c15_project_failure_rejects_only_its_branch(self):
        self.work.sarif("lean", [{"rule": theorems.KERNEL, "file": "lakefile", "line": 1, "level": "error", "message": "x"}])
        self.work.sarif("geocoq")
        record = self.work.record([self.work.row("lean"), self.work.row("geocoq")])
        self.assertEqual(kinds(record), [("geocoq", "not-approved", None), ("lean", "proof-rejected", None)])


if __name__ == "__main__":
    unittest.main()
