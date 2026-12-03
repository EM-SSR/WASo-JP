"""管理システムの HTTP サーバー。

| パス | 相手 |
|---|---|
| POST /mcp | Claude Code（MCP の JSON-RPC。stdio の中継から届く） |
| POST /hook | hooks/hook.py（フックのイベント） |
| /api/... | 管理 GUI。振り分けの表は routes.py にある |
| / | 管理 GUI の静的ファイル（gui/） |
"""
import json
import mimetypes
import re
import traceback
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from urllib.parse import parse_qs

from society import (
    HARNESS,
    HOST,
    compose,
    flow,
    history,
    hooks,
    human_api,
    instance,
    launch,
    plugins,
    push,
    routes,
    store,
    tools,
    trials,
)

GUI = HARNESS / "gui"
PROTOCOL = "2025-06-18"
TYPES = {".js": "text/javascript", ".mjs": "text/javascript", ".css": "text/css", ".html": "text/html"}


# ---- MCP ----

def call_tool(params):
    try:
        return tools.call(params.get("name"), dict(params.get("arguments") or {})), False
    except tools.ToolError as e:
        return str(e), True
    # 引数の誤りなどでサーバーが終わると、セッションの全てのツールが切れる
    except Exception as e:  # noqa: BLE001  ツールの呼出しごとに、どの誤りもエラーの結果にして、サーバーを止めない
        return f"{type(e).__name__}: {e}", True


def mcp(req):
    method, rid = req.get("method"), req.get("id")
    if rid is None:
        return None
    if method == "initialize":
        result = {"protocolVersion": req.get("params", {}).get("protocolVersion", PROTOCOL),
                  "capabilities": {"tools": {}},
                  "serverInfo": {"name": "waso", "version": "1"}}
    elif method == "tools/list":
        result = {"tools": [{"name": n, "description": d, "inputSchema": s} for n, (d, s) in tools.TOOLS.items()]}
    elif method == "tools/call":
        text, err = call_tool(req.get("params", {}))
        result = {"content": [{"type": "text", "text": text}], "isError": err}
    elif method == "ping":
        result = {}
    else:
        return {"jsonrpc": "2.0", "id": rid, "error": {"code": -32601, "message": f"unknown method {method}"}}
    return {"jsonrpc": "2.0", "id": rid, "result": result}


# ---- 管理 GUI の状態 ----

def current_session():
    s = store.one("SELECT id FROM sessions ORDER BY started DESC LIMIT 1")
    return s["id"] if s else None


def chosen_session(query):
    """管理 GUI の URL の ?session= のセッション。値がないか、ないセッションのときは current_session()。
    ほかのプロジェクトのエージェントが同じ Σ にセッションを作ると、最も新しいセッションが入れ替わるからである。"""
    s = parse_qs(query).get("session", [None])[0]
    if s and store.one("SELECT id FROM sessions WHERE id = ?", s):
        return s
    # 値がないときは、最も新しくエージェントが起動したセッション。作業の止まったほかのプロジェクトのセッションを避ける
    active = store.one("SELECT s.id FROM sessions s JOIN agents a ON a.session = s.id ORDER BY a.started DESC LIMIT 1")
    return active["id"] if active else current_session()


def miss_rate(session):
    out = {}
    for c in ("W'", "N", "F"):
        r = store.one("SELECT COUNT(*) n, SUM(valid) v FROM jobs WHERE session = ? AND censor = ? "
                      "AND planted IS NOT NULL AND json_extract(planted, '$.generate') IS NULL "
                      "AND state IN ('done', 'missed')", session, c)
        out[c] = round(1 - (r["v"] or 0) / r["n"], 3) if r["n"] else None
    return out


def contexts_with_length(s):
    contexts = store.rows("SELECT * FROM contexts WHERE session = ? ORDER BY id", s)
    for c in contexts:
        try:
            c["length"] = len(compose.text_of(c))
        except OSError:
            # 組立ての後にファイルが移動または削除されたコンテクスト
            c["length"] = 0
    return contexts


