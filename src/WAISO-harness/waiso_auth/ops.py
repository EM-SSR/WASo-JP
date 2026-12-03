"""取り消せない操作の承認（決定 11）。エージェントが依頼し、人間が管理 GUI で決める。

操作を実行するツールは、実行の前に approved() で承認を確かめ、実行の後に consume() で使い切る。
"""
import time

SCHEMA = """
CREATE TABLE IF NOT EXISTS waiso_ops (
  id INTEGER PRIMARY KEY, kind TEXT, target TEXT, reason TEXT, requested_by TEXT,
  state TEXT, note TEXT, created REAL, decided_at REAL);
"""
STATES = ("承認待ち", "承認", "却下", "実行済み")

_store = None


def init(store):
    global _store
    _store = store
    store.script(SCHEMA)


def request(kind, target, reason, by):
    if not reason.strip():
        raise ValueError("取り消せない操作の依頼には、理由を書く。")
    return _store.run("INSERT INTO waiso_ops (kind, target, reason, requested_by, state, created) "
                      "VALUES (?, ?, ?, ?, '承認待ち', ?)", kind, target, reason, by, time.time())


def decide(op_id, state, note=""):
    op = _store.one("SELECT * FROM waiso_ops WHERE id = ?", op_id)
    if op is None or op["state"] != "承認待ち" or state not in ("承認", "却下"):
        raise ValueError("承認リクエストの ID と、状態（承認か却下）を渡す。")
    _store.run("UPDATE waiso_ops SET state = ?, note = ?, decided_at = ? WHERE id = ?", state, note, time.time(), op_id)


def approved(kind, target):
    """kind と target が一致し、まだ使っていない承認の ID。なければ None。"""
    op = _store.one("SELECT id FROM waiso_ops WHERE kind = ? AND target = ? AND state = '承認' ORDER BY id DESC",
                    kind, target)
    return op["id"] if op else None


def consume(op_id):
    _store.run("UPDATE waiso_ops SET state = '実行済み' WHERE id = ?", op_id)


def listing(states=("承認待ち",)):
    marks = ", ".join("?" for _ in states)
    return _store.rows(f"SELECT * FROM waiso_ops WHERE state IN ({marks}) ORDER BY id", *states)
