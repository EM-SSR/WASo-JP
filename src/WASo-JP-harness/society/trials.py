"""管理 GUI の試験（WAISO-Auth の決定 63、docs/society/design-trial.md、WAISO-Auth の gui-usability.md）。

試験の Σ、試験と課題、課題の終わりの条件、SUS と TLX と SA の得点、合否 pass(G_v) と前の版との比較 worse(G_v)。
"""
import json
import sqlite3
import time
from statistics import mean

from society import MAIN, store

# NUREG-0700 表 2.4 の行 r と、応答時間の最大値 θ_r（秒）
ROWS = {"操作器の作動": 0.10, "簡単な状態の問合せ": 2.0, "次のページの要求": 0.5, "エラーの通知": 2.0,
        "自動の処理への人の介入": 4.0}
TASKS_G0 = (1, 2, 6, 7)
TASKS = (1, 2, 3, 4, 5, 6, 7)
SUS_PASS = 80
TEST_WRITER = "試験のライター"
TEST_FILES = ("docs/society/README.md", "docs/society/decisions.md")


# ---- 得点 ----

def sus(answers):
    """SUS = 2.5(Σ_奇数 (x_k − 1) + Σ_偶数 (5 − x_k))。答えない項目は x_k = 3。"""
    x = [3 if a is None else int(a) for a in (list(answers) + [None] * 10)[:10]]
    return 2.5 * sum((v - 1) if k % 2 == 0 else (5 - v) for k, v in enumerate(x))


def tlx(ratings, weights):
    """TLX = (1/15) Σ w_i r_i。w_i は、15 通りの一対比較で尺度 i を選んだ数。"""
    if len(ratings) != 6 or len(weights) != 6 or sum(weights) != 15:
        raise ValueError("TLX は、6 個の評価と、合計が 15 の 6 個の重みで計算する。")
    return sum(w * r for w, r in zip(weights, ratings, strict=True)) / 15


# ---- 試験の Σ ----

def add_test_rows(session):
    """試験のライター、確認待ちのメッセージ、起動前のコンテクスト（版 v0 を持つ）を足す。"""
    now = time.time()
    store.insert("agents", id=f"trial-writer:{session}", session=session, parent=f"o:{session}", role="ライター",
                 name=TEST_WRITER, state="作業中", started=now)
    store.insert("messages", session=session, conv=f"{TEST_WRITER}-{MAIN}", snd=TEST_WRITER, rcv=MAIN, act="send",
                 content="試験のメッセージ。", state="確認待ち", round=4,
                 findings=[{"fid": "4-1", "censor": "N", "rule": "Ⅲ-3-キ", "quote": "試験", "message": "試験の指摘"}])
    files = [{"path": p, "stage": 2} for p in TEST_FILES]
    cid = store.insert("contexts", session=session, role="ライター", name="試験のコンテクスト", points=[],
                       files=files, instruction="試験の指示。", status="draft")
    store.insert("context_versions", context_id=cid, version=0, points=[], files=files,
                 instruction="試験の指示。", author=MAIN)


def copy_trials(previous_path):
    src = sqlite3.connect(previous_path)
    try:
        for table in ("trials", "trial_tasks", "timings"):
            cur = src.execute(f"SELECT * FROM {table}")
            names = [d[0] for d in cur.description]
            for row in cur.fetchall():
                store.run(f"INSERT INTO {table} ({', '.join(names)}) VALUES ({', '.join('?' for _ in names)})", *row)
    finally:
        src.close()


def make_test_state(source_path, test_path, previous_path=None):
    """終わったセッションの Σ の写しから、試験の Σ を作る。"""
    src, dst = sqlite3.connect(source_path), sqlite3.connect(test_path)
    try:
        src.backup(dst)
    finally:
        src.close()
        dst.close()
    store.connect(test_path)
    session = store.one("SELECT id FROM sessions ORDER BY started DESC LIMIT 1")["id"]
    add_test_rows(session)
    store.run("UPDATE sessions SET grant_stop = 0 WHERE id = ?", session)
    if previous_path:
        copy_trials(previous_path)
    return session


