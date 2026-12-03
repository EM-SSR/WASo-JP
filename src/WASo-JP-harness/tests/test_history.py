"""条件 1 の遷移の記録 η と、書き込みの回数 ν と、GET /api/events の SSE（docs/society/design-tests.md）。"""
import json
import time
import unittest
import urllib.request

import sigma

from society import history, store


class HistoryTest(unittest.TestCase):
    def setUp(self):
        self.x = sigma.fresh()

    def test_write_count(self):
        count = store.writes()[0]
        store.insert("tasks", session=sigma.SESSION, title="a", state="未着手", owner="h")
        self.assertEqual(store.writes()[0], count + 1)
        store.many([("UPDATE tasks SET title = ? WHERE id = ?", ["b", self.x.t])] * 3)
        self.assertEqual(store.writes()[0], count + 2)
        store.rows("SELECT * FROM tasks")
        self.assertEqual(store.writes()[0], count + 2)

    def test_insert_and_same_value(self):
        store.insert("agents", id="N1", session=sigma.SESSION, role="ライター", name="n1", state="作業中")
        store.update("agents", "N1", state="作業中")
        rows = store.rows("SELECT * FROM transitions WHERE machine = 'agent' AND object_id = 'N1'")
        self.assertEqual([(r["from_state"], r["to_state"]) for r in rows], [(None, "作業中")])
        store.run("UPDATE agents SET state = '終了' WHERE id = 'N1'")
        self.assertEqual(len(store.rows("SELECT * FROM transitions WHERE object_id = 'N1'")), 2)

    def test_cause(self):
        with store.cause("e1", "a1"):
            store.update("tasks", self.x.t, state="完了")
        store.update("tasks", self.x.t, state="作業中")
        rows = store.rows("SELECT event, actor FROM transitions WHERE machine = 'task' AND object_id = ? ORDER BY id DESC "
                          "LIMIT 2", str(self.x.t))
        self.assertEqual(rows, [{"event": "system", "actor": "管理システム"}, {"event": "e1", "actor": "a1"}])

    def test_query_and_counts(self):
        store.update("tasks", self.x.t, state="完了")
        out = history.query(sigma.SESSION, {"obj": "task", "id": str(self.x.t)})
        self.assertEqual(out["total"], 2)
        self.assertEqual(out["transitions"][0]["to_state"], "完了")
        found = {(c["machine"], c["from_state"], c["to_state"]): c["n"] for c in history.counts(sigma.SESSION)}
        self.assertEqual(found[("task", "作業中", "完了")], 1)


class PushTest(unittest.TestCase):
    def setUp(self):
        self.x = sigma.fresh()
        self.client, self.stop_server, _ = sigma.serve()

    def tearDown(self):
        self.stop_server()

    def test_events(self):
        with urllib.request.urlopen(self.client.base + "/api/events", timeout=10) as res:
            lines = [res.readline().decode().rstrip("\n") for _ in range(5)]
            self.assertEqual(lines[0], "retry: 1000")
            first = int(lines[2].split(": ")[1])
            self.assertEqual(lines[3], "event: state")
            self.assertIn("write_count", json.loads(lines[4][len("data: "):]))
            start = time.time()
            store.insert("tasks", session=sigma.SESSION, title="新しい", state="未着手", owner="h")
            while True:
                line = res.readline().decode()
                if line.startswith("id: "):
                    self.assertGreater(int(line[4:]), first)
                    break
            self.assertLess(time.time() - start, 1.0)


if __name__ == "__main__":
    unittest.main()