def state(s=None):
    s = s or current_session()
    if s is None:
        return {"agents": [], "contexts": [], "messages": [], "censor_jobs": [], "tasks": [], "instructions": [],
                "miss_rate": {}, "grant": False, "mermaid": flow.mermaid(None), "session": None}
    jobs = store.rows("SELECT id, target, target_id, round, censor, state, valid, planted IS NOT NULL AS has_planted "
                      "FROM jobs WHERE session = ? ORDER BY id", s)
    for j in jobs:
        j["msg_id"] = j["target_id"] if j["target"] == "msg" else None
    return {
        "session": s,
        "goal": store.one("SELECT goal FROM sessions WHERE id = ?", s)["goal"],
        "agents": store.rows("SELECT * FROM agents WHERE session = ? ORDER BY started", s),
        "contexts": contexts_with_length(s),
        "messages": store.rows("SELECT * FROM messages WHERE session = ? ORDER BY id DESC", s),
        "reviews": store.rows("SELECT * FROM reviews WHERE session = ? ORDER BY id DESC", s),
        "censor_jobs": jobs,
        "tasks": store.rows("SELECT * FROM tasks WHERE session = ? ORDER BY id", s),
        "instructions": store.rows("SELECT * FROM instructions WHERE session = ? ORDER BY id DESC", s),
        "miss_rate": miss_rate(s),
        "grant": bool(store.one("SELECT grant_stop FROM sessions WHERE id = ?", s)["grant_stop"]),
        "pending": plugins.pending(),
        "mermaid": flow.mermaid(s),
        **phase4_state(s),
    }


def phase4_state(s):
    """design-records.md「state() に追加する項目」。"""
    count, written = store.writes()
    boot = store.one("SELECT MAX(id) id, COUNT(*) n FROM events WHERE kind = 'server_start'")
    return {
        "write_count": count, "written_at": written, "boot": boot["id"], "server_starts": boot["n"],
        "launches": store.rows("SELECT * FROM launches WHERE session = ? AND agent_id IS NULL ORDER BY id", s),
        "rebuttals": store.rows("SELECT * FROM rebuttals WHERE session = ? ORDER BY id", s),
        "context_versions": store.rows("SELECT v.id, v.context_id, v.version, v.author, v.reverts, v.created "
                                       "FROM context_versions v JOIN contexts c ON c.id = v.context_id "
                                       "WHERE c.session = ? ORDER BY v.context_id, v.version", s),
        "transition_counts": history.counts(s),
        "trial": trials.open_state(s),
    }


# ---- HTTP ----

