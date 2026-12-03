"""Software のプロファイルの試験。判定 judge_ω は手で書いた共通の形式で、アダプターは Python の小さなプロジェクトで確かめる。

アダプターの試験は uv が必要である。ほかの 4 言語のアダプターは、ツールの導入をユーザーが決めた後に足す。
"""
import json
import shutil
import tempfile
import unittest
from pathlib import Path

import waiso_for_software.checks  # noqa: F401  検査を登録する
from waiso_auth.checks import MissingData, registry

FIX = Path(__file__).parent / "fixtures" / "software"
RECORD = """---
type: 重要度の分類の記録
sources: [src]
components:
  - {id: ui, language: python, units: [src/ui], c0: D, c: D, status: 承認, interferes: [core],
     thresholds: {lint: 0, type: 0, written: 2026-01-01}}
  - {id: core, language: python, units: [src/core], c0: B, c: B, status: 承認, interferes: [],
     thresholds: {lint: 1, type: 0, written: 2026-01-01}}
---
"""
LCOV = "SF:src/core/a.py\nLF:10\nLH:10\nBRF:4\nBRH:3\nend_of_record\nSF:src/ui/b.py\nLF:4\nLH:1\nend_of_record\n"


def sarif(results):
    return json.dumps({"version": "2.1.0", "runs": [{"tool": {"driver": {"name": "t"}}, "results": [
        {"ruleId": r, "level": lv, "message": {"text": r}, "properties": props,
         "locations": [{"physicalLocation": {"artifactLocation": {"uri": f}, "region": {"startLine": 1}}}]}
        for r, lv, f, props in results]}]})


