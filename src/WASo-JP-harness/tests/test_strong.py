"""society/strong.py、society/rarity.py、society/plugins.py の試験。lint の実行は置き換え、KenLM のモデルは実物を使う。"""
import json
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

import sigma

from society import plugins, rarity, strong

LINTED = [{"rule": "Ⅰ-1", "quote": "鬱", "line": 1, "check": "joyo-kanji", "message": "常用漢字表にない「鬱」がある。"},
          {"rule": "基-1", "quote": "x", "line": 2, "check": "textlint", "message": "m"}]


def proc(code, out):
    return SimpleNamespace(returncode=code, stdout=out, stderr="失敗の理由")


class StrongTest(unittest.TestCase):
    def test_lint_findings(self):
        with mock.patch.object(strong.subprocess, "run", return_value=proc(1, json.dumps(LINTED))):
            found = strong.lint("鬱\nx\n", chat=True)
        self.assertEqual((found[0]["quote"], found[0]["rebuttable"]), ("鬱", True))
        self.assertFalse(found[1]["rebuttable"])

    def test_lint_failure_is_retried_then_raised(self):
        with mock.patch.object(strong.subprocess, "run", return_value=proc(2, "")) as run, \
                self.assertRaises(RuntimeError):
            strong.lint("x")
        self.assertEqual(run.call_count, 3)

    def test_prohibited_words_skip_book_titles(self):
        word = next(r["word"] for r in strong.rows() if r["mode"] == "lex")
        found = strong.prohibited(f"{word}。『{word}』")
        self.assertEqual([f["quote"] for f in found], [word])
        self.assertTrue(all(r["mode"] == "usage" for r in strong.usage_words()))

    def test_professional_vocabulary_and_deferral(self):
        quotes = lambda s: [f["quote"] for f in strong.prohibited(s)]  # noqa: E731
        self.assertEqual(quotes("規則の決まりを決めた。"), ["決まり", "決めた"])
        self.assertEqual(quotes("見直しをして、取り決めを守る。"), [])
        self.assertEqual(quotes("後で確認する。保存した後で閉じる。"), ["後で確認"])
        self.assertEqual(sorted(quotes("コードを直した。自分の言葉で書く。")), sorted(["直し", "自分の言葉"]))
        self.assertIn("書く", [r["word"] for r in strong.usage_words()])

    def test_check_sorts_by_line(self):
        with mock.patch.object(strong, "lint", return_value=[strong.finding("R", "q", 3, "c", "m")]):
            lines = [f["line"] for f in strong.check("本文です。\n" * 3)]
        self.assertEqual(lines, sorted(lines))


class RarityTest(unittest.TestCase):
    def test_prose_masks_code_and_keeps_positions(self):
        text = "語の `code` と https://example.com"
        self.assertEqual(len(rarity.prose(text)), len(text))
        self.assertNotIn("code", rarity.prose(text))

    def test_normalize_and_char_types(self):
        norm, origin = rarity.normalize("ABC 1 回、")
        self.assertEqual(norm, "abc 0回,")
        self.assertEqual(len(norm), len(origin))
        self.assertEqual([rarity.char_type(c) for c in "あア一1a-"],
                         ["hiragana", "katakana", "kanji", "digit", "latin", "symbol"])

    def test_group_words(self):
        words = rarity.group_words(["▁語", "彙", "▁", "です"], [(0, 1), (1, 2), (2, 2), (2, 4)])
        self.assertEqual([w[3] for w in words], ["語彙", "です"])

    def test_rare_words_with_the_model(self):
        self.assertEqual(rarity.rare_words("本文の段落です。"), [])
        self.assertTrue(all(len(w) == 3 for w in rarity.rare_words("鬩ぎ合う囂しい", with_line=True)))

    def test_theta_needs_the_file(self):
        rarity.theta.cache_clear()
        try:
            with mock.patch.object(rarity, "THETA_FILE", Path(tempfile.mkdtemp()) / "none.json"), \
                    self.assertRaises(RuntimeError):
                rarity.theta()
        finally:
            rarity.theta.cache_clear()

    def test_calibrate_and_main(self):
        folder = Path(tempfile.mkdtemp())
        (folder / "a.md").write_text("本文の段落です。\n" * 20, encoding="utf-8")
        out = folder / "rarity.json"
        with mock.patch.object(rarity, "CALIBRATION_DIR", folder), mock.patch.object(rarity, "THETA_FILE", out), \
                mock.patch.object(rarity, "ROOT", folder.parent):
            self.assertEqual(rarity.calibrate()["files"], 1)
            with mock.patch.object(sys, "argv", ["rarity", "rare", str(folder / "a.md")]), \
                    mock.patch.object(sys, "stdout"):
                rarity.main()
            with mock.patch.object(sys, "argv", ["rarity", "calibrate"]), mock.patch.object(sys, "stdout"):
                rarity.main()
        self.assertIn("theta", json.loads(out.read_text(encoding="utf-8")))


class PluginsTest(unittest.TestCase):
    def test_routes_of_unknown_harnesses(self):
        self.assertIsNone(plugins.api_get("/api/nothing/x", {}))
        self.assertIsNone(plugins.api_post("/api/nothing/x", {}))
        self.assertIsNone(plugins.gui_file("nothing", "x.js"))
        self.assertEqual(plugins.rule_lookup("no-such-rule"), "")

    def test_lists(self):
        sigma.fresh()
        self.assertTrue(plugins.tools())
        self.assertTrue(plugins.handlers())
        self.assertTrue(plugins.gui_views())
        self.assertIsInstance(plugins.pending(), list)
        self.assertIsInstance(plugins.hook_notes("Read", {}), list)
        self.assertIsInstance(plugins.censor_text("W'"), str)

    def test_check_start_collects_refusals(self):
        refusing = SimpleNamespace(start_refusals=lambda s, t: ["理由"])
        with mock.patch.object(plugins, "PLUGINS", [(refusing, None)]), self.assertRaises(ValueError):
            plugins.check_start("s", 1)
        with mock.patch.object(plugins, "PLUGINS", []):
            plugins.check_start("s", 1)


if __name__ == "__main__":
    unittest.main()
