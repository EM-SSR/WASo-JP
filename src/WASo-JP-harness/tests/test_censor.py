"""society/censor.py のレビューの回、反論、ログの試験。

対象のファイルは、一時のディレクトリーをリポジトリーのルートにして置く。強いルールの検査は lint を走らせるので、置き換える。
"""
import json
import tempfile
import unittest
from pathlib import Path
from unittest import mock

import sigma

from society import canary, censor, media, store

DOC = "docs/a.md"
BODY = "# 見出し\n\n本文の段落。\n\n## 小見出し\n\n二つ目の段落。\n"
STRONG = [{"rule": "珍しい語", "quote": "判る", "line": 1, "check": "rarity", "message": "m", "rebuttable": True}]


def caught(job):
    return [{"quote": job["planted"]["quote"], "rule": job["planted"]["rule"], "basis": "x"}]


def editor_jobs(rid, rnd=None):
    rows = store.rows("SELECT * FROM jobs WHERE target = 'review' AND target_id = ?", rid)
    return [j for j in rows if not canary.is_generation(j) and (rnd is None or j["round"] == rnd)]


def launch(rid):
    for j in editor_jobs(rid):
        if j["state"] == "ready":
            store.update("jobs", j["id"], state="launched")


class CensorCase(unittest.TestCase):
    def setUp(self):
        self.x = sigma.fresh()
        self.repo = Path(tempfile.mkdtemp())
        for name, text in ((DOC, BODY), ("docs/b.py", '"""文書の文字列。"""\nx = 1  # noqa: E501 注記の文\n'),
                           ("docs/c.png", "")):
            (self.repo / name).parent.mkdir(parents=True, exist_ok=True)
            (self.repo / name).write_text(text, encoding="utf-8")
        self.patches = [mock.patch.object(censor, "REPO", self.repo), mock.patch.object(media, "REPO", self.repo),
                        mock.patch.object(censor, "strong_findings", return_value=[])]
        for p in self.patches:
            p.start()

    def tearDown(self):
        for p in self.patches:
            p.stop()

    def open(self, **kw):
        return censor.open_review(sigma.SESSION, "ライター-1", kw.pop("kind", "document"), [DOC], **kw)

    def finish_round(self, rid, findings=()):
        """全てのエディターがカナリアに気付き、findings を挙げる。最後の状態を返す。"""
        launch(rid)
        state = None
        for j in editor_jobs(rid):
            if j["state"] == "launched":
                state = censor.submit_verdict(j["id"], f"e{j['id']}", caught(j) + list(findings))
        return state


class TextTest(CensorCase):
    def test_python_prose_keeps_docstrings_and_comments(self):
        prose = censor.python_prose('"""文書。"""\nx = 1  # noqa: E501 注記\n')
        self.assertEqual(prose.splitlines(), ["文書。", "注記"])
        self.assertIn("注記の文", censor.review_text("docs/b.py"))
        self.assertEqual(censor.review_text("docs/c.png"), "")
        self.assertEqual(censor.review_text(DOC), BODY)

    def test_format_findings(self):
        self.assertEqual(censor.format_findings([{"rule": "R", "quote": "q", "basis": "b"}]), "- [S] R：「q」 b")

    def test_overlaps(self):
        self.assertTrue(censor.overlaps("本文", "本文の段落"))
        self.assertFalse(censor.overlaps("", "本文"))

    def test_tree_and_headings(self):
        text = censor.tree_and_headings([DOC])
        self.assertIn("docs/", text)
        self.assertIn("見出し 2 個", text)

    def test_log_range(self):
        self.assertEqual(censor.log_range(1), "reviews-1-32")
        self.assertEqual(censor.log_range(33), "reviews-33-64")


class ReferenceTest(CensorCase):
    def write(self, name, text):
        path = self.repo / "docs" / "md-ref" / name
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding="utf-8")
        return path

    def test_glossary_index_and_tables(self):
        index = self.write("X/glossary.md", "[表](glossary/a.md)\n")
        table = self.write("X/glossary/a.md", "| 英語 | 訳語 |\n")
        forms = self.write("X/forms.md", "対応表\n")
        self.write("X/std/1.qmd", "訳文\n")
        self.assertEqual(censor.reference_files(["docs/md-ref/X/std/1.qmd"]), [index, table.resolve(), forms])
        self.assertEqual(censor.glossary_tables(self.repo / "none.md"), [])

    def test_fallback_is_the_top_glossary(self):
        self.assertEqual(censor.reference_files([]), [self.repo / "docs" / "md-ref" / "glossary.md"])

    def test_translation_parts(self):
        self.write("glossary.md", "| 英語 | 訳語 |\n")
        (self.repo / "units").mkdir()
        (self.repo / "units" / "1.md").write_text("Source text.\n", encoding="utf-8")
        parts = censor.translation_parts({"units": [["units/1.md", DOC]], "paths": [DOC]})
        self.assertIn("Source text.", parts[-1])
        self.assertIn("| 英語 | 訳語 |", parts[0])


