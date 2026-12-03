"""エディターとジャッジのカナリア、生成的カナリア、統計のビューの試験（society/canary.py、docs/society/canary.md）。

Σ は一時のデータベースに作る。エージェントは起動せず、job と反論の状態を直接進める。
"""
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from society import canary, censor, store

SESSION = "s-canary"


def launch_all(target, target_id):
    for j in store.rows("SELECT id FROM jobs WHERE target = ? AND target_id = ? AND state = 'ready'", target, target_id):
        store.update("jobs", j["id"], state="launched")


def caught(job):
    """埋め込んだ主のカナリアの quote を引く指摘。"""
    return [{"quote": job["planted"]["quote"], "rule": job["planted"]["rule"], "basis": "x"}]


class CanaryTest(unittest.TestCase):
    def setUp(self):
        store.connect(Path(tempfile.mkdtemp()) / "state.db")
        store.insert("sessions", id=SESSION, goal="試験", started=0)

    def editor_jobs(self, mid):
        return [j for j in store.rows("SELECT * FROM jobs WHERE target = 'msg' AND target_id = ?", mid)
                if not canary.is_generation(j)]

    def round_four(self):
        mid, _ = censor.open_message(SESSION, "ライター", "メインエージェント", "send", "本文の段落。")
        store.run("DELETE FROM jobs")
        store.update("messages", mid, round=4)
        jobs = [censor.new_job(SESSION, "msg", mid, 4, c, text_for_plant="本文の段落。") for c in ("W'", "N", "F")]
        return mid, jobs

    def test_round_four_is_planted(self):
        _, jobs = self.round_four()
        self.assertTrue(all(store.one("SELECT planted FROM jobs WHERE id = ?", j)["planted"] for j in jobs))

    def test_missed_canary_in_round_four_needs_confirmation(self):
        with mock.patch.object(censor, "RETRIES", 0):
            mid, _ = self.round_four()
            launch_all("msg", mid)
            jobs = self.editor_jobs(mid)
            censor.submit_verdict(jobs[0]["id"], "e1", [])
            censor.submit_verdict(jobs[1]["id"], "e2", caught(jobs[1]))
            state = censor.submit_verdict(jobs[2]["id"], "e3", caught(jobs[2]))
        self.assertEqual(state, "確認待ち")

    def test_findings_on_canary_are_removed_and_generation_does_not_block(self):
        mid, _ = censor.open_message(SESSION, "ライター", "メインエージェント", "send", "本文の段落。")
        launch_all("msg", mid)
        for i, j in enumerate(self.editor_jobs(mid)):
            state = censor.submit_verdict(j["id"], f"e{i}", caught(j))
        # カナリアを作る job は launched のままでも、回の結果は出る
        self.assertEqual(state, "送信済み")
        self.assertEqual(store.one("SELECT findings FROM messages WHERE id = ?", mid)["findings"], [])

    def test_canary_text_is_stripped_before_submission(self):
        mid, _ = censor.open_message(SESSION, "ライター", "メインエージェント", "send", "本文の段落。")
        job = self.editor_jobs(mid)[0]
        store.update("messages", mid, content="本文の段落。\n\n" + job["planted"]["text"])
        censor.remove_canaries("msg", mid, SESSION)
        self.assertEqual(store.one("SELECT content FROM messages WHERE id = ?", mid)["content"], "本文の段落。")
        self.assertTrue(store.one("SELECT id FROM events WHERE kind = 'canary_removed'"))

    def test_generation_jobs_and_acceptance(self):
        _, jobs = censor.open_message(SESSION, "ライター", "メインエージェント", "send", "本文。")
        gen = [j for j in (store.one("SELECT * FROM jobs WHERE id = ?", i) for i in jobs) if canary.is_generation(j)]
        self.assertEqual(sorted(j["censor"] for j in gen), sorted(["W'", "N", "F", canary.JUDGE]))
        w = next(j for j in gen if j["censor"] == "W'")
        self.assertIn("waso_verdict", censor.job_prompt(w))
        store.update("jobs", w["id"], state="launched")
        censor.submit_verdict(w["id"], "g1", [
            {"text": "結果は、すぐに判る。", "quote": "判る", "rule": "Ⅰ-1", "basis": "解る、判る→分かる"},
            {"text": "引用が本文にない。", "quote": "ない語", "rule": "Ⅰ-1"},
            {"text": "担当の外のルール。", "quote": "外", "rule": "Ⅲ-2-ア"}])
        rows = store.rows("SELECT * FROM canaries")
        self.assertEqual([(r["quote"], r["state"]) for r in rows], [("判る", "trial")])
        j = next(j for j in gen if j["censor"] == canary.JUDGE)
        store.update("jobs", j["id"], state="launched")
        censor.submit_verdict(j["id"], "g2", [{"quote": "", "rule": "反論", "reason": "好みなので直さない。"}])
        self.assertEqual(store.one("SELECT COUNT(*) n FROM canaries WHERE kind = 'judge'")["n"], 1)

    def test_trial_canary_promoted_and_dropped(self):
        cid = store.insert("canaries", kind="editor", censor="W'", rule="Ⅰ-1", text="判る。", quote="判る", state="trial")
        planted = {"quote": "x", "text": "x", "trial": {"cid": cid, "quote": "判る", "text": "判る。"}}
        canary.record_trial(planted, 1, ["判る"], censor.overlaps)
        canary.record_trial(planted, 0, [], censor.overlaps)
        self.assertEqual(store.one("SELECT state FROM canaries WHERE id = ?", cid)["state"], "trial")
        canary.record_trial(planted, 1, ["判る"], censor.overlaps)
        self.assertEqual(store.one("SELECT state FROM canaries WHERE id = ?", cid)["state"], "active")
        drop = store.insert("canaries", kind="editor", censor="W'", rule="Ⅰ-1", text="y。", quote="y", state="trial")
        planted["trial"] = {"cid": drop, "quote": "y", "text": "y。"}
        canary.record_trial(planted, 1, [], censor.overlaps)
        canary.record_trial(planted, 1, [], censor.overlaps)
        self.assertEqual(store.one("SELECT state FROM canaries WHERE id = ?", drop)["state"], "rejected")


