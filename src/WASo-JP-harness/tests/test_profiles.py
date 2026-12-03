"""フェーズ 3 の共通の部分の試験（bootstrap-docs-management-math-design.md「試験の設計」）。

読み込みの順序、ツールの名前、型から決める分野、ログの範囲、作業中に移る条件を試す。
"""
import json
import tempfile
import unittest
from pathlib import Path

from society import censor, plugins, store, tools

ORDER = ["organize", "waiso", "waiso_auth", "waiso_for_docs", "waiso_for_pcb", "waiso_for_cad", "waiso_for_design",
         "waiso_for_software", "waiso_for_neuralware", "waiso_for_management", "waiso_for_math"]


class ProfilesTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        store.connect(Path(tempfile.mkdtemp()) / "state.db")
        plugins.init(store)

    def test_harness_order_follows_tree(self):
        self.assertEqual([package for _, package in plugins.HARNESSES], ORDER)

    def test_tools_are_disjoint(self):
        names = [n for plugin, _ in plugins.PLUGINS for n in plugin.TOOLS]
        self.assertEqual(len(names), len(set(names)))

    def test_domain_of_types(self):
        from waiso_auth import artifact

        self.assertEqual(artifact.domain_of_types({"計画"}), "Docs")
        self.assertEqual(artifact.domain_of_types({"計画", "ソースコード"}), "SW")
        self.assertEqual(artifact.domain_of_types({"WBS", "ソースコード"}), "0")
        self.assertEqual(artifact.lineage("Math"), {"Math", "SW", "Docs"})

    def test_log_range(self):
        self.assertEqual((censor.log_range(1), censor.log_range(32), censor.log_range(33)), ("reviews-1-32", "reviews-1-32", "reviews-33-64"))

    def test_start_refused_until_predecessor_done(self):
        from waiso_for_management import tasks

        session = "s"
        store.insert("sessions", id=session, goal="", started=0)
        first = store.insert("tasks", session=session, title="前", state="未着手", owner="h")
        second = store.insert("tasks", session=session, title="後", state="未着手", owner="h")
        tpl = Path(tempfile.mkdtemp()) / "t.plan.json"
        tpl.write_text(json.dumps({"type": "タスクの計画", "start": "s0", "finish": "f0", "tasks": [
            {"task": "s0", "d": 0}, {"task": "f0", "d": 0}, {"task": str(first), "d": 1}, {"task": str(second), "d": 1}],
            "edges": [{"pred": "s0", "succ": str(first)}, {"pred": str(first), "succ": str(second)},
                      {"pred": str(second), "succ": "f0"}]}), encoding="utf-8")
        tasks.load(session, tpl)
        with self.assertRaises(tools.ToolError):
            tools.t_done(session, "o", second, "作業中")
        tools.t_done(session, "o", first, "完了")
        tools.t_done(session, "o", second, "作業中")

    def test_cycle_is_refused_and_records_kept(self):
        from waiso_for_management import tasks

        tpl = Path(tempfile.mkdtemp()) / "c.plan.json"
        tpl.write_text(json.dumps({"type": "タスクの計画", "start": "a", "finish": "b", "tasks": [
            {"task": "a", "d": 1}, {"task": "b", "d": 1}], "edges": [{"pred": "a", "succ": "b"}, {"pred": "b", "succ": "a"}]}),
            encoding="utf-8")
        before = store.rows("SELECT * FROM task_edges")
        with self.assertRaises(ValueError):
            tasks.load("s", tpl)
        self.assertEqual(store.rows("SELECT * FROM task_edges"), before)


if __name__ == "__main__":
    unittest.main()
