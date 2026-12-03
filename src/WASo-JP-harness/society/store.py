"""状態 Σ を持つ SQLite のデータベース。

HTTP のスレッドが同時に書くので、全ての読み書きを一つのロックで直列にする。
JSON の列は、読むときに dict か list に戻す。
"""
import json
import sqlite3
import threading
import time
from contextlib import contextmanager

from society import MAIN, ORCHESTRATOR, instance
from society.schema import (
    ADDED_COLUMNS,
    JSON_COLUMNS,
    SCHEMA,
    STATS,
    STATS_VIEWS,
    VERSION_ZERO,
    transition_triggers,
)


class Database:
    """1 個の接続と、それを直列にするロック。モジュールは、このクラスのインスタンスを 1 個だけ持つ。

    書き込みの回数 ν と最後の書き込みの時刻 w を数え、Condition で待つ側に知らせる（design-records.md「書き込みの回数 ν」）。
    遷移の記録の e と actor は、スレッドごとの値として持つ。
    """

    def __init__(self):
        self.lock = threading.RLock()
        self.changed = threading.Condition(self.lock)
        self.conn = None
        self.count = 0
        self.written = 0.0
        self.cause = threading.local()

    def open(self, path):
        conn = sqlite3.connect(path, check_same_thread=False)
        conn.row_factory = sqlite3.Row
        conn.create_function("cause_event", 0, lambda: getattr(self.cause, "event", "system"))
        conn.create_function("cause_actor", 0, lambda: getattr(self.cause, "actor", "管理システム"))
        with self.lock:
            if self.conn is not None:
                self.conn.close()
            self.conn = conn

    def committed(self):
        """commit の後に、ロックの中で呼ぶ。"""
        self.count += 1
        self.written = time.time()
        self.changed.notify_all()


_state = Database()


def connect(path=None):
    if path is None:
        instance.state_dir().mkdir(parents=True, exist_ok=True)
    _state.open(path or instance.state_dir() / "state.db")
    _db = _state.conn
    _db.executescript(SCHEMA)
    for table, column, kind in ADDED_COLUMNS:
        names = {r[1] for r in _db.execute(f"PRAGMA table_info({table})")}
        if column not in names:
            _db.execute(f"ALTER TABLE {table} ADD COLUMN {column} {kind}")
    _db.executescript(STATS)
    _db.executescript(transition_triggers())
    _db.executescript(VERSION_ZERO)
    # 2026-11-21 に役割名を変えた。前の名前で記録したセッションも、同じ名前で読めるようにする。
    for old, new in (("o", MAIN),):
        for table, column in (("agents", "name"), ("messages", "snd"), ("messages", "rcv"), ("tasks", "owner"), ("launches", "caller")):
            _db.execute(f"UPDATE {table} SET {column} = ? WHERE {column} = ?", (new, old))
    for old, new in (("o", ORCHESTRATOR), ("書き手", "ライター"), ("校正者", "エディター"), ("判定", "ジャッジ")):
        _db.execute("UPDATE agents SET role = ? WHERE role = ?", (new, old))
    _db.commit()


def close():
    """接続を閉じる。Windows では、開いたままのデータベースのファイルを消せないので、試験の後片付けが呼ぶ。"""
    with _state.lock:
        if _state.conn is not None:
            _state.conn.close()
            _state.conn = None


@contextmanager
def cause(event, actor):
    """with の中の書き込みが起こす遷移の記録に、イベント e と actor を入れる。"""
    local = _state.cause
    before = (getattr(local, "event", None), getattr(local, "actor", None))
    local.event, local.actor = event, actor
    try:
        yield
    finally:
        local.event, local.actor = before
        if before[0] is None:
            del local.event, local.actor


def writes():
    """(ν, w)：起動してからの書き込みの回数と、最後の書き込みの時刻。"""
    with _state.lock:
        return _state.count, _state.written


def wait_write(after, timeout):
    """ν が after を超えるか、timeout 秒が過ぎるまで待ち、ν を返す。"""
    with _state.changed:
        _state.changed.wait_for(lambda: _state.count > after, timeout)
        return _state.count


def _row(r):
    d = dict(r)
    for k in JSON_COLUMNS & d.keys():
        if d[k] is not None:
            d[k] = json.loads(d[k])
    return d


def arg(v):
    """JSON の列に書く値。dict と list を JSON の文字列にする。"""
    return json.dumps(v, ensure_ascii=False) if isinstance(v, (dict, list)) else v


def rows(sql, *args):
    with _state.lock:
        return [_row(r) for r in _state.conn.execute(sql, [arg(a) for a in args])]


def one(sql, *args):
    r = rows(sql, *args)
    return r[0] if r else None


def run(sql, *args):
    with _state.lock:
        cur = _state.conn.execute(sql, [arg(a) for a in args])
        _state.conn.commit()
        _state.committed()
        return cur.lastrowid


def script(sql):
    with _state.lock:
        _state.conn.executescript(sql)
        _state.conn.commit()
        _state.committed()


def many(statements):
    """(sql, 引数の列) の列を、1 回の commit で実行する。途中で失敗したら、全てを取り消す。"""
    with _state.lock:
        try:
            ids = [_state.conn.execute(sql, [arg(a) for a in args]).lastrowid for sql, args in statements]
        except Exception:
            _state.conn.rollback()
            raise
        _state.conn.commit()
        _state.committed()
        return ids


def insert(table, **values):
    if table not in ("sessions", "agents", "events", "trials", "trial_tasks", "timings", "transitions"):
        values.setdefault("created", time.time())
    cols = ", ".join(values)
    marks = ", ".join("?" for _ in values)
    return run(f"INSERT INTO {table} ({cols}) VALUES ({marks})", *values.values())


def update(table, key, **values):
    sets = ", ".join(f"{k} = ?" for k in values)
    run(f"UPDATE {table} SET {sets} WHERE id = ?", *values.values(), key)


def stats(session=None):
    """統計のビューの行。session を渡すと、session の列を持つビューをそのセッションに絞る。"""
    out = {}
    for view in STATS_VIEWS:
        names = {r["name"] for r in rows(f"PRAGMA table_info({view})")}
        if session and "session" in names:
            out[view] = rows(f"SELECT * FROM {view} WHERE session = ?", session)
        else:
            out[view] = rows(f"SELECT * FROM {view}")
    return out


def event(session, kind, **data):
    run("INSERT INTO events (session, t, kind, data) VALUES (?, ?, ?, ?)",
        session, time.time(), kind, data)