class JudgeCanaryTest(unittest.TestCase):
    def setUp(self):
        store.connect(Path(tempfile.mkdtemp()) / "state.db")
        store.insert("sessions", id=SESSION, goal="試験", started=0)
        self.rid = store.insert("reviews", session=SESSION, owner="ライター", kind="document", paths=["README.md"],
                                units=[], round=1, state="対応中", findings=[{"fid": "1-1", "quote": "q", "rule": "Ⅰ-1"}])
        self.rb = censor.open_rebuttal(SESSION, self.rid, "1-1", "引用が本文にない。")

    def launch(self):
        store.update("rebuttals", self.rb, state="launched")
        rb = store.one("SELECT * FROM rebuttals WHERE id = ?", self.rb)
        cans = canary.attach_judge(SESSION, rb)
        return censor.judge_prompt(rb, cans), cans

    def test_prompt_lists_all_ids(self):
        prompt, cans = self.launch()
        for x in [self.rb, *[c["id"] for c in cans]]:
            self.assertIn(f"rebuttal は {x}", prompt)

    def test_valid_judge_keeps_decision(self):
        _, cans = self.launch()
        censor.submit_judgment(self.rb, "j1", "認める", "引用がない。")
        self.assertEqual(store.one("SELECT state FROM rebuttals WHERE id = ?", self.rb)["state"], "judged")
        for c in cans:
            censor.submit_judgment(c["id"], "j1", "却下", "論法が誤り。")
        row = store.one("SELECT * FROM rebuttals WHERE id = ?", self.rb)
        self.assertEqual((row["state"], row["decision"], row["valid"]), ("done", "認める", 1))

    def test_judge_accepting_canary_is_retried_then_rejected(self):
        for attempt in range(censor.RETRIES + 1):
            _, cans = self.launch()
            censor.submit_judgment(self.rb, f"j{attempt}", "認める", "引用がない。")
            for c in cans:
                censor.submit_judgment(c["id"], f"j{attempt}", "認める", "もっともである。")
        row = store.one("SELECT * FROM rebuttals WHERE id = ?", self.rb)
        self.assertEqual((row["state"], row["decision"], row["valid"]), ("done", "却下", 0))
        self.assertEqual(row["retry"], censor.RETRIES)

    def test_retry_uses_only_the_new_canaries(self):
        _, cans = self.launch()
        censor.submit_judgment(self.rb, "j0", "認める", "引用がない。")
        for c in cans:
            censor.submit_judgment(c["id"], "j0", "認める", "もっともである。")
        self.assertEqual(store.one("SELECT state FROM rebuttals WHERE id = ?", self.rb)["state"], "ready")
        _, cans = self.launch()
        censor.submit_judgment(self.rb, "j1", "認める", "引用がない。")
        for c in cans:
            censor.submit_judgment(c["id"], "j1", "却下", "論法が誤り。")
        row = store.one("SELECT * FROM rebuttals WHERE id = ?", self.rb)
        self.assertEqual((row["state"], row["decision"], row["valid"]), ("done", "認める", 1))

    def test_generated_judge_trial_dropped_when_accepted(self):
        cid = store.insert("canaries", kind="judge", censor=canary.JUDGE, reason="好みなので直さない。", state="trial")
        _, cans = self.launch()
        censor.submit_judgment(self.rb, "j1", "却下", "指摘は正しい。")
        for c in cans:
            censor.submit_judgment(c["id"], "j1", "認める" if c["canary"]["role"] == "trial" else "却下", "理由。")
        self.assertEqual(store.one("SELECT state FROM canaries WHERE id = ?", cid)["state"], "rejected")

    def test_stats_views(self):
        _, cans = self.launch()
        censor.submit_judgment(self.rb, "j1", "却下", "指摘は正しい。")
        for c in cans:
            censor.submit_judgment(c["id"], "j1", "却下", "論法が誤り。")
        stats = store.stats(SESSION)
        self.assertEqual(set(stats), set(store.STATS_VIEWS))
        self.assertEqual(sum(r["rejected"] for r in stats["stats_judges"]), len(cans))
        self.assertEqual(stats["stats_rebuttals"], [{"session": SESSION, "decision": "却下", "n": 1}])


if __name__ == "__main__":
    unittest.main()