class OpenReviewTest(CensorCase):
    def test_strong_findings_return_without_editors(self):
        censor.strong_findings.return_value = STRONG
        _, state, found = self.open()
        self.assertEqual((state, found[0]["fid"]), ("強いルールで差戻し", "S1-1"))

    def test_missing_file_deletes_the_new_review(self):
        with self.assertRaises(ValueError):
            censor.open_review(sigma.SESSION, "ライター-1", "document", ["docs/none.md"])
        self.assertIsNone(store.one("SELECT id FROM reviews WHERE paths LIKE '%none.md%'"))

    def test_prompts_for_each_editor(self):
        (self.repo / "docs" / "md-ref").mkdir(parents=True)
        (self.repo / "docs" / "md-ref" / "glossary.md").write_text("| 英語 | 訳語 |\n", encoding="utf-8")
        rid, state, jobs = self.open(kind="translation", units=[])
        self.assertEqual(state, "検閲中")
        prompts = {j["censor"]: censor.job_prompt(j) for j in editor_jobs(rid)}
        self.assertIn("和訳", prompts["W'"])
        self.assertIn("ディレクトリーツリー", prompts["F"])
        self.assertIn(f"job は {jobs[0]}", prompts["W'"])

    def test_continues_needs_a_review_in_progress(self):
        with self.assertRaises(ValueError):
            self.open(continues=99999)

    def test_kept_words_are_not_found_again(self):
        censor.strong_findings.return_value = STRONG
        rid, _, _ = self.open()
        rb = censor.open_rebuttal(sigma.SESSION, rid, "S1-1", "固有名詞である。")
        store.update("rebuttals", rb, state="done", decision="認める")
        self.assertEqual(censor.strong_round(rid, 2, [DOC], new=False), [])


class RoundTest(CensorCase):
    def test_round_with_findings_then_completed(self):
        rid, _, _ = self.open(log="log")
        self.assertEqual(self.finish_round(rid, [{"quote": "本文の段落", "rule": "Ⅰ-1", "basis": "b"}]), "対応中")
        with self.assertRaises(ValueError):
            self.open(continues=rid)
        store.update("reviews", rid, seen_round=1)
        _, state, _ = self.open(continues=rid)
        self.assertEqual(state, "検閲中")
        self.assertEqual(self.finish_round(rid), "完了")
        log = json.loads((self.repo / "log" / "reviews-1-32" / f"review-{rid}.json").read_text(encoding="utf-8"))
        self.assertEqual(log["state"], "完了")

    def test_accepted_rebuttals_close_the_review(self):
        rid, _, _ = self.open()
        self.finish_round(rid, [{"quote": "本文の段落", "rule": "Ⅰ-1", "basis": "b"}])
        # 3 体のエディターが同じ指摘を挙げたので、3 件の全てに反論する
        fids = [f["fid"] for f in store.one("SELECT findings FROM reviews WHERE id = ?", rid)["findings"]]
        rbs = [censor.open_rebuttal(sigma.SESSION, rid, fid, "理由。") for fid in fids]
        with self.assertRaises(ValueError):
            self.open(continues=rid)
        for rb in rbs:
            store.update("rebuttals", rb, state="done", decision="認める")
        store.update("reviews", rid, seen_round=1)
        self.assertEqual(self.open(continues=rid)[1], "完了")

    def test_round_four_needs_confirmation(self):
        rid, _, _ = self.open()
        self.finish_round(rid, [{"quote": "本文の段落", "rule": "Ⅰ-1", "basis": "b"}])
        store.update("reviews", rid, round=censor.ROUNDS, seen_round=censor.ROUNDS)
        store.run("UPDATE jobs SET round = ? WHERE target = 'review' AND target_id = ?", censor.ROUNDS, rid)
        self.assertEqual(self.open(continues=rid)[1], "確認待ち")

    def test_missed_canary_is_retried(self):
        rid, _, _ = self.open()
        launch(rid)
        first = editor_jobs(rid)[0]
        self.assertIsNone(censor.submit_verdict(first["id"], "e1", []))
        retry = [j for j in editor_jobs(rid) if j["censor"] == first["censor"] and j["retry"] == 1]
        self.assertEqual(len(retry), 1)

    def test_verdict_states(self):
        rid, _, _ = self.open()
        job = editor_jobs(rid)[0]
        with self.assertRaises(ValueError):
            censor.submit_verdict(job["id"], "e1", [])
        store.update("jobs", job["id"], state="cancelled")
        self.assertIsNone(censor.submit_verdict(job["id"], "e1", []))
        self.assertEqual(store.one("SELECT agent_id FROM jobs WHERE id = ?", job["id"])["agent_id"], "e1")

    def test_planted_neighbors(self):
        rid, _, _ = self.open()
        job = next(j for j in editor_jobs(rid) if j["censor"] == "F")
        job["planted"] = dict(job["planted"], at=2)
        self.assertIn("# 見出し", censor.planted_neighbors(job))

    def test_canary_written_into_the_file_is_removed(self):
        rid, _, _ = self.open()
        planted = editor_jobs(rid)[0]["planted"]
        (self.repo / DOC).write_text(BODY + "\n\n" + planted["text"], encoding="utf-8")
        censor.remove_canaries("review", rid, sigma.SESSION)
        self.assertNotIn(planted["text"], (self.repo / DOC).read_text(encoding="utf-8"))


