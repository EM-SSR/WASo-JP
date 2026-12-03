"""所見の分類 χ と扱い、Σ への記録を確かめる（docs/waiso-auth/bootstrap.md のフェーズ 3）。

期待する値は、generalization.md「所見の分類と扱い」の式を、実装と別に書き下したものである。
"""
import itertools
import os
import tempfile
import unittest
from pathlib import Path

FIX = Path(__file__).parent / "fixtures"
HEAD = ("| ID | 規格 | 箇条 | 水準 | 範囲 | 対象 | 検査 | 規則 | パラメーター | 判定者 | 分野 | 重大 | 件数 |\n"
        "|---|---|---|---|---|---|---|---|---|---|---|---|---|\n")


def expected(level, z, major, over):
    if z in ("合格", "対象外"):
        return None
    if level == "知識" or z in ("情報不足", "人の確認"):
        return "懸念事項"
    return "重大な不適合" if major or over else "軽微な不適合"


def finding_key(f):
    return f["rule"], f["kind"] or "", f["location"] or "", f["z"], f["chi"]


class Targets(unittest.TestCase):
    def test_several_types(self):
        # 対象の列に「、」で並べた型は、どれか一つが成果物の型と重なれば当たる（tree.md の Q(δ)）
        from waiso_auth import rules
        rule = {"対象": "2D 図面（PDF）、2D 図面（DXF）、2D 図面（AP242）"}
        self.assertTrue(rules.targets(rule) & {"2D 図面（PDF）"})
        self.assertTrue(rules.targets(rule) & {"3D モデル", "2D 図面（AP242）"})
        self.assertFalse(rules.targets(rule) & {"3D モデル"})

    def test_qmd_several_types(self):
        # qmd の YAML の type に「、」で並べた型は、全て成果物の型になり、分野は登録した型の分野になる
        import waiso_for_pcb.checks  # noqa: F401 （部品表と製造データの型を登録する）
        from waiso_auth import artifact
        with tempfile.TemporaryDirectory() as tmp:
            doc = Path(tmp) / "bom.qmd"
            doc.write_text("---\ntype: 部品表、ドキュメント\n---\n本文\n", encoding="utf-8")
            kinds = artifact.types(doc)
            self.assertEqual(kinds, {"部品表", "ドキュメント"})
            self.assertEqual(artifact.domain(doc, kinds), "PCB")


class Classify(unittest.TestCase):
    def test_all_60(self):
        from waiso_auth import review

        combos = list(itertools.product(("知識", "無料", "本文"), review.VERDICTS, (0, 1), (False, True)))
        self.assertEqual(len(combos), 60)
        for level, z, major, over in combos:
            chi = review.classify(level, z, major)
            if chi is not None:
                chi = review.escalate([{"rule": "q", "chi": chi}], {"q": 1 if over else None})[0]["chi"]
            with self.subTest(level=level, z=z, major=major, over=over):
                self.assertEqual(chi, expected(level, z, major, over))
                if chi is not None:
                    self.assertEqual(review.act(chi), "差戻し" if chi != "懸念事項" else "注意")

    def test_minor_rule_keeps_waiso_action(self):
        # maj = 0 の規則の扱いは、WAISO の決定 7 の act(q)（水準が知識なら注意、ほかは差戻し）と同じである
        from waiso_auth import review, rules

        for level in ("知識", "無料", "本文"):
            self.assertEqual(review.act(review.classify(level, "違反", False)), rules.action({"水準": level}))


class Passes(unittest.TestCase):
    """pass_d(k) は、organize が通過としたレビューでも、submit か ν̂ ≥ ν が偽なら未通過にする。"""

    def snapshot(self, model):
        return {"root": "D:/project", "model": model,
                "reviews": [{"review": "SRR", "name": "", "passed": True}, {"review": "PDR", "name": "", "passed": True}],
                "deliverables": [{"code": "ANA", "state": "承認", "path": "ana.qmd"},
                                 {"code": "DRW", "state": "除外", "path": None}],
                "maturity": {"ANA": {"SRR": "Initial", "PDR": "Final"}, "DRW": {"SRR": "Final"}}}

    def test_submit(self):
        from waiso_auth import process

        clean = process.passes(self.snapshot("p"), lambda path: [])
        self.assertEqual([r["passed"] for r in clean], [True, True])
        blocked = process.passes(self.snapshot("p"), lambda path: [{"chi": "軽微な不適合"}])
        self.assertEqual([(r["passed"], r["unsubmittable"]) for r in blocked], [(False, ["ANA"]), (False, ["ANA"])])
        noted = process.passes(self.snapshot("p"), lambda path: [{"chi": "懸念事項"}])
        self.assertEqual([r["passed"] for r in noted], [True, True])

    def test_steps(self):
        from waiso_auth import process

        process._steps["steps-test"] = (lambda code, k: {"SRR": 3, "PDR": 6}[k] if code == "ANA" else 0,
                                        # 成果物のパスは、プロジェクトのルートから解いて渡る
                                        lambda path: 3 if path == "D:/project/ana.qmd" else 0)
        try:
            out = process.passes(self.snapshot("steps-test"), lambda path: [])
            self.assertEqual([(r["passed"], r["steps_short"]) for r in out], [(True, []), (False, ["ANA"])])
        finally:
            del process._steps["steps-test"]


