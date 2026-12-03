"""society/compose.py のコンテクストの編集と取消しの試験。"""
import unittest
from unittest import mock

import sigma

from society import compose, store


class ComposeTest(unittest.TestCase):
    def setUp(self):
        self.x = sigma.fresh()

    def test_edit_makes_a_new_version(self):
        compose.edit(self.x.c, points=["新しい要点"])
        self.assertEqual(compose.last_version(self.x.c), 1)
        self.assertEqual(store.one("SELECT points FROM contexts WHERE id = ?", self.x.c)["points"], ["新しい要点"])
        compose.edit(self.x.c, files=sigma.FILES[:1], instruction="別の指示")
        self.assertEqual(len(compose.versions(self.x.c)), 3)

    def test_revert_to_an_earlier_version(self):
        compose.edit(self.x.c, instruction="変えた指示")
        self.assertEqual(compose.revert(self.x.c, 0), 2)
        self.assertEqual(store.one("SELECT instruction FROM contexts WHERE id = ?", self.x.c)["instruction"], "指示")

    def test_revert_refusals(self):
        with self.assertRaises(compose.ComposeError):
            compose.revert(99999, 0)
        with self.assertRaises(compose.ComposeError):
            compose.revert(self.x.c, 5)
        for status in ("sent", "other"):
            store.update("contexts", self.x.c, status=status)
            with self.assertRaises(compose.ComposeError):
                compose.revert(self.x.c, 0)
        with self.assertRaises(compose.ComposeError):
            compose.edit(self.x.c, points=[])

    def test_valid_version(self):
        ctx = store.one("SELECT * FROM contexts WHERE id = ?", self.x.c)
        bad_order = {"files": [dict(sigma.FILES[0], stage=2), dict(sigma.FILES[1], stage=0)],
                     "points": [], "instruction": ""}
        self.assertEqual(compose.valid_version(ctx, bad_order), ["段階の順"])
        missing = {"files": [{"path": "no/such.md", "stage": 0}], "points": [], "instruction": ""}
        self.assertEqual(compose.valid_version(ctx, missing), ["ファイル"])
        with mock.patch.object(compose, "L_MAX", 10):
            self.assertIn("長さ", compose.valid_version(ctx, dict(missing, files=sigma.FILES)))

    def test_parts_and_preview(self):
        ctx = store.one("SELECT * FROM contexts WHERE id = ?", self.x.c)
        self.assertTrue(compose.parts(ctx))
        self.assertEqual(compose.preview(self.x.c, sigma.FILES, ["要点"], "指示")["limit"], compose.L_MAX)


if __name__ == "__main__":
    unittest.main()