class MessageTest(CensorCase):
    def test_keep_words_go_to_the_word_editor(self):
        _, jobs = censor.open_message(sigma.SESSION, "ライター-1", "メインエージェント", "send", "本文。", keep=["判る"])
        job = store.one("SELECT * FROM jobs WHERE id = ?", jobs[0])
        self.assertIn("判る", censor.job_prompt(job))

    def test_revises_needs_a_rejected_message(self):
        with self.assertRaises(ValueError):
            censor.open_message(sigma.SESSION, "ライター-1", "o", "send", "本文。", revises=self.x.m)
        store.update("messages", self.x.m, state="差戻し")
        mid, _ = censor.open_message(sigma.SESSION, "ライター-1", "o", "send", "直した本文。", revises=self.x.m)
        self.assertEqual(store.one("SELECT round FROM messages WHERE id = ?", mid)["round"], 2)

    def test_report_is_recorded_when_sent(self):
        mid, _ = censor.open_message(sigma.SESSION, "メインエージェント", "人間", "report", "報告の文。")
        for j in store.rows("SELECT * FROM jobs WHERE target = 'msg' AND target_id = ?", mid):
            if not canary.is_generation(j):
                store.update("jobs", j["id"], state="launched")
                censor.submit_verdict(j["id"], "e", caught(j))
        self.assertEqual(store.one("SELECT text FROM reports WHERE msg_id = ?", mid)["text"], "報告の文。")


class RebuttalTest(CensorCase):
    def test_rebuttal_errors_and_replacement(self):
        censor.strong_findings.return_value = [dict(STRONG[0], rebuttable=False)]
        rid, _, _ = self.open()
        with self.assertRaises(ValueError):
            censor.open_rebuttal(sigma.SESSION, rid, "S1-1", "x")
        with self.assertRaises(ValueError):
            censor.open_rebuttal(sigma.SESSION, rid, "9-9", "x")
        old = censor.open_rebuttal(sigma.SESSION, self.x.r, "1-1", "前の理由。")
        censor.open_rebuttal(sigma.SESSION, self.x.r, "1-1", "新しい理由。")
        self.assertEqual(store.one("SELECT decision FROM rebuttals WHERE id = ?", old)["decision"], "置換")

    def test_judgment_states(self):
        with self.assertRaises(ValueError):
            censor.submit_judgment(self.x.rho, "j", "認める", "x")
        store.update("rebuttals", self.x.rho, state="launched")
        with self.assertRaises(ValueError):
            censor.submit_judgment(self.x.rho, "j", "保留", "x")
        store.update("rebuttals", self.x.rho, state="cancelled")
        self.assertIsNone(censor.submit_judgment(self.x.rho, "j", "認める", "x"))

    def test_prompt_marks_a_moved_file(self):
        rb = store.one("SELECT * FROM rebuttals WHERE id = ?", self.x.rho)
        self.assertIn("移されたか消された", censor.judge_prompt(rb))


if __name__ == "__main__":
    unittest.main()
