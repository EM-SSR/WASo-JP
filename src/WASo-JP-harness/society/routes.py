"""管理 GUI の API の振り分け（docs/society/state-machine.md「管理システムの API」、design-operations.md「API と関数」）。

server.py は、この表を引いて要求を関数に振り分ける。表の関数は (セッション, 正規表現の一致, 本体か問合せ) を受け取る。
POST の表の全ての行は、人間だけが実行できる操作の API で、server.py が形 B の認可を先に行う。
"""
import re
from urllib.parse import parse_qs

from society import compose, history, instance, operations, plugins, store, trials


def context_of(m):
    ctx = store.one("SELECT * FROM contexts WHERE id = ?", int(m.group(1)))
    if ctx is None:
        raise KeyError(f"コンテクスト {m.group(1)}")
    return ctx


def decide(s, m, b):
    """確認待ちのメッセージの承認か差戻し。"""
    mid = int(b["msg_id"])
    msg = store.one("SELECT * FROM messages WHERE id = ?", mid)
    if msg is None or msg["state"] != "確認待ち":
        raise ValueError("確認待ちのメッセージを決める。")
    if b["decision"] == "approve":
        store.update("messages", mid, state="送信済み")
        if msg["act"] == "report":
            store.insert("reports", session=s, msg_id=mid, text=msg["content"])
    else:
        store.update("messages", mid, state="差戻し", round=min(msg["round"], 3))
    store.event(s, "human_decide", msg=mid, decision=b["decision"], note=b.get("note"))
    return {"ok": True}


def close_review(s, m, b):
    """人間が、ライターの手を離れたレビューを閉じる。approve は残った指摘を認めて完了に、withdraw は取下げにする。"""
    rid = int(m.group(1))
    rv = store.one("SELECT * FROM reviews WHERE id = ?", rid)
    if rv is None or rv["state"] in ("完了", "取下げ"):
        raise ValueError("閉じたレビューは決められない。")
    store.update("reviews", rid, state={"approve": "完了", "withdraw": "取下げ"}[b["decision"]])
    store.event(s, "human_review", review=rid, decision=b["decision"], note=b.get("note"))
    return {"ok": True}


def add_task(s, m, b):
    return {"task": store.insert("tasks", session=s, title=b["title"], state="未着手", owner="h")}


def set_task(s, m, b):
    if b["state"] == "作業中":
        plugins.check_start(s, int(m.group(1)))
    store.update("tasks", int(m.group(1)), state=b["state"])
    return {"ok": True}


def instruct(s, m, b):
    store.insert("instructions", session=s, text=b["text"], state="queued")
    store.event(s, "human_instruction", text=b["text"])
    return {"ok": True}


def grant(s, m, b):
    store.run("UPDATE sessions SET grant_stop = ? WHERE id = ?", int(bool(b["grant"])), s)
    store.event(s, "human_grant", grant=bool(b["grant"]))
    return {"ok": True}


def edit_context(s, m, b):
    compose.edit(int(m.group(1)), b.get("files"), b.get("points"), b.get("instruction"))
    return {"ok": True}


POST = [
    (r"/api/context/(\d+)/preview",
     lambda s, m, b: compose.preview(int(m.group(1)), b.get("files"), b.get("points"), b.get("instruction"))),
    (r"/api/context/(\d+)/revert", lambda s, m, b: {"version": compose.revert(int(m.group(1)), b["version"])}),
    (r"/api/context/(\d+)", edit_context),
    (r"/api/instruction", instruct),
    (r"/api/decide", decide),
    (r"/api/review/(\d+)", close_review),
    (r"/api/task", add_task),
    (r"/api/task/(\d+)", set_task),
    (r"/api/grant", grant),
    (r"/api/agent/([^/]+)/stop",
     lambda s, m, b: operations.stop(s, m.group(1), b.get("note", ""), bool(b.get("dry_run")))),
    (r"/api/agent/([^/]+)/ask", lambda s, m, b: operations.ask(s, m.group(1), b.get("text", ""))),
    (r"/api/trial", lambda s, m, b: trials.start(s, b.get("version", 0))),
    (r"/api/trial/(\d+)/task", lambda s, m, b: trials.task(int(m.group(1)), b["task"], b["action"])),
    (r"/api/trial/(\d+)/timing", lambda s, m, b: {"added": trials.timings(int(m.group(1)), b.get("rows") or [])}),
    (r"/api/trial/(\d+)/answer", lambda s, m, b: trials.answer(int(m.group(1)), b["kind"], b["values"])),
]

GET = [
    (r"/api/identity", lambda s, m, q: instance.identity()),
    (r"/api/stats", lambda s, m, q: store.stats(s)),
    (r"/api/history", lambda s, m, q: history.query(s, {k: v[0] for k, v in parse_qs(q).items()})),
    (r"/api/harnesses", lambda s, m, q: plugins.gui_views()),
    (r"/api/context/(\d+)/versions", lambda s, m, q: compose.versions(int(m.group(1)))),
    (r"/api/context/(\d+)/text", lambda s, m, q: {"text": compose.text_of(context_of(m))}),
    (r"/api/context/(\d+)/parts", lambda s, m, q: compose.parts(context_of(m))),
    (r"/api/trial/(\d+)", lambda s, m, q: trials.result(int(m.group(1)))),
]


def route(table, session, path, data):
    """表に該当するパスなら、その関数の値を返す。該当しなければ None を返す。"""
    for pattern, fn in table:
        if m := re.fullmatch(pattern, path):
            return fn(session, m, data)
    return None


def post_route(session, path, body):
    return route(POST, session, path, body)


def get_route(session, path, query):
    return route(GET, session, path, query)

