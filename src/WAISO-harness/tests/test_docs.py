"""waiso_for_docs の 10 個の検査の試験。各検査で、違反を入れた例が行を返し、違反のない例が行を返さない。

docs-sentence と docs-language は、lid.176 と kuromoji（npm のキャッシュ）が要る。
"""
import json
import tempfile
import textwrap
import unittest
from pathlib import Path

import waiso_for_docs.checks  # noqa: F401  検査を登録する
from waiso_auth.checks import MissingData, registry

HEAD = """---
title: 例
legal_owner: WASo-JP
identification_number: tests/example.md
revision_index: 1
date_of_issue: 2026-11-28
language_code: ja
responsible_department: WAISO-Auth
creator: 試験
document_type: 記述
document_status: Baseline
type: 記述
---
"""
BODY = """
## 範囲

この文書は、試験のための例である。

## 参照するドキュメント

参照するドキュメントはない。

## 変更の履歴

2026-11-28 に最初の版を作った。
"""


class DocsChecksTest(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp())

    def doc(self, text, name="example.md"):
        path = self.dir / name
        path.write_text(textwrap.dedent(text), encoding="utf-8")
        return path

    def run_check(self, name, text, params=None):
        return registry()[name](self.doc(text), params or {})

    def kinds(self, name, text, params=None):
        return [r["kind"] for r in self.run_check(name, text, params)]

    def test_items(self):
        self.assertEqual(self.kinds("docs-items", HEAD + BODY), [])
        missing = HEAD.replace("creator: 試験\n", "") + BODY.replace("## 範囲\n\nこの文書は、試験のための例である。\n", "## 範囲\n")
        self.assertEqual(sorted(self.kinds("docs-items", missing)), ["empty-section", "missing-field"])

    def test_items_defined_in_the_rule_parameters(self):
        scope = {"items": [{"key": "範囲", "where": "heading", "names": ["範囲"]}]}
        self.assertEqual(self.kinds("docs-items", HEAD + BODY, scope), [])
        empty = BODY.replace("## 範囲\n\nこの文書は、試験のための例である。\n", "## 範囲\n")
        self.assertEqual(self.kinds("docs-items", HEAD + empty, scope), ["empty-section"])
        self.assertEqual(self.kinds("docs-items", HEAD + BODY, {"items": ["scope"]}), [])

    def test_items_two_types_is_missing_data(self):
        with self.assertRaises(MissingData):
            self.run_check("docs-items", HEAD.replace("type: 記述", "type: 記述、計画") + BODY)

    def test_status(self):
        self.assertEqual(self.kinds("docs-status", HEAD + BODY), [])
        self.assertEqual(self.kinds("docs-status", HEAD.replace("Baseline", "Draft") + BODY), ["status-unknown"])

    def test_placeholder(self):
        self.assertEqual(self.kinds("docs-placeholder", HEAD + BODY), [])
        self.assertEqual(self.kinds("docs-placeholder", HEAD + BODY + "\n値は TBD である。\n"), ["tbd"])

    def test_numbering(self):
        self.assertEqual(self.kinds("docs-numbering", HEAD + BODY), [])
        single = HEAD + "\n## 範囲\n\n前の段落。\n\n### 一つだけの細分箇条\n\n本文。\n"
        self.assertEqual(sorted(self.kinds("docs-numbering", single)), ["hanging", "single-child"])
        deep = HEAD + "".join(f"\n{'#' * n} 段 {n}\n" for n in range(2, 8)) + "\n本文。\n"
        self.assertIn("depth", self.kinds("docs-numbering", deep))

    def test_sentence(self):
        self.assertEqual(self.kinds("docs-sentence", HEAD + BODY), [])
        long = HEAD + "\n" + "長い文の例として、" * 4 + "管理システム設計文書更新作業計画を書く。\n"
        self.assertTrue({"comma", "noun-run"} <= set(self.kinds("docs-sentence", long)))

    def test_link_targets_are_not_prose(self):
        # リンクの参照先のパスは地の文でないので、続く名詞の数に入らない
        linked = HEAD + "\n" + "詳細は[要求](examples/waiso-auth/documentation/docs/syrs.qmd)にある。\n"
        self.assertNotIn("noun-run", self.kinds("docs-sentence", linked))

    def test_item_condition_in_the_rule_parameters(self):
        symbols = {"items": [{"key": "略語", "where": "heading", "names": ["略語"], "cond": "abbreviation"}]}
        self.assertEqual(self.kinds("docs-items", HEAD + BODY, symbols), [])

    def test_paragraph(self):
        self.assertEqual(self.kinds("docs-paragraph", HEAD + BODY), [])
        many = HEAD + "\n" + "文である。" * 7 + "\n"
        self.assertEqual(self.kinds("docs-paragraph", many), ["sentences"])

    def test_link(self):
        self.doc(HEAD + BODY, "other.md")
        self.assertEqual(self.kinds("docs-link", HEAD + "\n[他](other.md#範囲) と [外](https://example.org)\n"), [])
        self.assertEqual(self.kinds("docs-link", HEAD + "\n[他](missing.md) と [他](other.md#ない)\n"), ["broken", "broken"])

    def test_terms(self):
        self.assertEqual(self.kinds("docs-terms", HEAD + BODY), [])
        self.assertIn("inconsistent", self.kinds("docs-terms", HEAD + "\nこの document は、ドキュメントの例である。\n"))

    def test_language(self):
        self.assertEqual(self.kinds("docs-language", HEAD + BODY), [])
        english = HEAD + "\nThis paragraph is written entirely in the English language.\n"
        self.assertEqual(self.kinds("docs-language", english), ["line"])

    def test_readability(self):
        record = self.dir / "readability.json"
        record.write_text(json.dumps({"tool": "jReadability", "version": "1", "target": "example.md", "mean_length": 40,
                                      "kango": 30, "wago": 50, "verb": 10, "particle": 25}), encoding="utf-8")
        rows = registry()["docs-readability"](self.doc(HEAD + BODY), {"records": [record]})
        self.assertAlmostEqual(float(rows[0]["value"]), -0.056 * 40 - 0.126 * 30 - 0.042 * 50 - 0.145 * 10
                               - 0.044 * 25 + 11.724, places=3)
        with self.assertRaises(MissingData):
            registry()["docs-readability"](self.doc(HEAD + BODY), {"records": []})


if __name__ == "__main__":
    unittest.main()
