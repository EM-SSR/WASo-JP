"""人間の操作：エージェントの停止と、根拠の説明の要求（docs/society/design-operations.md、WAISO-Auth の決定 61）。

変更の取消しは、コンテクストの主題なので compose.py にある。
"""
import time

from society import MAIN, store

LIVE = ("起動", "作業中", "検閲待ち")
OPEN_MESSAGES = ("下書き", "強いルールで差戻し", "検閲中", "差戻し")
OPEN_REVIEWS = ("強いルール", "検閲中", "対応中", "強いルールで差戻し")
STOP_TEXT = "人間が、管理 GUI であなたの作業を止めた。"


def marks(values):
    return ", ".join("?" for _ in values) or "NULL"


def agent_row(session, agent_id):
    row = store.one("SELECT * FROM agents WHERE id = ? AND session = ?", agent_id, session)
    if row is None and agent_id == f"o:{session}":
        return {"id": agent_id, "name": MAIN, "state": "作業中", "role": "オーケストレーター"}
    return row


def targets(session, agent_id):
    """事前条件 a ∈ A_sub ∧ live(a) を確かめ、停止の対象 B（a と、動いている子孫）の行を返す。"""
    a = agent_row(session, agent_id)
    if a is None:
        raise ValueError(f"エージェント {agent_id} は、このセッションにない。")
    if a["name"] == MAIN:
        raise ValueError("メインエージェントは停止できない。チャットでセッションを中断する。")
    if a["state"] not in LIVE:
        raise ValueError(f"状態が {a['state']} のエージェントは停止できない。")
    found, queue = [a], [a["id"]]
    while queue:
        children = store.rows(f"SELECT * FROM agents WHERE session = ? AND parent IN ({marks(queue)})", session, *queue)
        live = [c for c in children if c["state"] in LIVE]
        found += live
        queue = [c["id"] for c in children]
    return found


def ids(sql, *args):
    return [r["id"] for r in store.rows(sql, *args)]


def effects(session, agents):
    """Eff(stop(a))：停止で状態が変わる対象の ID の列。"""
    names = [a["name"] for a in agents]
    messages = ids(f"SELECT id FROM messages WHERE session = ? AND snd IN ({marks(names)}) "
                   f"AND state IN ({marks(OPEN_MESSAGES)})", session, *names, *OPEN_MESSAGES)
    reviews = ids(f"SELECT id FROM reviews WHERE session = ? AND owner IN ({marks(names)}) "
                  f"AND state IN ({marks(OPEN_REVIEWS)})", session, *names, *OPEN_REVIEWS)
    jobs = ids(f"SELECT id FROM jobs WHERE state IN ('ready', 'launched') AND "
               f"((target = 'msg' AND target_id IN ({marks(messages)})) OR "
               f"(target = 'review' AND target_id IN ({marks(reviews)})))", *messages, *reviews)
    rebuttals = ids(f"SELECT id FROM rebuttals WHERE state IN ('ready', 'launched', 'judged') "
                    f"AND review_id IN ({marks(reviews)})", *reviews)
    tasks = ids(f"SELECT id FROM tasks WHERE session = ? AND owner IN ({marks(names)}) AND state = '作業中'",
                session, *names)
    return {"agents": [a["id"] for a in agents], "messages": messages, "reviews": reviews, "jobs": jobs,
            "rebuttals": rebuttals, "tasks": tasks}


def set_state(table, column, value, keys):
    return (f"UPDATE {table} SET {column} = ? WHERE id IN ({marks(keys)})", [value, *keys])


def stop(session, agent_id, note="", dry_run=False):
    """エージェントの停止。dry_run では Eff を返すだけで、Σ を変えない。"""
    agents = targets(session, agent_id)
    eff = effects(session, agents)
    if dry_run:
        return eff
    now = time.time()
    text = STOP_TEXT + (f"メモ：{note}" if note else "")
    statements = [set_state("agents", "state", "停止", eff["agents"]),
                  set_state("messages", "state", "取下げ", eff["messages"]),
                  set_state("reviews", "state", "取下げ", eff["reviews"]),
                  set_state("jobs", "state", "cancelled", eff["jobs"]),
                  set_state("rebuttals", "state", "cancelled", eff["rebuttals"]),
                  set_state("tasks", "owner", "h", eff["tasks"])]
    notice = ("INSERT INTO messages (session, conv, snd, rcv, act, content, state, round, findings, delivered, "
              "created) VALUES (?, ?, 'h', ?, 'stop', ?, '送信済み', 1, '[]', 0, ?)")
    statements += [(notice, [session, f"stop-{agent_id}", a["name"], text, now]) for a in agents]
    statements.append(("INSERT INTO events (session, t, kind, data) VALUES (?, ?, 'human_stop', ?)",
                       [session, now, store.arg({"agent": agent_id, "effects": eff, "note": note})]))
    store.many(statements)
    return eff


def ask(session, agent_id, text):
    """根拠の説明の要求。行為が ask のメッセージ m_q を足し、{"msg": id(m_q)} を返す。"""
    a = agent_row(session, agent_id)
    if a is None:
        raise ValueError(f"エージェント {agent_id} は、このセッションにない。")
    if a["state"] not in LIVE:
        raise ValueError(f"状態が {a['state']} のエージェントには、根拠の説明を求められない。")
    x = (text or "").strip()
    if not x:
        raise ValueError("求める説明の文を書く。")
    now = time.time()
    mid = store.many([
        (("INSERT INTO messages (session, conv, snd, rcv, act, content, state, round, findings, delivered, created) "
          "VALUES (?, ?, 'h', ?, 'ask', ?, '送信済み', 1, '[]', 0, ?)"),
         [session, f"ask-{int(now * 1000)}", a["name"], x, now]),
        ("INSERT INTO events (session, t, kind, data) VALUES (?, ?, 'human_ask', ?)",
         [session, now, store.arg({"agent": agent_id, "text": x})]),
    ])[0]
    return {"msg": mid}