class Audit(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        os.environ["WASO_STATE_DIR"] = self.tmp.name
        from society import store

        import waiso_for_pcb.checks  # noqa: F401  PCB の検査と型を登録する
        from waiso_auth import rules, verify

        store.connect(Path(self.tmp.name) / "state.db")
        rules.init(store)
        verify.init(store)
        rules.RULES_DIR = Path(self.tmp.name)
        (Path(self.tmp.name) / "rules.md").write_text(
            "# 規則\n\n" + HEAD
            + '| WE-1 | IEC 81346-2 | 全体 | 無料 | S | ネットリスト | refdes | クラスはコード表から選ぶ。 | {"classes": ["RA"]} | P | PCB | 0 | 2 |\n'
            + "| WH-1 | IPC-2221 | 4.7 | 無料 | F | ネットリスト | — | 人が確かめる規則。 | — | H | PCB | 1 | — |\n",
            encoding="utf-8")
        for rule_id in ("WE-1", "WH-1"):
            rules.decide(rule_id, "承認")
        self.verify = verify

    def tearDown(self):
        from society import store

        store.close()
        self.tmp.cleanup()

    def test_same_file_same_findings(self):
        net = FIX / "led.net"
        first = self.verify.audit(net)
        second = self.verify.audit(net)
        self.assertEqual(sorted(map(finding_key, first)), sorted(map(finding_key, second)))
        self.assertEqual(len(self.verify.listing({"path": str(net)})), len(second))

    def test_count_escalates_and_human_rule(self):
        net = FIX / "led.net"
        found = self.verify.run(net)
        refdes = [f for f in found if f["rule"] == "WE-1"]
        # led.net は RA 以外のクラス（PG、XD）を 2 件持つ。n_q = 2 なので、2 件とも重大になる
        self.assertEqual({f["chi"] for f in refdes}, {"重大な不適合"})
        human = [f for f in found if f["rule"] == "WH-1"]
        self.assertEqual([(f["z"], f["chi"], f["action"]) for f in human], [("人の確認", "懸念事項", "注意")])
        self.verify.decide_human("WH-1", human[0]["sha256"], "違反")
        human = [f for f in self.verify.run(net) if f["rule"] == "WH-1"]
        self.assertEqual([(f["z"], f["chi"], f["action"]) for f in human], [("違反", "重大な不適合", "差戻し")])

    def test_domain_of_document(self):
        # 型「ドキュメント」は全ての分野の型なので、qmd の分野は YAML の domain で決まる（formalization/tree.md）
        from waiso_auth import rules

        (Path(self.tmp.name) / "rules.md").write_text(
            "# 規則\n\n" + HEAD
            + '| WD-9 | ISO 7200 | 5.1 | 無料 | S | ドキュメント | titleblock | 題名を持つ。 | {"fields": ["title"]} | P | 0 | 0 | — |\n'
            + '| WP-9 | IPC-6012 | 1.3.1 | 無料 | S | ドキュメント | titleblock | 性能のクラスを持つ。 | {"fields": ["ipc_class"]} | P | PCB | 0 | — |\n',
            encoding="utf-8")
        for rule_id in ("WD-9", "WP-9"):
            rules.decide(rule_id, "承認")
        doc = Path(self.tmp.name) / "doc.qmd"
        doc.write_text("---\ntype: ドキュメント\n---\n本文。\n", encoding="utf-8")
        self.assertEqual({f["rule"] for f in self.verify.run(doc)}, {"WD-9"})
        doc.write_text("---\ntype: ドキュメント\ndomain: PCB\n---\n本文。\n", encoding="utf-8")
        self.assertEqual({f["rule"] for f in self.verify.run(doc)}, {"WD-9", "WP-9"})

    def test_decide_file_and_summary(self):
        # 承認を待つ規則は、表のファイルごとの要約を読んで、1 回で決める
        from waiso_auth import rules, views

        table = Path(self.tmp.name) / "rules.md"
        table.write_text(table.read_text(encoding="utf-8").replace("クラスはコード表から選ぶ。", "クラスはコード表で選ぶ。"),
                         encoding="utf-8")
        groups = views.approval_groups()
        self.assertEqual([(g["file"], g["count"], g["eta"], g["major"]) for g in groups],
                         [("rules.md", 1, {"P": 1}, [])])
        self.assertEqual(rules.decide_file("rules.md", "承認"), 1)
        self.assertEqual(views.approval_groups(), [])

    def rules_table(self, *rows):
        from waiso_auth import rules

        (Path(self.tmp.name) / "rules.md").write_text("# 規則\n\n" + HEAD + "".join(rows), encoding="utf-8")
        for row in rows:
            rules.decide(row.split("|")[1].strip(), "承認")

    def test_artifact_threshold(self):
        # 決定 42：成果物が θ と v と記録を書き、検査は記録から v̂ を計算する（formalization/review.md「成果物が書くしきい値」）
        from waiso_auth import checks

        checks._profiles["record-value"] = lambda path, params: [
            {"check": "record-value", "kind": "value", "location": None, "message": "",
             "value": params["records"][0].read_text(encoding="utf-8").strip()}]
        try:
            self.rules_table('| WT-1 | ISO/IEC 42001 | 6.1 | 無料 | S | ドキュメント | record-value | 誤差は θ 以下。 | '
                             '{"threshold": "artifact", "compare": "<=", "tolerance": 0.001} | P | 0 | 0 | — |\n')
            root = Path(self.tmp.name)
            (root / "ece.txt").write_text("0.04\n", encoding="utf-8")
            doc = root / "eval.qmd"

            def write(theta, written, v):
                doc.write_text(f"---\ntype: ドキュメント\nthresholds:\n  WT-1: {{value: {theta}, written: {written}}}\n"
                               f"results:\n  WT-1: {{value: {v}, records: [ece.txt], evaluated: 2026-11-21}}\n---\n",
                               encoding="utf-8")
                return [f["z"] for f in self.verify.run(doc) if f["rule"] == "WT-1"]

            self.assertEqual(write(0.05, "2026-11-20", 0.04), [])
            self.assertEqual(write(0.03, "2026-11-20", 0.04), ["違反"])
            self.assertEqual(write(0.05, "2026-11-20", 0.02), ["違反"])
            self.assertEqual(write(0.05, "2026-11-22", 0.04), ["違反"])
            doc.write_text("---\ntype: ドキュメント\n---\n", encoding="utf-8")
            self.assertEqual([f["z"] for f in self.verify.run(doc)], ["情報不足"])
        finally:
            del checks._profiles["record-value"]

    def test_aesthetic_rule_is_editor_until_human_or_final(self):
        # 決定 41：途中の成果物では LH の規則をエディターが判定し、人間が評定すれば人間の値を使う
        from organize import plan
        from society import store

        store.script(plan.SCHEMA)
        plan.migrate(store)
        self.rules_table("| WA-1 | ISO 9241-125 | 5 | 無料 | W' | ドキュメント | — | 配色が調和する。 | — | LH | 0 | 0 | — |\n")
        doc = Path(self.tmp.name) / "screen.qmd"
        doc.write_text("---\ntype: ドキュメント\n---\n", encoding="utf-8")
        self.assertEqual(self.verify.run(doc), [])
        self.verify.decide_human("WA-1", self.verify.sha256(doc), "違反")
        self.assertEqual([(f["z"], f["eta"]) for f in self.verify.run(doc)], [("違反", "H")])

    def test_profile_ancestor_rules_apply(self):
        # 決定 38：NW の成果物には、祖先 SW の規則も当たる（formalization/tree.md の Q(δ)）
        from waiso_auth import artifact

        artifact.depends("NW-T", "SW-T")
        self.rules_table('| WS-1 | ISO 7200 | 5.1 | 無料 | S | ドキュメント | titleblock | 題名を持つ。 | {"fields": ["title"]} '
                         '| P | SW-T | 0 | — |\n')
        doc = Path(self.tmp.name) / "model-card.qmd"
        doc.write_text("---\ntype: ドキュメント\ndomain: NW-T\n---\n", encoding="utf-8")
        self.assertEqual({f["rule"] for f in self.verify.run(doc)}, {"WS-1"})
        doc.write_text("---\ntype: ドキュメント\ndomain: PCB\n---\n", encoding="utf-8")
        self.assertEqual(self.verify.run(doc), [])

    def test_missing_data(self):
        from waiso_auth import checks

        def needs_value(path, params):
            raise checks.MissingData("ネットクラスの電流の値がない。")

        checks._profiles["needs-value"] = needs_value
        try:
            from waiso_auth import rules
            table = Path(self.tmp.name) / "rules.md"
            table.write_text(table.read_text(encoding="utf-8").replace("| refdes |", "| needs-value |"), encoding="utf-8")
            rules.decide("WE-1", "承認")
            found = [f for f in self.verify.run(FIX / "led.net") if f["rule"] == "WE-1"]
            self.assertEqual([(f["z"], f["chi"], f["action"]) for f in found], [("情報不足", "懸念事項", "注意")])
        finally:
            del checks._profiles["needs-value"]
