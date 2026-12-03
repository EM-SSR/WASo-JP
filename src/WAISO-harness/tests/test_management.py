"""waiso_for_management の 13 個の検査の試験（design.md「試験の設計」）。

TPL は、試験の中で作る。schedule.plan.json は、schedule.md の 18 個の作業を写した TPL で、JCL^ = 0.718 になる。
"""
import json
import tempfile
import textwrap
import unittest
from unittest import mock
from pathlib import Path

import waiso_for_management.checks  # noqa: F401  検査を登録する
from waiso_auth import thresholds
from waiso_auth.checks import MissingData, registry
from waiso_for_management import plan

FIXTURES = Path(__file__).resolve().parent / "fixtures" / "management"


def task(tid, d, **extra):
    return {"task": tid, "d": d, **extra}


def edge(pred, succ, kind="FS", lag=0):
    return {"pred": pred, "succ": succ, "kind": kind, "lag": lag}


OK_PLAN = {"type": "タスクの計画", "start": "s", "finish": "f",
      "tasks": [task("s", 0), task("a", 2, resources={"agents": 10}), task("b", 3, resources={"agents": 8}), task("f", 0)],
      "edges": [edge("s", "a"), edge("s", "b"), edge("a", "f"), edge("b", "f")], "limits": {"agents": 20}}


