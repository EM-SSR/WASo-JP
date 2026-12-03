"""試験の Σ と試験のサーバー（docs/society/design-tests.md「試験のファイル」）。

ファイル名が test で始まらないので、unittest は試験として集めない。
"""
import json
import tempfile
import threading
import time
import urllib.error
import urllib.request
from pathlib import Path
from types import SimpleNamespace
from unittest import mock

from society import HOST, compose, human_api, plugins, server, store

SESSION = "s-phase4"
FILES = [{"path": "docs/society/README.md", "stage": 2}, {"path": "docs/society/decisions.md", "stage": 2}]


def fresh():
    """セッション s と、o、W（作業中）、E（W の子のエディター）、W_e（終了）と、m、m_p、r、ρ、t、c を作る。"""
    folder = Path(tempfile.mkdtemp())
    store.connect(folder / "state.db")
    # ハーネスの表も作る。前の試験のサーバープッシュの接続が、この Σ の state() を読むことがあるからである
    plugins.init(store)
    now = time.time()
    store.insert("sessions", id=SESSION, goal="試験", started=now)
    o = f"o:{SESSION}"
    for aid, parent, role, name, state in ((o, None, "オーケストレーター", "メインエージェント", "作業中"),
                                           ("W", o, "ライター", "ライター-1", "作業中"),
                                           ("E", "W", "エディター", "エディター W'-1", "作業中"),
                                           ("We", o, "ライター", "ライター-0", "終了")):
        store.insert("agents", id=aid, session=SESSION, parent=parent, role=role, name=name, state=state, started=now)
    m = store.insert("messages", session=SESSION, conv="c", snd="ライター-1", rcv="メインエージェント", act="send",
                     content="本文。", state="検閲中", round=1, findings=[])
    jobs = [store.insert("jobs", session=SESSION, target="msg", target_id=m, round=1, censor=c, state=st)
            for c, st in (("W'", "launched"), ("N", "ready"), ("F", "ready"))]
    store.update("agents", "E", job_id=jobs[0])
    mp = store.insert("messages", session=SESSION, conv="c", snd="ライター-1", rcv="メインエージェント", act="send",
                      content="確認待ちの本文。", state="確認待ち", round=4, findings=[])
    r = store.insert("reviews", session=SESSION, owner="ライター-1", kind="document", paths=["docs/society/README.md"],
                     units=[], round=1, state="対応中", findings=[{"fid": "1-1", "quote": "q", "rule": "Ⅰ-1"}])
    rho = store.insert("rebuttals", session=SESSION, review_id=r, round=1, finding={"fid": "1-1"}, reason="理由",
                       state="ready")
    t = store.insert("tasks", session=SESSION, title="作業", state="作業中", owner="ライター-1")
    c, _ = compose.create(SESSION, "ライター", "ライター-2", FILES, ["要点"], "指示")
    return SimpleNamespace(dir=folder, o=o, m=m, mp=mp, jobs=jobs, r=r, rho=rho, t=t, c=c)


class Client:
    """試験のサーバーへの要求。cookie と Origin は、人間のブラウザーの代わりに付ける。"""

    def __init__(self, base):
        self.base = base
        self.cookie = None

    def request(self, method, path, body=None, cookie=True, origin=True):
        headers = {"Content-Type": "application/json"}
        if cookie and self.cookie:
            headers["Cookie"] = self.cookie
        if origin is True:
            headers["Origin"] = self.base
        elif origin:
            headers["Origin"] = origin
        data = None if body is None else json.dumps(body).encode()
        req = urllib.request.Request(self.base + path, data=data, headers=headers, method=method)
        try:
            with urllib.request.urlopen(req, timeout=10) as res:
                return res.status, json.loads(res.read() or b"null"), dict(res.headers)
        except urllib.error.HTTPError as e:
            return e.code, json.loads(e.read() or b"null"), dict(e.headers)

    def pair(self, tau):
        status, _, headers = self.request("POST", "/api/pair", {"token": tau}, cookie=False)
        if status == 200:
            self.cookie = headers["Set-Cookie"].split(";")[0]
        return status, headers


def serve():
    """Server((HOST, 0), Handler) を別のスレッドで動かす。(client, 止める関数, τ) を返す。"""
    httpd = server.Server((HOST, 0), server.Handler)
    port = httpd.server_address[1]
    patch = mock.patch.object(human_api, "origin", lambda: f"http://{HOST}:{port}")
    patch.start()
    threading.Thread(target=httpd.serve_forever, daemon=True).start()
    tau = human_api.start()

    def stop():
        httpd.shutdown()
        httpd.server_close()
        patch.stop()

    return Client(f"http://{HOST}:{port}"), stop, tau
