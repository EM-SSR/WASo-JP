"""合格基準の条件 1：3 個の操作の事前条件、遷移、遷移の記録、dry_run（docs/society/design-tests.md）。"""
import unittest

import sigma

from society import censor, hooks, store, tools


class OperationsTest(unittest.TestCase):
    def setUp(self):
        self.x = sigma.fresh()
        self.client, self.stop_server, tau = sigma.serve()
        self.client.pair(tau)

    def tearDown(self):
        self.stop_server()

    def post(self, path, body=None):
        return self.client.request("POST", path, body or {})

    def dump(self):
        with store._state.lock:
            return list(store._state.conn.iterdump())

    def test_stop_preconditions(self):
        status, body, _ = self.post(f"/api/agent/{self.x.o}/stop")
        self.assertEqual(status, 400)
        self.assertIn("メインエージェント", body["error"])
        for agent in ("We", "nobody"):
            self.assertEqual(self.post(f"/api/agent/{agent}/stop")[0], 400)

    def test_dry_run_changes_nothing(self):
        before, count = self.dump(), store.writes()[0]
        status, eff, _ = self.post("/api/agent/W/stop", {"dry_run": True})
        self.assertEqual(status, 200)
        self.assertEqual(set(eff["agents"]), {"W", "E"})
        self.assertEqual((eff["messages"], eff["reviews"], eff["rebuttals"], eff["tasks"]),
                         ([self.x.m], [self.x.r], [self.x.rho], [self.x.t]))
        self.assertEqual(set(eff["jobs"]), set(self.x.jobs))
        self.assertEqual((self.dump(), store.writes()[0]), (before, count))

    def stop_w(self):
        count = store.writes()[0]
        status, _, _ = self.post("/api/agent/W/stop", {"note": "試験"})
        self.assertEqual(status, 200)
        return count

    def test_stop_transitions(self):
        count = self.stop_w()
        self.assertEqual(store.writes()[0], count + 1)
        state = {a["id"]: a["state"] for a in store.rows("SELECT id, state FROM agents")}
        self.assertEqual((state["W"], state["E"]), ("停止", "停止"))
        msg = lambda i: store.one("SELECT state FROM messages WHERE id = ?", i)["state"]
        self.assertEqual((msg(self.x.m), msg(self.x.mp)), ("取下げ", "確認待ち"))
        self.assertEqual(store.one("SELECT state FROM reviews WHERE id = ?", self.x.r)["state"], "取下げ")
        self.assertEqual({j["state"] for j in store.rows("SELECT state FROM jobs")}, {"cancelled"})
        self.assertEqual(store.one("SELECT owner, state FROM tasks WHERE id = ?", self.x.t), {"owner": "h", "state": "作業中"})
        self.assertEqual(store.one("SELECT COUNT(*) n FROM messages WHERE act = 'stop'")["n"], 2)
        rows = store.rows("SELECT * FROM transitions WHERE event = 'POST /api/agent/W/stop'")
        self.assertTrue(rows and all(r["actor"] == "h" for r in rows))
        self.assertIn(("agent", "W", "作業中", "停止"), {(r["machine"], r["object_id"], r["from_state"], r["to_state"]) for r in rows})

    def test_after_stop(self):
        self.stop_w()
        out = tools.call("waso_verdict", {"_agent": "E", "_session": sigma.SESSION, "job": self.x.jobs[0], "findings": []})
        self.assertIn("結果を受け取った", out)
        job = store.one("SELECT * FROM jobs WHERE id = ?", self.x.jobs[0])
        self.assertEqual((job["state"], job["agent_id"], job["findings"]), ("cancelled", "E", None))
        self.assertTrue(store.one("SELECT id FROM events WHERE kind = 'verdict_discarded'"))
        self.assertEqual(hooks.handle({"session_id": sigma.SESSION, "hook_event_name": "SubagentStop", "agent_id": "E"}), {})
        self.assertEqual(store.one("SELECT state FROM agents WHERE id = 'E'")["state"], "終了")
        with self.assertRaises(tools.ToolError):
            tools.call("waso_send", {"_agent": "W", "_session": sigma.SESSION, "content": "x", "to": "o"})

    def test_judgment_after_stop_is_discarded(self):
        store.update("rebuttals", self.x.rho, state="launched")
        self.stop_w()
        self.assertIsNone(censor.submit_judgment(self.x.rho, "J", "認める", "理由"))
        self.assertTrue(store.one("SELECT id FROM events WHERE kind = 'judgment_discarded'"))

    def test_ask(self):
        for agent, text in ((self.x.o, " "), ("We", "理由")):
            self.assertEqual(self.post(f"/api/agent/{agent}/ask", {"text": text})[0], 400)
        status, body, _ = self.post(f"/api/agent/{self.x.o}/ask", {"text": "理由"})
        self.assertEqual(status, 200)
        m = store.one("SELECT * FROM messages WHERE id = ?", body["msg"])
        self.assertEqual((m["act"], m["state"]), ("ask", "送信済み"))
        self.assertTrue(store.one("SELECT id FROM transitions WHERE machine = 'msg' AND object_id = ? AND from_state IS NULL",
                                  str(body["msg"])))
        text = "\n".join(tools.deliver(sigma.SESSION, "o"))
        self.assertIn(f'waso_send(to="h", reply={body["msg"]})', text)

    def test_revert(self):
        c = self.x.c
        self.assertEqual(self.post(f"/api/context/{c}/revert", {"version": 0})[0], 400)
        files = list(reversed(sigma.FILES))
        self.assertEqual(self.post(f"/api/context/{c}", {"files": files})[0], 200)
        self.assertEqual(self.post(f"/api/context/{c}/revert", {"version": 1})[0], 400)
        status, body, _ = self.post(f"/api/context/{c}/revert", {"version": 0})
        self.assertEqual((status, body), (200, {"version": 2}))
        v = {r["version"]: r for r in store.rows("SELECT * FROM context_versions WHERE context_id = ?", c)}
        self.assertEqual((v[2]["files"], v[2]["reverts"]), (v[0]["files"], 0))
        self.assertEqual(store.one("SELECT files FROM contexts WHERE id = ?", c)["files"], v[0]["files"])
        self.assertTrue(store.one("SELECT id FROM transitions WHERE machine = 'ctx' AND from_state = '版 1' "
                                  "AND to_state = '版 2' AND actor = 'h'"))

    def test_revert_refusals(self):
        c = self.x.c
        store.update("contexts", c, status="sent")
        status, body, _ = self.post(f"/api/context/{c}/revert", {"version": 0})
        self.assertEqual(status, 400)
        self.assertIn("送信済み", body["error"])
        store.update("contexts", c, status="draft")
        self.post(f"/api/context/{c}", {"instruction": "新しい指示"})
        store.run("UPDATE context_versions SET files = ? WHERE context_id = ? AND version = 0",
                  store.arg([{"path": "docs/no-such-file.md", "stage": 2}]), c)
        status, body, _ = self.post(f"/api/context/{c}/revert", {"version": 0})
        self.assertEqual(status, 400)
        self.assertIn("ファイル", body["error"])


if __name__ == "__main__":
    unittest.main()
