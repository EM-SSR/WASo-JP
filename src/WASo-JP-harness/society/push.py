"""GET /api/events のサーバープッシュ（Server-Sent Events）。

手順は docs/society/design-records.md「GET /api/events の手順」と、WAISO-Auth の gui-usability.md「サーバープッシュの手順」にある。
"""
import json
import time

from society import store

WAIT = 15
# 書き込みが続くときに、まとめて送るための待ち時間 t_c
SETTLE = 0.1
RETRY_MS = 1000


def frame(write_count, state):
    """1 個のイベント：id、event、data の 3 行と空行。"""
    data = json.dumps(state, ensure_ascii=False)
    return f"id: {write_count}\nevent: state\ndata: {data}\n\n".encode()


def stream(handler, state):
    """接続した直後と、書き込みの回数 ν が増えるごとに、state() を送る。接続が切れたら終える。"""
    handler.send_response(200)
    handler.send_header("Content-Type", "text/event-stream; charset=utf-8")
    handler.send_header("Cache-Control", "no-cache")
    handler.end_headers()
    out = handler.wfile
    try:
        out.write(f"retry: {RETRY_MS}\n\n".encode())
        seen, _ = store.writes()
        out.write(frame(seen, state()))
        out.flush()
        while True:
            now = store.wait_write(seen, WAIT)
            if now == seen:
                out.write(b": ping\n\n")
            else:
                time.sleep(SETTLE)
                seen, _ = store.writes()
                out.write(frame(seen, state()))
            out.flush()
    except OSError:
        return
