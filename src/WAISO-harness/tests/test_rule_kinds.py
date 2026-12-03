"""規則の表のパラメーターの kinds が、テストの実装の出力する kind の名前と一致すること。

verify.py は、kinds にない kind の行を除く。kind の名前が実装と違うと、違反があっても所見が出ない。
kind の名前は、テストの関数の分野のパッケージのソースに、文字列の定数として現れる。
"""
import json
import sys
import unittest
from pathlib import Path

from waiso import rules
from waiso_auth import checks
import waiso_for_cad.checks  # noqa: F401  分野のテストを登録する
import waiso_for_design.checks  # noqa: F401
import waiso_for_docs.checks  # noqa: F401
import waiso_for_management.checks  # noqa: F401
import waiso_for_math.checks  # noqa: F401
import waiso_for_neuralware.checks  # noqa: F401
import waiso_for_pcb.checks  # noqa: F401
import waiso_for_software.checks  # noqa: F401

# kind が外部のツールの出力の値になるテスト（KiCad の ERC と DRC の type、SFA の重大度）
EXTERNAL = {"erc", "drc", "step-syntax"}


# 分野のテストが使用する親の分野のモジュール（MG の mg-items は、Docs の items.py の kind を出力する）
PARENTS = {"waiso_for_management": ["waiso_for_docs"], "waiso_for_math": ["waiso_for_software"],
           "waiso_for_neuralware": ["waiso_for_software"]}
HARNESS = Path(__file__).resolve().parents[1]


def package_source(fn):
    """テストの関数の分野のパッケージ（waiso_for_xxx か waiso_auth）と、その親の分野の .py の文字列。"""
    package = fn.__module__.split(".")[0]
    roots = [HARNESS / name for name in [package, *PARENTS.get(package, [])]]
    return "".join(p.read_text(encoding="utf-8") for root in roots for p in root.rglob("*.py"))


def params_of(row):
    text = row.get("パラメーター") or ""
    return json.loads(text) if text not in ("", "なし") else {}


class RuleKindsTest(unittest.TestCase):
    def test_kinds_are_emitted_by_the_test(self):
        registered = dict(checks._base(), **checks._profiles)
        wrong = []
        for row in rules.rows():
            name = row.get("検査")
            if row.get("判定者") != "P" or name in EXTERNAL or name not in registered:
                continue
            source = package_source(registered[name])
            wrong += [f"{row['ID']}（{name}）：{k}" for k in params_of(row).get("kinds", [])
                      if f'"{k}"' not in source and f"'{k}'" not in source]
        self.assertEqual(wrong, [])

    def test_item_rules_name_their_items(self):
        """mg-items は、規則のパラメーターの yaml か names が項目の表である。空の規則は、何も判定しない。"""
        empty = [r["ID"] for r in rules.rows() if r.get("判定者") == "P" and r.get("検査") == "mg-items"
                 and not (params_of(r).get("yaml") or params_of(r).get("names"))]
        self.assertEqual(empty, [])

    def test_program_rules_name_a_registered_test(self):
        registered = dict(checks._base(), **checks._profiles)
        unknown = [f"{r['ID']}：{r.get('検査')}" for r in rules.rows()
                   if r.get("判定者") == "P" and r.get("検査") not in registered]
        self.assertEqual(unknown, [])


if __name__ == "__main__":
    unittest.main()