class Judge(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.root = Path(self.tmp.name)
        for f in ("src/core/a.py", "src/ui/b.py"):
            (self.root / f).parent.mkdir(parents=True, exist_ok=True)
            (self.root / f).write_text("x = 1\n", encoding="utf-8")
        (self.root / "components.qmd").write_text(RECORD, encoding="utf-8")
        self.check = registry()

    def tearDown(self):
        self.tmp.cleanup()

    def write(self, name, text):
        path = self.root / "out" / name
        path.parent.mkdir(exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path

    def test_crit_inherits_the_class_of_the_component_it_can_break(self):
        # ui（D）は core（B）の故障を起こせるので、c(ui) = B。記録の D は違反である（ECSS-Q-ST-80C 6.2.2.10）
        rows = self.check["sw-crit"](self.root / "components.qmd", {})
        self.assertEqual([(r["location"], r["value"]) for r in rows], [("ui", "B")])

    def test_coverage_uses_the_inherited_class(self):
        # 分類 B の既定は 1。core は判定 3/4 で違反、ui は命令 1/4 で違反（ui も c = B になる）
        info = self.write("coverage.info", LCOV)
        dec = self.check["sw-cov-dec"](info, {"defaults": {"A": 1, "B": 1}})
        stmt = self.check["sw-cov-stmt"](info, {"defaults": {"A": 1, "B": 1}})
        self.assertEqual([r["location"] for r in dec], ["core"])
        self.assertEqual([(r["location"], r["value"]) for r in stmt], [("ui", "0.2500")])

    def test_component_missing_from_lcov_has_zero_coverage(self):
        # ui のソースが LCOV に 1 行もないので、ui の網羅率は 0 で、しきい値 1 を下回る
        info = self.write("coverage.info", "SF:src/core/a.py\nLF:10\nLH:10\nend_of_record\n")
        rows = self.check["sw-cov-stmt"](info, {"defaults": {"A": 1, "B": 1}})
        self.assertEqual([(r["location"], r["value"]) for r in rows], [("ui", "0")])

    def test_other_languages_are_not_judged_by_this_lcov(self):
        # 記録に javascript の web を足す。Python の LCOV では web を判定せず、JavaScript の LCOV では Python を判定しない
        (self.root / "src" / "web").mkdir()
        (self.root / "src" / "web" / "c.js").write_text("let x = 1;\n", encoding="utf-8")
        record = RECORD.replace("components:\n", "components:\n  - {id: web, language: javascript, units: [src/web], c0: D, c: D, "
                                "status: 承認, interferes: [], thresholds: {stmt: 0.5, dec: 0.5, written: 2026-01-01}}\n")
        (self.root / "components.qmd").write_text(record, encoding="utf-8")
        py = self.check["sw-cov-stmt"](self.write("coverage.info", LCOV), {"defaults": {"A": 1, "B": 1}})
        self.assertNotIn("web", [r["location"] for r in py])
        js = self.check["sw-cov-stmt"](self.write("js.info", "SF:src/web/c.js\nLF:2\nLH:1\nend_of_record\n"), {})
        self.assertEqual(js, [])

    def test_same_day_threshold_needs_a_time(self):
        from waiso_auth.thresholds import before

        self.assertFalse(before("2026-11-25", "2026-11-25T10:00:00"))
        self.assertTrue(before("2026-11-25T09:00:00", "2026-11-25T10:00:00"))
        self.assertTrue(before("2026-11-24", "2026-11-25"))

    def test_lint_counts_against_the_threshold_written_by_the_record(self):
        path = self.write("lint.sarif", sarif([("E1", "warning", "src/core/a.py", {}),
                                               ("E2", "note", "src/ui/b.py", {})]))
        # core の θ_lint は 1 なので 1 件は合格。ui の note は数えない
        self.assertEqual(self.check["sw-lint"](path, {}), [])

    def test_missing_threshold_is_missing_data(self):
        info = self.write("coverage.info", LCOV)
        with self.assertRaises(MissingData):
            self.check["sw-cov-stmt"](info, {"defaults": {"A": 1}})

    def test_complexity_and_proof(self):
        path = self.write("x.sarif", sarif([("cyclomatic", "note", "src/core/a.py", {"complexity": 11}),
                                            ("sorryAx", "error", "src/core/a.py", {})]))
        self.assertEqual([r["value"] for r in self.check["sw-complexity"](path, {"max": 10})], ["11"])
        self.assertEqual([r["kind"] for r in self.check["sw-proof"](path, {})], ["sorryAx"])

    def test_trace_gaps(self):
        path = self.write("trace.qmd", "---\ntype: トレース行列\ntrace:\n  requirements: [R1, R2]\n  design: [D1]\n"
                                       "  code: [c1, c2]\n  tests: [T1]\n  links: [[R1, D1], [D1, c1], [R1, T1]]\n"
                                       "  justified: [c2]\n---\n")
        rows = self.check["sw-trace"](path, {})
        self.assertEqual(sorted(r["value"] for r in rows), ["R2", "R2"])

    def test_component_map(self):
        (self.root / "src" / "loose.py").write_text("y = 2\n", encoding="utf-8")
        rows = self.check["sw-component-map"](self.root / "components.qmd", {})
        self.assertEqual([r["location"] for r in rows], ["src/loose.py"])


@unittest.skipIf(shutil.which("uv") is None, "uv がない")
class PythonAdapter(unittest.TestCase):
    def test_produces_common_formats_and_judges(self):
        from waiso_for_software.adapters import produce

        with tempfile.TemporaryDirectory() as tmp:
            project = Path(tmp) / "python"
            shutil.copytree(FIX / "python", project)
            report = produce("python", project, project / "out")
            self.assertTrue(report["proof"].startswith("⊥"))
            check = registry()
            self.assertEqual(check["sw-test"](project / "out" / "test.xml", {}), [])
            # 試験は safe_div の b == 0 の枝を通らない：命令 5/6、判定 1/2
            stmt = check["sw-cov-stmt"](project / "out" / "coverage.info", {"defaults": {"A": 1, "B": 1}})
            self.assertEqual([r["value"] for r in stmt], ["0.8333"])
            with self.assertRaises(MissingData):
                check["sw-cov-mcdc"](project / "out" / "coverage.info", {"defaults": {"A": 1}})


class JavaScriptAdapter(unittest.TestCase):
    """node を呼ばない部分（ソースの集め方、LCOV の直し方、NODE_PATH）。node の実行は WASo-JP harness の gui の試験で確かめる。"""

    def setUp(self):
        from waiso_for_software.adapters import javascript
        self.js = javascript
        self.tmp = tempfile.TemporaryDirectory()
        self.project = Path(self.tmp.name)
        for f in ("app.js", "lib/m.mjs", "tests/a.test.mjs", "out/x.js", "node_modules/p/i.js"):
            (self.project / f).parent.mkdir(parents=True, exist_ok=True)
            (self.project / f).write_text("let a = 1;\nlet b = 2;\n", encoding="utf-8")

    def tearDown(self):
        self.tmp.cleanup()

    def test_sources_leave_out_tests_output_and_packages(self):
        names = [p.relative_to(self.project.resolve()).as_posix() for p in self.js.sources(self.project, self.project / "out")]
        self.assertEqual(names, ["app.js", "lib/m.mjs"])

    def test_fix_lcov_makes_paths_absolute_and_adds_unloaded_files(self):
        files = self.js.sources(self.project, self.project / "out")
        fixed = self.js.fix_lcov("SF:app.js\nDA:1,1\nLF:2\nLH:1\nend_of_record\n", self.project, files)
        self.assertIn(f"SF:{(self.project / 'app.js').resolve().as_posix()}", fixed)
        self.assertIn(f"SF:{(self.project / 'lib' / 'm.mjs').resolve().as_posix()}\nDA:1,0\nDA:2,0\nLF:2\nLH:0", fixed)

    def test_node_path_comes_from_the_package_list(self):
        from unittest import mock
        self.assertIsNone(self.js.node_env(self.project))
        (self.project / "tests" / "npm-packages.txt").write_text("# 説明\njsdom@1.0.0\n", encoding="utf-8")
        with mock.patch.object(self.js.jobs, "npm_package_directory", return_value=Path("cache")) as find:
            env = self.js.node_env(self.project)
        find.assert_called_once_with("jsdom@1.0.0")
        self.assertEqual(env["NODE_PATH"], "cache")


if __name__ == "__main__":
    unittest.main()
