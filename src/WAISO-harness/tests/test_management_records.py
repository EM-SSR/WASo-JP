"""waiso_for_management の記録、テーラリングの表、管理システムへの接続と、検査の情報不足の分岐の試験。

Σ は一時のデータベースに作る。organize と waiso_auth を含む全ての部分を、society.plugins で初期化する。
"""
import json
import tempfile
import textwrap
import unittest
from pathlib import Path
from unittest import mock

from society import plugins, store, tools

from waiso_auth import artifact
from waiso_auth.checks import MissingData, registry
from waiso_for_management import evm, plan, plugin, tailoring, tasks
from waiso_for_management.checks import load, network, wbs

WRITTEN = "2026-11-28T10:00:00"
EVALUATED = "2026-11-28T12:00:00"


def tpl(tasks_, edges, **extra):
    return {"type": "タスクの計画", "start": "s", "finish": "f", "tasks": [{"task": "s", "d": 0}, {"task": "f", "d": 0},
                                                                     *tasks_], "edges": edges, **extra}


def edge(pred, succ, kind="FS", lag=0):
    return {"pred": pred, "succ": succ, "kind": kind, "lag": lag}


class Base(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        store.connect(Path(tempfile.mkdtemp()) / "state.db")
        plugins.init(store)

    def setUp(self):
        self.dir = Path(tempfile.mkdtemp())

    def write(self, name, data):
        path = self.dir / name
        text = data if isinstance(data, str) else json.dumps(data, ensure_ascii=False)
        path.write_text(textwrap.dedent(text), encoding="utf-8")
        return path


class TasksTest(Base):
    def test_load_export_and_view(self):
        session = "rec"
        store.insert("sessions", id=session, goal="", started=0)
        a = store.insert("tasks", session=session, title="前", state="完了", owner="h")
        b = store.insert("tasks", session=session, title="後", state="未着手", owner="h")
        path = self.write("t.plan.json", tpl([{"task": str(a), "d": [1, 2, 3], "resources": {"tokens": [1, 2, 3]},
                                               "budget": 2.3, "account": "w"}, {"task": str(b), "d": 1}],
                                             [edge("s", str(a)), edge(str(a), str(b)), edge(str(b), "f")],
                                             t_star=10, limits={"agents": 20}))
        self.assertIn("2 個", plugin.t_plan(session, "o", path))
        data = json.loads(tasks.export(session).read_text(encoding="utf-8"))
        self.assertEqual({t["task"] for t in data["tasks"]}, {"start", "finish", str(a), str(b)})
        self.assertEqual(data["t_star"], 10)
        self.assertEqual(plugin.start_refusals(session, b), [])
        view = plugin.api_get("/api/waiso-for-management/plan", f"session={session}")
        self.assertEqual(len(view["tasks"]), 4)
        self.assertEqual(plugin.start_refusals(session, 99999), [])

    def test_unknown_task_is_refused(self):
        path = self.write("u.plan.json", tpl([{"task": "77777", "d": 1}], [edge("s", "77777"), edge("77777", "f")]))
        with self.assertRaises(ValueError):
            tasks.load("rec2", path)

    def test_unknown_tool_paths(self):
        self.assertIsNone(plugin.api_get("/api/waiso-for-management/other", ""))
        self.assertIsNone(plugin.api_post("/api/waiso-for-management/other", {}))
        self.assertEqual(plugin.hook_notes("x", {}), [])
        self.assertIsNone(plugin.gui_file("../plugin.py"))
        self.assertIsNotNone(plugin.gui_file("views.js"))
        self.assertIn("waiso_plan", plugin.handlers())


class TailoringTest(Base):
    def project(self, launch):
        root = self.dir / "proj"
        root.mkdir()
        (root / "semp.qmd").write_text(f"---\ntype: SEMP\nparameters:\n  launch: {{value: {launch}, written: {WRITTEN}}}\n---\n",
                                       encoding="utf-8")
        pid = store.insert("org_projects", root=str(root), model="waiso-management")
        store.run("INSERT INTO org_deliverables (project, code, phase, title, path, state) VALUES (?, ?, ?, ?, ?, ?)",
                  pid, "SEMP", "PRR", "SEMP", "semp.qmd", "承認")
        return str(root)

    def test_launch_zero_tailors_out_flight_reviews(self):
        root = self.project(0)
        x = tailoring.values(root, ["SCH"], ["FRR", "PDR"])
        self.assertEqual((x[("SCH", "FRR")], x[("SCH", "PDR")]), (1, 0))
        self.assertEqual(tailoring.adjust(root, {"SCH": {"PDR": "Baseline", "FRR": "Final"}}), {"SCH": {"PDR": "Baseline"}})

    def test_decide_needs_reason_and_overrides(self):
        root = self.project(1)
        with self.assertRaises(ValueError):
            tailoring.decide(root, "SCH", "PDR", 1, "", "人間")
        plugin.api_post("/api/waiso-for-management/tailoring",
                        {"root": root, "code": "SCH", "review": "PDR", "tailored_out": 1, "reason": "日程は別の契約で出す"})
        self.assertEqual(tailoring.values(root, ["SCH"], ["PDR"])[("SCH", "PDR")], 1)
        view = plugin.api_get("/api/waiso-for-management/tailoring", f"root={root}")
        self.assertEqual(len(view["reviews"]), 13)

    def test_no_semp_means_no_tailoring(self):
        self.assertIsNone(tailoring.launch(str(self.dir)))


class EarnedValueTest(Base):
    def tpl_with_actuals(self, written=WRITTEN):
        return self.write("e.plan.json", tpl(
            [{"task": "a", "d": 2, "budget": 10, "state": "完了", "actual": {"end": 3, "cost": 12}},
             {"task": "b", "d": 2, "budget": 10}],
            [edge("s", "a"), edge("a", "b"), edge("b", "f")],
            # EAC = BAC = 20 なので、TCPI = (20 − 10) / (20 − 12) = 1.25、CPI = 10 / 12 で、差は 0.05 を超える
            parameters={"eac": {"value": "BAC", "written": written}},
            results={"WR-11": {"evaluated": EVALUATED}}))

    def test_tpl_values_and_cpi_metric(self):
        path = self.tpl_with_actuals()
        self.assertEqual([r["kind"] for r in registry()["mg-evm"](path, {})], ["tcpi"])
        cpi = registry()["mg-evm"](path, {"metric": "cpi"})
        self.assertAlmostEqual(float(cpi[0]["value"]), 10 / 12, places=6)

    def test_late_parameter(self):
        path = self.tpl_with_actuals(written="2026-11-28T13:00:00")
        self.assertEqual([r["kind"] for r in registry()["mg-evm"](path, {})], ["parameter-late"])

    def test_evm_missing_values(self):
        with self.assertRaises(MissingData):
            registry()["mg-evm"](self.write("c.qmd", "---\ntype: コストと工数の報告\nevm: {BAC: 1}\n---\n"), {})
        with self.assertRaises(MissingData):
            evm.evaluate("__import__('os')", {})
        with self.assertRaises(MissingData):
            evm.evaluate("ACWP +", {"ACWP": 1})
        with self.assertRaises(MissingData):
            evm.values(10, 0, 5, 5, "BAC")
        with self.assertRaises(MissingData):
            evm.values(10, 5, 5, 5, "ACWP")

    def test_jcl_from_document(self):
        doc = "---\ntype: コストの見積りの報告\nresults:\n  WR-14: {{value: {v}}}\n---\n"
        self.assertEqual([r["kind"] for r in registry()["mg-jcl"](self.write("c.qmd", doc.format(v=0.6)), {})], ["jcl-reason"])
        self.write("revd.qmd", "---\ntype: レビューの決定の記録\njcl_reason: 予算の制約による\n---\n")
        self.assertEqual(registry()["mg-jcl"](self.write("c2.qmd", doc.format(v=0.6)), {}), [])
        with self.assertRaises(MissingData):
            registry()["mg-jcl"](self.write("c3.qmd", "---\ntype: コストの見積りの報告\n---\n"), {})

    def test_jcl_late_parameter(self):
        data = json.loads((Path(__file__).parent / "fixtures" / "management" / "schedule.plan.json").read_text(encoding="utf-8"))
        data["parameters"]["jcl_seed"]["written"] = "2026-11-28T13:00:00"
        self.assertEqual([r["kind"] for r in registry()["mg-jcl"](self.write("j.plan.json", data), {})], ["parameter-late"])


class PlanAndNetworkTest(Base):
    def test_plan_errors(self):
        with self.assertRaises(MissingData):
            plan.triple([1, 2])
        with self.assertRaises(MissingData):
            plan.from_tpl(tpl([], [edge("s", "x")]))
        with self.assertRaises(MissingData):
            plan.from_tpl({"tasks": [{"task": "a", "d": 1}], "start": "a", "finish": "z"})

    def test_schedule_file_is_read_by_job(self):
        data = tpl([{"task": "w", "d": 3, "summary": True, "es": 0, "ef": 3},
                    {"task": "a", "d": 2, "parent": "w"}], [edge("s", "a"), edge("a", "f")])
        with mock.patch("waiso_for_management.runner.run", return_value=data):
            p = plan.load(self.write("s.xer", "x"))
        self.assertEqual((p.unit, list(p.summaries)), ("d", ["w"]))
        self.assertEqual(load.same_plan(p, *__import__("waiso_for_management").cpm.forward(p))[0][0], "w")

    def test_float_metric_and_missing_groups(self):
        with self.assertRaises(MissingData):
            network.float_value(plan.from_tpl(tpl([], [edge("s", "f")])), "other")
        with self.assertRaises(MissingData):
            registry()["mg-vertical-trace"](self.write("n.plan.json", tpl([], [edge("s", "f")])), {})
        rows = registry()["mg-float"](self.write("c.plan.json", tpl([{"task": "a", "d": 1, "constraints": 2}],
                                                                       [edge("s", "a", lag=1), edge("a", "f")])),
                                      {"metric": "constraints"})
        self.assertEqual(rows[0]["value"], "2")

    def test_wbs_missing_fields_and_late_split(self):
        with self.assertRaises(MissingData):
            wbs.leaves({})
        with self.assertRaises(MissingData):
            registry()["mg-wbs-cover"](self.write("w.qmd", "---\ntype: WBS\nelements: [{id: '1'}]\n---\n"), {})
        late = "---\ntype: WBS\nparameters:\n  split_yes: {value: 8, written: 2026-11-28T13:00:00}\n" \
               "  split_no: {value: 3, written: 2026-11-28T10:00:00}\nresults:\n  WR-16: {evaluated: 2026-11-28T12:00:00}\n" \
               "elements: [{id: '1', answers: [はい, はい, はい, はい]}]\n---\n"
        rows = registry()["mg-split"](self.write("w2.qmd", late), {})
        self.assertEqual([r["kind"] for r in rows], ["parameter-late"])
        middle = late.replace("2026-11-28T13:00:00", "2026-11-28T10:00:00")
        self.assertEqual(registry()["mg-split"](self.write("w3.qmd", middle), {})[0].get("z"), "人の確認")


class DocumentsTest(Base):
    def test_risk_missing_and_short_trend(self):
        with self.assertRaises(MissingData):
            registry()["mg-risk-index"](self.write("r.qmd", "---\ntype: リスク評価の報告\n---\n"), {})
        prg = "---\ntype: 日程の進捗の報告\nmilestones:\n  - {id: m1, trend: 遅延, reports: [[2026-11-01, 2026-12-01]]}\n---\n"
        self.assertEqual(registry()["mg-items"](self.write("p.qmd", prg), {}), [])

    def test_items_with_parameters(self):
        doc = self.write("s.qmd", "---\ntype: SEMP\n---\n\n## 目的\n\n本文。\n")
        kinds = [r["kind"] for r in registry()["mg-items"](doc, {"yaml": ["title"], "names": {"purpose": ["目的"],
                                                                                              "risk": ["リスク"]}})]
        self.assertEqual(sorted(kinds), ["missing-field", "missing-section"])

    def test_schedule_types(self):
        self.assertIn("日程", artifact.types(self.write("p.xml", "<?xml version='1.0'?><Project></Project>")))
        self.assertNotIn("日程", artifact.types(self.write("j.xml", "<testsuites></testsuites>")))
        self.assertIn("タスクの計画", artifact.types(self.write("a.plan.json", "{}")))


class StartTest(Base):
    def test_tool_error_from_start(self):
        with mock.patch("society.plugins.check_start", side_effect=ValueError("理由")), self.assertRaises(tools.ToolError):
            tools.start("s", 1)


if __name__ == "__main__":
    unittest.main()
