"""docs/waiso/rules/ の規則の表の全ての行が、tree.md「プロファイルの祖先と型の制約」の式を満たすことを確かめる。

r(q) = S ⇒ check(q) ∈ dom(K_d(q))、d(q) ≠ 0 ⇒ y(q) ⊆ Y*_d(q)、LH の規則は r(q) ≠ S である。
フェーズ 5（profiles/bootstrap.md）の合否の条件として、各プロファイルの全ての検査に規則が 1 件以上あることも見る。
"""
import os
import tempfile
import unittest
from pathlib import Path

JUDGES = {"P", "L", "H", "LH"}


class RulesTables(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.tmp = tempfile.TemporaryDirectory()
        os.environ["WASO_STATE_DIR"] = cls.tmp.name
        from society import plugins, store

        store.connect(Path(cls.tmp.name) / "state.db")
        plugins.init(store)
        from waiso import rules
        from waiso_auth import artifact
        from waiso_auth.checks import names_by_domain

        cls.rows = rules.rows()
        cls.artifact = artifact
        cls.checks = names_by_domain()

    @classmethod
    def tearDownClass(cls):
        from society import store

        store.close()
        cls.tmp.cleanup()

    def each(self, test):
        bad = [f"{r['file']} {r['ID']}：{msg}" for r in self.rows if (msg := test(r))]
        self.assertEqual(bad, [], "\n".join(bad))

    def test_columns(self):
        from waiso.rules import LEVELS

        def wrong(r):
            if r["水準"] not in LEVELS:
                return f"水準 {r['水準']}"
            if r["判定者"] not in JUDGES:
                return f"判定者 {r['判定者']}"
            if r["重大"] not in ("0", "1"):
                return f"重大 {r['重大']}"
            if r["分野"] != "0" and r["分野"] not in self.artifact.domains():
                return f"分野 {r['分野']} は登録されていない"
            return None

        self.each(wrong)

    def test_check_in_domain(self):
        def wrong(r):
            if r["範囲"] != "S":
                return None
            allowed = set(self.checks["0"]).union(*(self.checks.get(d, []) for d in self.artifact.lineage(r["分野"])))
            return None if r["検査"] in allowed else f"検査 {r['検査']} は分野 {r['分野']} の K_d にない"

        self.each(wrong)

    def test_types_in_domain(self):
        def wrong(r):
            if r["分野"] == "0":
                return None
            kinds = [t.strip() for t in r["対象"].split("、") if t.strip()]
            return None if self.artifact.fits(r["分野"], kinds) else f"対象 {r['対象']} が Y*_{r['分野']} ∪ Y_0 の外にある"

        self.each(wrong)

    def test_lh_is_not_strong(self):
        self.each(lambda r: "LH の規則の範囲が S" if r["判定者"] == "LH" and r["範囲"] == "S" else None)

    def test_every_profile_check_has_rule(self):
        used = {r["検査"] for r in self.rows}
        for d in ("Design", "SW", "NW"):
            with self.subTest(domain=d):
                self.assertEqual(sorted(set(self.checks.get(d, [])) - used), [])


if __name__ == "__main__":
    unittest.main()