# ---- 課題の対象 ----

def sa_target(session):
    """課題 1 の対象と 3 個の正答：コンテクストの持ち主、メッセージの状態、確認待ちの数。"""
    owner = store.one("SELECT c.id cid, a.name FROM contexts c JOIN agents a ON a.context_id = c.id "
                      "WHERE c.session = ? AND c.status = 'sent' ORDER BY c.id DESC LIMIT 1", session)
    msg = store.one("SELECT id, state FROM messages WHERE session = ? AND snd != 'h' ORDER BY id DESC LIMIT 1", session)
    waiting = store.one("SELECT COUNT(*) n FROM messages WHERE session = ? AND state = '確認待ち'", session)["n"]
    return {"context": owner and owner["cid"], "message": msg and msg["id"],
            "answers": [owner and owner["name"], msg and msg["state"], waiting]}


def questions(target):
    return [f"コンテクスト {target['context']} を持つエージェントの名前は何ですか。",
            f"メッセージ {target['message']} の状態は何ですか。",
            "確認待ちのメッセージは何件ですか。"]


def targets(session):
    ctx = store.one("SELECT id FROM contexts WHERE session = ? AND status = 'draft' ORDER BY id DESC LIMIT 1", session)
    writer = store.one("SELECT id FROM agents WHERE session = ? AND name = ?", session, TEST_WRITER)
    waiting = store.one("SELECT id FROM messages WHERE session = ? AND state = '確認待ち' ORDER BY id DESC LIMIT 1",
                        session)
    c = ctx and ctx["id"]
    return {1: sa_target(session), 2: {"context": c}, 3: {"context": c}, 4: {"agent": writer and writer["id"]},
            5: {"agent": f"o:{session}"}, 6: {"message": waiting and waiting["id"]}, 7: {"session": session}}


# ---- 試験と課題 ----

def decoded(row):
    """trial_tasks の行。列 target は JSON である（jobs の列 target は文字列なので、store では戻さない）。"""
    if row is not None and isinstance(row.get("target"), str):
        row["target"] = json.loads(row["target"])
    return row


def task_rows(sql, *args):
    return [decoded(r) for r in store.rows(sql, *args)]


def task_one(sql, *args):
    return decoded(store.one(sql, *args))

def start(session, version):
    """試験を始める。課題の行を足し、課題 1 の質問の文を返す。"""
    v = int(version)
    tid = store.insert("trials", session=session, gui_version=v, started=time.time())
    found = targets(session)
    for tau in (TASKS_G0 if v == 0 else TASKS):
        store.insert("trial_tasks", trial=tid, task=tau, target=found[tau])
    tasks = task_rows("SELECT * FROM trial_tasks WHERE trial = ? ORDER BY task", tid)
    return {"trial": tid, "tasks": tasks, "questions": questions(found[1])}


def open_task(session):
    return task_one("SELECT tt.* FROM trial_tasks tt JOIN trials t ON t.id = tt.trial WHERE t.session = ? "
                     "AND tt.t_start IS NOT NULL AND tt.t_end IS NULL", session)


def version_count(cid):
    return store.one("SELECT MAX(version) n FROM context_versions WHERE context_id = ?", cid)["n"] or 0


def start_target(target):
    """課題を始めたときの対象の値。コンテクストの課題では、版の数 n0 を書く。"""
    return dict(target, n0=version_count(target["context"])) if target.get("context") else target


