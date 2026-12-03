"""管理 GUI の試験が読む状態のデータ gui/tests/fixtures/state.json を、試験の Σ から書き出す。

画面の試験は、サーバーの代わりに、この JSON を GET の応答として返す。Σ の表の列を変えたら、このスクリプトで作り直す。

    cd src/WASo-JP-harness
    py -3.12 tests/gui_fixture.py
"""
import json
import sys
import time
from pathlib import Path

HARNESS = Path(__file__).resolve().parents[1]
sys.path[:0] = [str(HARNESS), str(HARNESS / "tests")]

import sigma

from society import compose, routes, server, store, trials

OUT = HARNESS / "gui" / "tests" / "fixtures" / "state.json"


def add_rows(x):
    """ビューの全ての種類の行を足す。状態は、各ビューの分岐を通るように選ぶ。"""
    s, now = sigma.SESSION, time.time()
    store.update("agents", "W", context_id=x.c)
    store.insert("agents", id="J", session=s, parent="W", role="ジャッジ", name="ジャッジ-1", state="終了",
                 job_id=x.rho, started=now)
    store.insert("agents", id="S", session=s, parent=x.o, role="ライター", name="ライター-3", state="停止", started=now)
    for state, act in (("送信済み", "send"), ("差戻し", "send"), ("送信済み", "report"), ("改訂済み", "post")):
        store.insert("messages", session=s, conv="c", snd="ライター-1", rcv="メインエージェント", act=act,
                     content=f"{state}の本文。", state=state, round=2, findings=[
                         {"fid": "2-1", "censor": "N", "rule": "Ⅰ-1", "quote": "本文", "basis": "根拠"}])
    store.insert("messages", session=s, conv="h-o", snd="h", rcv="メインエージェント", act="ask", content="根拠を聞く",
                 state="送信済み", round=1, findings=[])
    for state in ("完了", "確認待ち", "強いルールで差戻し", "取下げ"):
        store.insert("reviews", session=s, owner="ライター-1", kind="translation", paths=["docs/society/README.md"],
                     units=[], round=2, state=state, findings=[{"fid": "2-1", "censor": "F", "rule": "G-1", "quote": "q"}])
    store.update("rebuttals", x.rho, state="done", decision="認める", judge_reason="理由", valid=1)
    store.insert("rebuttals", session=s, review_id=x.r, round=1, finding={"fid": "1-1"}, reason="カナリア", state="done",
                 decision="却下", canary_of=x.rho, canary={"text": "段落", "origin": "rule", "role": "main",
                                                          "cid": None, "attempt": 0})
    store.update("jobs", x.jobs[1], state="done", valid=1, findings=[{"quote": "本文", "rule": "Ⅰ-1"}])
    store.update("jobs", x.jobs[2], state="missed", valid=0, findings=[])
    store.run("INSERT INTO canaries (kind, censor, rule, text, quote, basis, state, hits, misses, created) "
              "VALUES ('editor', 'N', 'Ⅰ-1', '段落', '段落', '根拠', 'trial', 1, 0, ?)", now)
    store.insert("tasks", session=s, title="終えた作業", state="完了", owner="ライター-1")
    store.insert("tasks", session=s, title="次の作業", state="未着手", owner="h")
    store.insert("instructions", session=s, text="人間の指示", state="queued")
    store.insert("instructions", session=s, text="読んだ指示", state="delivered")
    compose.edit(x.c, points=["直した要点"])
    store.event(s, "guard_deny", agent="W", tool="Bash")


def add_trial():
    trials.add_test_rows(sigma.SESSION)
    trial = trials.start(sigma.SESSION, 1)["trial"]
    return trial


def dump():
    x = sigma.fresh()
    add_rows(x)
    trial = add_trial()
    get = lambda path, query="": routes.get_route(sigma.SESSION, path, query)
    data = {
        "/api/state": server.state(),
        "/api/stats": get("/api/stats"),
        "/api/history": get("/api/history"),
        "/api/harnesses": [],
        f"/api/context/{x.c}/versions": get(f"/api/context/{x.c}/versions"),
        f"/api/context/{x.c}/text": get(f"/api/context/{x.c}/text"),
        f"/api/context/{x.c}/parts": get(f"/api/context/{x.c}/parts"),
        f"/api/trial/{trial}": get(f"/api/trial/{trial}"),
    }
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(json.dumps(data, ensure_ascii=False, indent=1, default=str) + "\n", encoding="utf-8")
    print(OUT)


if __name__ == "__main__":
    dump()
