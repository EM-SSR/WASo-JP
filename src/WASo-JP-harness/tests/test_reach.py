"""合格基準の条件 4：完全情報の可視化 full(G) のデータの側（docs/society/design-tests.md「条件 4」）。

REACH は、表ごとに、その表を出すビューと、最初の画面からの操作の数 steps を持つ。
"""
import tempfile
import unittest
from pathlib import Path

import sigma

from society import compose, history, schema, server, store, trials

REACH = {
    "sessions": ("上の帯", 0), "launches": ("グラフ", 0), "agents": ("グラフのノードの選択", 1),
    "instructions": ("タスクと指示", 1), "events": ("遷移の履歴", 1), "transitions": ("遷移の履歴", 1),
    "trials": ("試験", 1), "trial_tasks": ("試験", 1), "timings": ("試験", 1),
    "messages": ("状態機械", 2), "reviews": ("状態機械", 2), "jobs": ("状態機械", 2), "rebuttals": ("状態機械", 2),
    "tasks": ("状態機械", 2), "contexts": ("状態機械", 2), "reports": ("状態機械", 2),
    "context_versions": ("メインエージェントの選択と、起動前のコンテクストの選択", 2),
    "canaries": ("統計", 1),
}
# Ω(Σ) から外す表：校閲の位置の記録（決定 73）と、ハーネスの表（ハーネスのビューが出す）
OUTSIDE = {"chat_watch"}
SOCIETY_TABLES = {line.split("(")[0].split()[-1] for line in schema.SCHEMA.splitlines() if "CREATE TABLE" in line}
SESSION_TABLES = ("agents", "messages", "reviews", "jobs", "rebuttals", "tasks", "contexts", "transitions")


class ReachTest(unittest.TestCase):
    def setUp(self):
        sigma.fresh()
        source = Path(tempfile.mkdtemp()) / "source.db"
        with store._state.lock:
            store._state.conn.execute("VACUUM INTO ?", (str(source),))
        trials.make_test_state(source, Path(tempfile.mkdtemp()) / "test.db")

    def test_every_table_is_reached_within_two_steps(self):
        tables = {r["name"] for r in store.rows("SELECT name FROM sqlite_master WHERE type = 'table'")}
        society = (tables & SOCIETY_TABLES) - OUTSIDE
        self.assertFalse(society - set(REACH), society - set(REACH))
        self.assertTrue(all(steps <= 2 for _, steps in REACH.values()))

    def visible(self, s, tid):
        """表ごとの、画面に出る行の ID。"""
        shown = dict(server.state(), transitions=history.query(s, {}, limit=10 ** 6)["transitions"],
                     context_versions=[v for c in store.rows("SELECT id FROM contexts") for v in compose.versions(c["id"])])
        keys = {"agents": "agents", "messages": "messages", "reviews": "reviews", "jobs": "censor_jobs",
                "rebuttals": "rebuttals", "tasks": "tasks", "contexts": "contexts", "transitions": "transitions",
                "context_versions": "context_versions"}
        out = {table: {row["id"] for row in shown[key]} for table, key in keys.items()}
        return dict(out, trials={tid})

    def test_every_row_is_shown(self):
        s = store.one("SELECT id FROM sessions ORDER BY started DESC LIMIT 1")["id"]
        tid = trials.start(s, 1)["trial"]
        for table, ids in self.visible(s, tid).items():
            sql = f"SELECT id FROM {table}" + (" WHERE session = ?" if table in SESSION_TABLES else "")
            rows = {r["id"] for r in store.rows(sql, *([s] if table in SESSION_TABLES else []))}
            self.assertEqual(rows - ids, set(), table)


if __name__ == "__main__":
    unittest.main()