class ManagementChecksTest(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp())

    def tpl(self, data, name="t.plan.json"):
        path = self.dir / name
        path.write_text(json.dumps(data, ensure_ascii=False), encoding="utf-8")
        return path

    def qmd(self, text, name="d.qmd"):
        path = self.dir / name
        path.write_text(textwrap.dedent(text), encoding="utf-8")
        return path

    def kinds(self, name, path, params=None):
        return sorted(r["kind"] for r in registry()[name](path, params or {}))

    def test_acyclic(self):
        self.assertEqual(self.kinds("mg-acyclic", self.tpl(OK_PLAN)), [])
        self.assertEqual(self.kinds("mg-acyclic", self.tpl(dict(OK_PLAN, edges=OK_PLAN["edges"] + [edge("b", "a"), edge("a", "b")]))),
                         ["cycle"])

    def test_logic(self):
        self.assertEqual(self.kinds("mg-logic", self.tpl(OK_PLAN)), [])
        bad = dict(OK_PLAN, tasks=OK_PLAN["tasks"] + [task("c", 1), task("d", 1)],
                   edges=OK_PLAN["edges"] + [edge("c", "f"), edge("a", "d", "FF"), edge("d", "f")])
        self.assertEqual(self.kinds("mg-logic", self.tpl(bad)), ["dangling-start", "no-predecessor"])

    def test_critical_path(self):
        self.assertEqual(self.kinds("mg-critical-path", self.tpl(OK_PLAN)), [])
        gap = dict(OK_PLAN, edges=[edge("s", "a"), edge("s", "b"), edge("a", "f"), edge("b", "f", lag=-1)])
        self.assertEqual(self.kinds("mg-critical-path", self.tpl(gap)), ["broken-path"])

    def test_float_judged_with_artifact_threshold(self):
        base = dict(OK_PLAN, results={"WR-5": {"value": 1, "records": ["t.plan.json"], "evaluated": "2026-11-28T12:00:00"}})
        ok = self.tpl(dict(base, thresholds={"WR-5": {"value": 2, "written": "2026-11-28T10:00:00"}}))
        params = {"threshold": "artifact", "compare": "<=", "metric": "tf"}
        broken, _ = thresholds.judge("WR-5", ok, params, registry()["mg-float"])
        self.assertFalse(broken)
        late = self.tpl(dict(base, thresholds={"WR-5": {"value": 2, "written": "2026-11-28T13:00:00"}}))
        self.assertTrue(thresholds.judge("WR-5", late, params, registry()["mg-float"])[0])
        with self.assertRaises(MissingData):
            thresholds.judge("WR-5", self.tpl(base), params, registry()["mg-float"])

    def test_resource_load(self):
        self.assertEqual(self.kinds("mg-resource-load", self.tpl(OK_PLAN)), [])
        heavy = dict(OK_PLAN, tasks=[task("s", 0), task("a", 2, resources={"agents": 12}),
                                task("b", 3, resources={"agents": 9}), task("f", 0)])
        self.assertEqual(self.kinds("mg-resource-load", self.tpl(heavy)), ["overload"])
        # 規則のパラメーターの limits が計画の最大値より小さいと、規則の値で判定する
        light = dict(OK_PLAN, tasks=[task("s", 0), task("a", 2, resources={"agents": 5}), task("b", 3), task("f", 0)])
        self.assertEqual(self.kinds("mg-resource-load", self.tpl(light), {"limits": {"agents": 4}}), ["overload"])

    def test_vertical_trace(self):
        parent = dict(OK_PLAN, tasks=OK_PLAN["tasks"] + [task("w", 5, budget=10)], edges=OK_PLAN["edges"] + [edge("s", "w"), edge("w", "f")])
        self.tpl(parent, "upper.plan.json")
        params = {"kappa": {"value": 1, "written": "2026-11-28T10:00:00"}}
        child = {"type": "タスクの計画", "start": "s", "finish": "f", "parent_plan": "upper.plan.json", "parameters": params,
                 "results": {"WR-9": {"evaluated": "2026-11-28T12:00:00"}},
                 "tasks": [task("s", 0), task("c1", 4, account="w", budget=4), task("f", 0)],
                 "edges": [edge("s", "c1"), edge("c1", "f")]}
        self.assertEqual(self.kinds("mg-vertical-trace", self.tpl(child)), [])
        late = dict(child, tasks=[task("s", 0), task("c1", 6, account="w", budget=4), task("f", 0)])
        self.assertEqual(self.kinds("mg-vertical-trace", self.tpl(late)), ["finish"])
        # 上の計画が日の単位の日程のときは、日を秒に換算して比べる（5 日の作業の中の 6 秒の子は違反でない）
        real_load = plan.load

        def as_days(path):
            p = real_load(path)
            if Path(path).name == "upper.plan.json":
                p.unit = "d"
            return p
        with mock.patch.object(plan, "load", as_days):
            self.assertEqual(self.kinds("mg-vertical-trace", self.tpl(late)), [])

    def test_wbs_cover_and_split(self):
        self.tpl(dict(OK_PLAN, tasks=[task("s", 0), task("a", 2, account="1.1"), task("b", 3, account="1.2"), task("f", 0)]),
                 "s.plan.json")
        wbs = """\
        ---
        type: WBS
        schedule: s.plan.json
        parameters:
          split_yes: {value: 8, written: 2026-11-28T10:00:00}
          split_no: {value: 3, written: 2026-11-28T10:00:00}
        results:
          WR-16: {evaluated: 2026-11-28T12:00:00}
        elements:
          - {id: "1", answers: []}
          - {id: "1.1", parent: "1", answers: [はい, いいえ]}
          - {id: "1.2", parent: "1", answers: [はい, はい, はい, はい, はい, はい, はい, はい, はい]}
        ---
        """
        path = self.qmd(wbs)
        self.assertEqual(self.kinds("mg-wbs-cover", path), [])
        self.assertEqual(self.kinds("mg-split", path), ["split"])
        extra = self.qmd(wbs.replace('- {id: "1.2"', '- {id: "1.3", parent: "1", answers: []}\n          - {id: "1.2"'))
        self.assertEqual(self.kinds("mg-wbs-cover", extra), ["empty-package"])

    def cmr(self, bcwp):
        return self.qmd(f"""\
        ---
        type: コストと工数の報告
        parameters:
          eac: {{value: "ACWP + (BAC - BCWP) / CPI", written: 2026-11-28T10:00:00}}
        results:
          WR-11: {{evaluated: 2026-11-28T12:00:00}}
        evm: {{BAC: 100, BCWS: 50, BCWP: {bcwp}, ACWP: 50}}
        ---
        """)

    def test_evm(self):
        self.assertEqual(self.kinds("mg-evm", self.cmr(50)), [])
        # CPI = 40/50 = 0.8、EAC = 50 + 60/0.8 = 125、TCPI = 60/75 = 0.8。TCPI − CPI = 0 なので、SPI だけを変える
        low = self.qmd(self.cmr(50).read_text(encoding="utf-8").replace("evm: {BAC: 100, BCWS: 50, BCWP: 50, ACWP: 50}",
                       "evm: {BAC: 100, BCWS: 50, BCWP: 50, ACWP: 50, activities: [{id: w1, spi: 0.5}]}"), "low.qmd")
        self.assertEqual(self.kinds("mg-evm", low), ["spi"])

    def test_jcl(self):
        self.assertEqual(self.kinds("mg-jcl", FIXTURES / "schedule.plan.json"), [])
        data = json.loads((FIXTURES / "schedule.plan.json").read_text(encoding="utf-8"))
        self.assertEqual(self.kinds("mg-jcl", self.tpl(dict(data, t_star=45))), ["jcl-floor"])
        params = dict(data["parameters"])
        params.pop("jcl_samples")
        with self.assertRaises(MissingData):
            registry()["mg-jcl"](self.tpl(dict(data, parameters=params)), {})

    def test_risk_index(self):
        ok = self.qmd("---\ntype: リスク評価の報告\nrisks:\n  - {id: r1, likelihood: C, severity: 3, accepted: true}\n---\n")
        self.assertEqual(self.kinds("mg-risk-index", ok), [])
        bad = self.qmd("---\ntype: リスク評価の報告\nrisks:\n  - {id: r1, likelihood: E, severity: 5, accepted: true}\n---\n")
        self.assertEqual(self.kinds("mg-risk-index", bad), ["risk"])
        ok = self.qmd("---\ntype: リスク評価の報告\nrisks:\n  - {id: r1, likelihood: C, severity: 3, accepted: true}\n---\n", "c3.qmd")
        self.assertEqual(self.kinds("mg-risk-index", ok, {"unacceptable": ["C3"]}), ["risk"])

    def test_items_trend(self):
        prg = """\
        ---
        type: 日程の進捗の報告
        milestones:
          - {id: m1, trend: 前倒し, reports: [[2026-11-01, 2026-12-01], [2026-11-08, 2026-12-05], [2026-11-15, 2026-12-09]]}
        ---
        """
        self.assertEqual(self.kinds("mg-items", self.qmd(prg), {"yaml": ["milestones"]}), ["trend"])
        self.assertEqual(self.kinds("mg-items", self.qmd(prg)), [])
        self.assertEqual(self.kinds("mg-items", self.qmd(prg.replace("前倒し", "遅延"))), [])

    def test_gate(self):
        ok = self.qmd("---\ntype: レビューの決定の記録\ndecision: 次の段階を開始する\nrids:\n  - {id: R1, severity: 重大, state: 閉}\n---\n")
        self.assertEqual(self.kinds("mg-gate", ok), [])
        bad = self.qmd("---\ntype: レビューの決定の記録\ndecision: 保留\nrids:\n  - {id: R1, severity: 重大, state: 開}\n---\n")
        self.assertEqual(self.kinds("mg-gate", bad), ["no-decision", "open-rid"])


if __name__ == "__main__":
    unittest.main()
