"""規則の表、承認の状態、検査をつないだ流れを確かめる。

一時的な規則の表と Σ を使い、承認の前は検査が当たらず、承認の後は指摘に出典と扱いが付くことを見る。
規則の文が変わると、承認は「要確認」に戻る（formalization.md「規則」の状態機械）。
"""
import os
import tempfile
import unittest
from pathlib import Path

FIX = Path(__file__).parent / "fixtures"
HEAD = "| ID | 規格 | 箇条 | 水準 | 範囲 | 対象 | 検査 | 規則 | パラメーター |\n|---|---|---|---|---|---|---|---|---|\n"
RULE = '| WE-1 | IEC 81346-2 | 全体 | 知識 | S | ネットリスト | refdes | 参照指定のクラスはコード表から選ぶ。 | {"classes": ["RA", "XD"]} |\n'


class Verify(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        os.environ["WASO_STATE_DIR"] = self.tmp.name
        from society import store

        import waiso_for_pcb.checks  # noqa: F401  PCB の検査を登録する
        from waiso_auth import rules, verify

        store.connect(Path(self.tmp.name) / "state.db")
        rules.init(store)
        rules.RULES_DIR = Path(self.tmp.name)
        self.table = Path(self.tmp.name) / "electrotechnical.md"
        self.table.write_text("# 規則\n\n" + HEAD + RULE, encoding="utf-8")
        self.rules, self.verify = rules, verify

    def tearDown(self):
        from society import store

        store.close()
        self.tmp.cleanup()

    def test_flow(self):
        net = FIX / "led.net"
        self.assertEqual(self.verify.run(net, "ネットリスト"), [])
        self.rules.decide("WE-1", "承認")
        found = self.verify.run(net, "ネットリスト")
        self.assertEqual([(f["rule"], f["kind"], f["action"]) for f in found], [("WE-1", "class", "注意")])
        self.table.write_text("# 規則\n\n" + HEAD + RULE.replace("選ぶ", "必ず選ぶ"), encoding="utf-8")
        self.assertEqual(self.rules.table()[0]["state"], "要確認")
        self.assertEqual(self.verify.run(net, "ネットリスト"), [])

    def test_tables_in_subdirectories(self):
        # 分野の表はサブディレクトリーに置ける。file はディレクトリーからの相対パスで、README.md は表として読まない
        sub = Path(self.tmp.name) / "docs"
        sub.mkdir()
        (sub / "items.md").write_text("# 規則\n\n" + HEAD + RULE.replace("WE-1", "WI-1"), encoding="utf-8")
        (sub / "README.md").write_text("# 一覧\n\n" + HEAD + RULE.replace("WE-1", "WI-9"), encoding="utf-8")
        files = {r["ID"]: r["file"] for r in self.rules.table()}
        self.assertEqual(files, {"WE-1": "electrotechnical.md", "WI-1": "docs/items.md"})

    def test_relative_path(self):
        # 相対パスは、作業ディレクトリーでなくリポジトリーのルートから解く。指摘には渡したパスが出る
        self.rules.decide("WE-1", "承認")
        rel = "src/WAISO-harness/tests/fixtures/led.net"
        found = self.verify.run(rel, "ネットリスト")
        self.assertEqual({f["path"] for f in found}, {rel})
        with self.assertRaises(ValueError):
            self.verify.run("no/such.net", "ネットリスト")

    def test_kinds(self):
        # 同じ検査を使う二つの規則が、kinds で指摘の種類を分ける。class の指摘は WE-1 にだけ出る。
        split = RULE.replace('{"classes"', '{"kinds": ["class"], "classes"')
        other = ('| WE-2 | IEC 81346-1 | 6.2.1 | 無料 | S | ネットリスト | refdes | 参照指定は一意である。 | '
                 '{"kinds": ["format", "duplicate"], "classes": ["RA", "XD"]} |\n')
        self.table.write_text("# 規則\n\n" + HEAD + split + other, encoding="utf-8")
        self.rules.decide("WE-1", "承認")
        self.rules.decide("WE-2", "承認")
        found = self.verify.run(FIX / "led.net", "ネットリスト")
        self.assertEqual([(f["rule"], f["kind"]) for f in found], [("WE-1", "class")])


if __name__ == "__main__":
    unittest.main()
