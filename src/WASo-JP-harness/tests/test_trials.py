"""合格基準の条件 5 と 6：得点、pass(G_v)、worse(G_v)、課題の終わりの条件（docs/society/design-tests.md）。"""
import unittest

import sigma

from society import compose, operations, store, trials

GOOD = dict(trials.ROWS)
FLAT = {"ratings": [50] * 6, "weights": [5, 4, 3, 2, 1, 0]}


class ScoreTest(unittest.TestCase):
    def test_sus_and_tlx(self):
        self.assertEqual(trials.sus([5, 1] * 5), 100)
        self.assertEqual(trials.sus([3] * 9), 50)
        self.assertEqual(trials.tlx(**FLAT), 50)


class TrialTest(unittest.TestCase):
    def setUp(self):
        self.x = sigma.fresh()
        trials.add_test_rows(sigma.SESSION)

    def run_trial(self, version, rows=GOOD, sus=(5, 1) * 5):
        tid = trials.start(sigma.SESSION, version)["trial"]
        trials.timings(tid, [{"row": r, "seconds": s} for r, s in rows.items()])
        trials.answer(tid, "sus", list(sus))
        return tid, trials.answer(tid, "tlx", FLAT)

    def test_pass(self):
        self.assertTrue(self.run_trial(1)[1]["pass"])
        self.assertFalse(self.run_trial(1, sus=[4, 2, 4, 2, 4, 2, 4, 2, 4, 1])[1]["pass"])
        missing = dict(GOOD)
        missing.pop("エラーの通知")
        out = self.run_trial(1, rows=missing)[1]
        self.assertFalse(out["pass"])
        self.assertEqual(out["rows"]["エラーの通知"]["n"], 0)
        late = dict(GOOD, 操作器の作動=0.11)
        self.assertFalse(self.run_trial(1, rows=late)[1]["pass"])

    def test_not_answered(self):
        tid = trials.start(sigma.SESSION, 1)["trial"]
        self.assertEqual(trials.result(tid), {"answered": False})

    def finish(self, tid, tau, seconds, success=1):
        store.run("UPDATE trial_tasks SET t_start = 0, t_end = ?, success = ? WHERE trial = ? AND task = ?",
                  seconds, success, tid, tau)

    def test_worse(self):
        self.assertIsNone(self.run_trial(0)[1]["worse"])
        v0 = store.one("SELECT id FROM trials WHERE gui_version = 0")["id"]
        for tau in trials.TASKS_G0:
            self.finish(v0, tau, 10)
        store.run("UPDATE trials SET sa = 1 WHERE id = ?", v0)
        tid = trials.start(sigma.SESSION, 1)["trial"]
        for tau in trials.TASKS:
            self.finish(tid, tau, 20 if tau in trials.TASKS_G0 else 999, success=0 if tau == 4 else 1)
        store.run("UPDATE trials SET sa = ? WHERE id = ?", 2 / 3, tid)
        trials.timings(tid, [{"row": r, "seconds": s} for r, s in GOOD.items()])
        trials.answer(tid, "sus", [5, 1] * 5)
        out = trials.answer(tid, "tlx", FLAT)
        self.assertEqual(set(out["worse"]), {"t", "SA"})
        self.assertEqual(set(store.one("SELECT worse FROM trials WHERE id = ?", tid)["worse"]), {"t", "SA"})

    def test_task_conditions(self):
        tid = trials.start(sigma.SESSION, 1)["trial"]
        trials.task(tid, 4, "start")
        with self.assertRaises(ValueError):
            trials.task(tid, 5, "start")
        operations.stop(sigma.SESSION, "trial-writer:" + sigma.SESSION)
        trials.settle(sigma.SESSION)
        self.assertEqual(store.one("SELECT success FROM trial_tasks WHERE trial = ? AND task = 4", tid)["success"], 1)
        row = trials.task(tid, 2, "start")
        cid = row["target"]["context"]
        compose.edit(cid, instruction="変えた指示")
        trials.count_error(sigma.SESSION)
        trials.settle(sigma.SESSION)
        row = store.one("SELECT success, errors FROM trial_tasks WHERE trial = ? AND task = 2", tid)
        self.assertEqual((row["success"], row["errors"]), (1, 1))
        trials.task(tid, 3, "start")
        compose.revert(cid, 0)
        trials.settle(sigma.SESSION)
        self.assertEqual(store.one("SELECT success FROM trial_tasks WHERE trial = ? AND task = 3", tid)["success"], 1)

    def test_errors(self):
        with self.assertRaises(ValueError):
            trials.tlx([50] * 6, [1] * 6)
        tid = trials.start(sigma.SESSION, 1)["trial"]
        for tau, action in ((99, "start"), (2, "pause")):
            with self.assertRaises(ValueError):
                trials.task(tid, tau, action)
        with self.assertRaises(ValueError):
            trials.timings(tid, [{"row": "ない行", "seconds": 1}])
        with self.assertRaises(ValueError):
            trials.answer(99999, "sus", [])
        with self.assertRaises(ValueError):
            trials.answer(tid, "other", [])

    def test_quit_and_situation_awareness(self):
        tid = trials.start(sigma.SESSION, 1)["trial"]
        self.assertEqual(trials.task(tid, 2, "quit")["success"], 0)
        trials.task(tid, 1, "start")
        answers = trials.task_one("SELECT target FROM trial_tasks WHERE trial = ? AND task = 1", tid)["target"]["answers"]
        trials.answer(tid, "sa", [answers[0], "誤り", "誤り"])
        self.assertAlmostEqual(store.one("SELECT sa FROM trials WHERE id = ?", tid)["sa"], 1 / 3)
        self.assertEqual(trials.task_scores(tid, set()), {})

    def test_make_test_state_copies_earlier_trials(self):
        self.run_trial(1)
        previous = self.x.dir / "state.db"
        source = sigma.fresh().dir / "state.db"
        session = trials.make_test_state(source, self.x.dir / "test.db", previous)
        self.assertEqual(session, sigma.SESSION)
        self.assertEqual(store.one("SELECT COUNT(*) n FROM trials")["n"], 1)


if __name__ == "__main__":
    unittest.main()
