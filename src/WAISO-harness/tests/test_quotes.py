"""waiso/quotes.py：規則の文が、規格の原文の文をそのまま引用しているかの判定。"""
import json
import os
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from waiso import quotes

HEAD = "| ID | 規格 | 箇条 | 水準 | 範囲 | 対象 | 検査 | 規則 | パラメーター |\n|---|---|---|---|---|---|---|---|---|\n"
SOURCE = "4.1 General\nThe document shall identify   its\nissue status."


def row(text, level="無料", standard="ISO 1"):
    return {"ID": "WI-1", "規格": standard, "水準": level, "規則": text}


class QuotesTest(unittest.TestCase):
    def setUp(self):
        self.tmp = Path(tempfile.mkdtemp())
        units = self.tmp / "units.jsonl"
        units.write_text(json.dumps({"standard": "ISO 1", "text": SOURCE}) + "\n", encoding="utf-8")
        unit = self.tmp / "md-ref" / "docs-a" / "iso-2" / "1.en.md"
        unit.parent.mkdir(parents=True)
        unit.write_text("Each item should have a title.", encoding="utf-8")
        self.patches = [mock.patch.object(quotes, "UNITS", units), mock.patch.object(quotes, "MD_REF", self.tmp / "md-ref"),
                        mock.patch.object(quotes.rules, "RULES_DIR", self.tmp / "rules")]
        for p in self.patches:
            p.start()
        quotes.unit_texts.cache_clear()

    def tearDown(self):
        for p in self.patches:
            p.stop()
        quotes.unit_texts.cache_clear()

    def test_verbatim_quote_with_spacing_and_marks(self):
        self.assertIsNone(quotes.misquoted(row("The document shall identify its issue status.")))
        self.assertIsNone(quotes.misquoted(row("「The document shall identify its issue status.」")))

    def test_translation_after_the_marker_is_ignored(self):
        self.assertIsNone(quotes.misquoted(row("The document shall identify its issue status.<br>訳：版の状態を示す。")))

    def test_heading_is_not_a_provision(self):
        self.assertIn("規定の表現", quotes.misquoted(row("4.1 General")))

    def test_active_voice_provisions(self):
        for text in ("The model requires a unit.", "We recommend a check.", "It has to be listed."):
            self.assertIsNotNone(quotes.PROVISION.search(text), text)

    def test_paraphrase_is_reported(self):
        self.assertIn("一致しない", quotes.misquoted(row("ドキュメントは版の状態を示す。")))

    def test_purchased_units_and_missing_sources(self):
        self.assertIsNone(quotes.misquoted(row("Each item should have a title.", "本文", "ISO 2")))
        self.assertIn("ユニットがない", quotes.misquoted(row("x", standard="ISO 9")))
        self.assertIsNone(quotes.misquoted(row("言い換え", "知識")))

    def test_changed_units_are_read_again(self):
        self.assertIsNotNone(quotes.misquoted(row("A new sentence shall apply.")))
        units = quotes.UNITS
        units.write_text(json.dumps({"standard": "ISO 1", "text": "A new sentence shall apply."}) + "\n", encoding="utf-8")
        os.utime(units, ns=(units.stat().st_mtime_ns + 10**9, units.stat().st_mtime_ns + 10**9))
        self.assertIsNone(quotes.misquoted(row("A new sentence shall apply.")))

    def test_findings_of_a_table_file(self):
        table = self.tmp / "rules" / "docs" / "items.md"
        table.parent.mkdir(parents=True)
        table.write_text("# 規則\n\n" + HEAD + "| WI-1 | ISO 1 | 4.1 | 無料 | N | ドキュメント | — | 言い換えた文 | — |\n",
                         encoding="utf-8")
        self.assertEqual(len(quotes.findings(table)), 1)
        self.assertEqual(quotes.findings(self.tmp / "other.md"), [])


if __name__ == "__main__":
    unittest.main()
