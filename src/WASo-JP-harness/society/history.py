"""遷移の記録 H と events の読み出し（docs/society/design-gui.md「遷移の履歴のビュー」、design-records.md）。"""
from society import store

LIMIT = 500
# 絞り込みの名前 → H の列
FILTERS = {"obj": "machine", "id": "object_id", "actor": "actor"}


def where(session, query):
    """session と絞り込みの条件を、WHERE の文と引数にする。since は時刻（UNIX の秒）である。"""
    parts, args = ["session = ?"], [session]
    for name, column in FILTERS.items():
        if query.get(name):
            parts.append(f"{column} = ?")
            args.append(str(query[name]))
    if query.get("since"):
        parts.append("at >= ?")
        args.append(float(query["since"]))
    return " AND ".join(parts), args


def query(session, filters, limit=LIMIT):
    """{"transitions": 新しい順の limit 行, "events": events の行, "total": 絞り込みに合う H の数}。"""
    cond, args = where(session, filters)
    total = store.one(f"SELECT COUNT(*) n FROM transitions WHERE {cond}", *args)["n"]
    transitions = store.rows(f"SELECT * FROM transitions WHERE {cond} ORDER BY id DESC LIMIT ?", *args, limit)
    kind = filters.get("kind")
    since = float(filters.get("since") or 0)
    events = store.rows("SELECT * FROM events WHERE session = ? AND t >= ? AND (? IS NULL OR kind = ?) "
                        "ORDER BY id DESC LIMIT ?", session, since, kind, kind, limit)
    return {"transitions": transitions, "events": events, "total": total}


def counts(session):
    """N_x(s → s')：(状態機械, 前の状態, 後の状態) ごとの記録の数。"""
    return store.rows("SELECT machine, from_state, to_state, COUNT(*) n FROM transitions WHERE session = ? "
                      "GROUP BY machine, from_state, to_state", session)