class Handler(BaseHTTPRequestHandler):
    def log_message(self, fmt, *args):
        pass

    def send(self, code, body, ctype="application/json; charset=utf-8", headers=None):
        data = body if isinstance(body, bytes) else json.dumps(body, ensure_ascii=False).encode("utf-8")
        self.send_response(code)
        self.send_header("Content-Type", ctype)
        for name, value in (headers or {}).items():
            self.send_header(name, value)
        self.send_header("Content-Length", str(len(data)))
        # サーバーを起動し直した後に、ブラウザーが古い版のビューのモジュールを使わないようにする
        self.send_header("Cache-Control", "no-cache")
        self.end_headers()
        self.wfile.write(data)

    def body(self):
        n = int(self.headers.get("Content-Length") or 0)
        return json.loads(self.rfile.read(n) or b"{}")

    def do_GET(self):
        try:
            self.get()
        except Exception as e:  # noqa: BLE001  HTTP の要求ごとに、どの誤りもエラーの応答にして、サーバーを止めない
            traceback.print_exc()
            self.send(500, {"error": f"{type(e).__name__}: {e}"})

    def get(self):
        path, _, query = self.path.partition("?")
        s = chosen_session(query)
        if path == "/api/state":
            return self.send(200, state(s))
        if path == "/api/events":
            return push.stream(self, lambda: state(s))
        try:
            out = routes.get_route(s, path, query)
        except KeyError as e:
            return self.send(404, {"error": f"見付からない：{e}"})
        if out is None:
            out = plugins.api_get(path, query)
        if out is not None:
            return self.send(200, out)
        return self.send_file(self.static(path))

    def static(self, path):
        """ハーネスの画面のファイルか、管理 GUI のファイル。なければ None。"""
        if m := re.fullmatch(r"/harness/([\w-]+)/(.+)", path):
            return plugins.gui_file(m.group(1), m.group(2))
        file = (GUI / (path.lstrip("/") or "index.html")).resolve()
        return file if GUI.resolve() in file.parents and file.is_file() else None

    def send_file(self, file):
        if file is None:
            return self.send(404, {"error": "not found"})
        # Windows の mimetypes はレジストリーを読み、.js を text/plain にすることがある
        ctype = TYPES.get(file.suffix) or mimetypes.guess_type(file.name)[0] or "application/octet-stream"
        if ctype.startswith("text/") or ctype.endswith("javascript"):
            ctype += "; charset=utf-8"
        return self.send(200, file.read_bytes(), ctype)

    def do_POST(self):
        path, _, query = self.path.partition("?")
        self.session = chosen_session(query)
        try:
            self.post(path, self.body())
        except Exception as e:  # noqa: BLE001  HTTP の要求ごとに、どの誤りもエラーの応答にして、サーバーを止めない
            traceback.print_exc()
            self.send(500, {"error": f"{type(e).__name__}: {e}"})

    def post(self, path, body):
        if path == "/mcp":
            out = mcp(body)
            return self.send(202, b"", "text/plain") if out is None else self.send(200, out)
        if path == "/hook":
            return self.send(200, hooks.handle(body))
        if path == "/api/pair":
            return self.pair(body)
        if human_api.needs_human("POST", path):
            ok, failed = human_api.human_ok(self.headers)
            if not ok:
                store.event(current_session(), "human_api_refused", path=path, failed=failed)
                reason = {"cookie": "人間の鍵のクッキーがないか、古い。サーバーの起動のときに開いたタブ（#pair=）でペアリングする。",
                          "origin": f"管理 GUI の外からの要求である（Origin が {human_api.origin()} と違う）。"}[failed]
                return self.refuse(path, 403, reason)
        return self.human_post(path, body)

    def human_post(self, path, body):
        """人間の POST。遷移の記録の e は API のパス、actor は h である。成功したら試験の課題の終わりを計算する。"""
        s = self.session
        try:
            with store.cause(f"POST {path}", "h"):
                out = plugins.api_post(path, body)
                if out is None:
                    out = routes.post_route(s, path, body)
        except ValueError as e:
            return self.refuse(path, 400, str(e))
        except KeyError as e:
            return self.refuse(path, 404, f"見付からない：{e}")
        if out is None:
            return self.refuse(path, 404, "見付からない。")
        trials.settle(s)
        return self.send(200, out)

    def refuse(self, path, code, reason):
        if path.startswith("/api/"):
            trials.count_error(current_session())
        return self.send(code, {"error": reason})

    def pair(self, body):
        try:
            cookie = human_api.pair(body.get("token"))
        except PermissionError as e:
            store.event(current_session(), "pair_refused", failed=str(e))
            return self.send(403, {"error": "ほかのクライアントが、先にセッショントークンを受け取った。", "failed": str(e)})
        return self.send(200, {"ok": True}, headers={"Set-Cookie": cookie})


class Server(ThreadingHTTPServer):
    # Windows の SO_REUSEADDR は、同じポートへの 2 個目の bind を通す。1 ポートに 1 プロセスを保つ。
    allow_reuse_address = False


def serve(state_path=None):
    # 前の版の launch.py は、サーバーをコンソールのないプロセスで起動した。そのプロセスが読み込んだ中継は、
    # 終わるまで前の版のまま起動する。そこで、コンソールのないサーバーは、表示しないコンソールを持つ子に代わる。
    if launch.without_console() and state_path is None:
        launch.spawn()
        return
    # 同じリポジトリーと同じ Σ のサーバーが既に動いていれば、2 個目は起動しない
    if state_path is None and launch.alive():
        print("同じ Σ のサーバーが既に動いているので、起動しない。", flush=True)
        return
    store.connect(state_path)
    plugins.init(store)
    port = instance.choose_port()
    tau = human_api.start(port)
    httpd = Server((HOST, port), Handler)
    store.event(current_session(), "server_start", port=port)
    url = f"http://{HOST}:{port}/"
    # ログには、ペアリングのトークンを含まない URL だけを書く
    print(f"WASo-JP harness: {url}", flush=True)
    human_api.write_pair_url(f"{url}#pair={tau}")
    webbrowser.open(f"{url}#pair={tau}")
    httpd.serve_forever()