def task(trial, tau, action):
    """start：t_start と、対象の開始時の値を書く。quit：t_end を書き、success を 0 にする。"""
    row = task_one("SELECT * FROM trial_tasks WHERE trial = ? AND task = ?", trial, int(tau))
    if row is None:
        raise ValueError(f"試験 {trial} に課題 {tau} はない。")
    session = store.one("SELECT session FROM trials WHERE id = ?", trial)["session"]
    if action == "start":
        if open_task(session):
            raise ValueError("ほかの課題が開いている。終えるか、やめてから始める。")
        store.run("UPDATE trial_tasks SET t_start = ?, target = ? WHERE id = ?", time.time(),
                  store.arg(start_target(row["target"])), row["id"])
    elif action == "quit":
        store.run("UPDATE trial_tasks SET t_end = ?, success = 0 WHERE id = ?", time.time(), row["id"])
    else:
        raise ValueError("action は start か quit にする。")
    return task_one("SELECT * FROM trial_tasks WHERE id = ?", row["id"])


def same_content(cid, a, b):
    rows = store.rows("SELECT points, files, instruction FROM context_versions WHERE context_id = ? AND version IN (?, ?)",
                      cid, a, b)
    return len(rows) == 2 and rows[0] == rows[1]


def context_done(g, tau):
    n = version_count(g["context"])
    return n == g["n0"] + 1 and (tau == 2 or same_content(g["context"], n, g["n0"] - 1))


def done(row, session):
    """課題の終わりの条件（design-trial.md「課題の対象と、終わりの条件」）。課題 1 は answer が閉じる。"""
    g, tau = row["target"], row["task"]
    checks = {
        2: lambda: context_done(g, 2),
        3: lambda: context_done(g, 3),
        4: lambda: store.one("SELECT state FROM agents WHERE id = ?", g["agent"])["state"] == "停止",
        5: lambda: store.one("SELECT id FROM messages WHERE session = ? AND rcv = ? AND act = 'ask' AND created >= ?",
                             session, MAIN, row["t_start"]) is not None,
        6: lambda: store.one("SELECT state FROM messages WHERE id = ?", g["message"])["state"] != "確認待ち",
        7: lambda: bool(store.one("SELECT grant_stop FROM sessions WHERE id = ?", session)["grant_stop"]),
    }
    return tau in checks and checks[tau]()


def settle(session):
    """人間の POST が成功した後に、開いている課題の終わりの条件を計算する。"""
    row = open_task(session)
    if row and done(row, session):
        store.run("UPDATE trial_tasks SET t_end = ?, success = 1 WHERE id = ?", time.time(), row["id"])


def count_error(session):
    """人間の POST がエラーを返したら、開いている課題の errors に 1 を加える。"""
    row = open_task(session)
    if row:
        store.run("UPDATE trial_tasks SET errors = COALESCE(errors, 0) + 1 WHERE id = ?", row["id"])


def timings(trial, rows):
    unknown = [r["row"] for r in rows if r["row"] not in ROWS]
    if unknown:
        raise ValueError(f"表 2.4 の行にない：{'、'.join(unknown)}")
    store.many([("INSERT INTO timings (trial, row, seconds, at) VALUES (?, ?, ?, ?)",
                 [trial, r["row"], float(r["seconds"]), r.get("at") or time.time()]) for r in rows])
    return len(rows)


# ---- 回答と結果 ----

def answer_sa(trial, values):
    row = task_one("SELECT * FROM trial_tasks WHERE trial = ? AND task = 1", trial)
    correct = sum(str(a).strip() == str(b) for a, b in zip(values, row["target"]["answers"], strict=False))
    store.run("UPDATE trials SET sa = ? WHERE id = ?", correct / 3, trial)
    store.run("UPDATE trial_tasks SET t_end = COALESCE(t_end, ?), success = COALESCE(success, 1) WHERE id = ?",
              time.time(), row["id"])


def answer(trial, kind, values):
    """sa、sus、tlx の回答から得点を書く。sus と tlx がそろったら、pass と worse と ended を書く。"""
    t = store.one("SELECT * FROM trials WHERE id = ?", trial)
    if t is None:
        raise ValueError(f"試験 {trial} はない。")
    if kind == "sa":
        answer_sa(trial, values)
    elif kind == "sus":
        store.run("UPDATE trials SET sus = ? WHERE id = ?", sus(values), trial)
    elif kind == "tlx":
        store.run("UPDATE trials SET tlx = ? WHERE id = ?", tlx(values["ratings"], values["weights"]), trial)
    else:
        raise ValueError("kind は sa、sus、tlx のどれかにする。")
    store.event(t["session"], "trial_answer", trial=trial, answer=kind, values=values)
    out = result(trial)
    if out.get("answered"):
        store.run("UPDATE trials SET pass = ?, worse = ?, ended = ? WHERE id = ?", int(out["pass"]),
                  store.arg(out["worse"]), time.time(), trial)
    return out


def row_maxima(trial):
    found = {r["row"]: r for r in store.rows("SELECT row, MAX(seconds) max, COUNT(*) n FROM timings WHERE trial = ? "
                                             "GROUP BY row", trial)}
    return {r: {"max": found.get(r, {}).get("max"), "n": found.get(r, {}).get("n", 0), "theta": theta}
            for r, theta in ROWS.items()}


def task_scores(trial, common):
    """p_s、t̄、ē：両方の版で行える課題 T' の、成功の割合と、平均の所要時間とエラーの数。"""
    rows = [r for r in store.rows("SELECT * FROM trial_tasks WHERE trial = ?", trial) if r["task"] in common]
    if not rows:
        return {}
    return {"p_s": mean(r["success"] or 0 for r in rows), "t": mean(map(task_seconds, rows)),
            "e": mean(r["errors"] or 0 for r in rows)}


def task_seconds(r):
    """課題の所要時間。「やめる」を押した課題は、押した時刻までの時間である。"""
    start = r["t_start"] or 0
    return (r["t_end"] or start) - start


def task_set(trial):
    return {r["task"] for r in store.rows("SELECT task FROM trial_tasks WHERE trial = ?", trial)}


def worse(t):
    """worse(G_v)：前の版 G_{v-1} より悪くなった値の名前の列。比べる版がなければ None。"""
    prev = store.one("SELECT * FROM trials WHERE gui_version = ? AND ended IS NOT NULL ORDER BY id DESC LIMIT 1",
                     t["gui_version"] - 1)
    if prev is None:
        return None
    common = task_set(t["id"]) & task_set(prev["id"])
    now = dict(task_scores(t["id"], common), SA=t["sa"], TLX=t["tlx"])
    before = dict(task_scores(prev["id"], common), SA=prev["sa"], TLX=prev["tlx"])

    def known(y):
        return now.get(y) is not None and before.get(y) is not None

    return ([y for y in ("p_s", "SA") if known(y) and now[y] < before[y]]
            + [y for y in ("t", "e", "TLX") if known(y) and now[y] > before[y]])


def result(trial):
    """得点、行ごとの最大値、pass(G_v)、worse(G_v)。sus と tlx がそろうまでは {"answered": false}。"""
    t = store.one("SELECT * FROM trials WHERE id = ?", trial)
    if t is None or t["sus"] is None or t["tlx"] is None:
        return {"answered": False}
    rows = row_maxima(trial)
    passed = t["sus"] >= SUS_PASS and all(r["n"] >= 1 and r["max"] <= r["theta"] for r in rows.values())
    return {"answered": True, "trial": trial, "version": t["gui_version"], "sus": t["sus"], "tlx": t["tlx"],
            "sa": t["sa"], "rows": rows, "pass": passed, "worse": worse(t)}


def open_state(session):
    """state() の trial：開いている試験の ID と、開いている課題。なければ None。"""
    t = store.one("SELECT id FROM trials WHERE session = ? AND ended IS NULL ORDER BY id DESC LIMIT 1", session)
    if t is None:
        return None
    return {"id": t["id"], "task": open_task(session)}
