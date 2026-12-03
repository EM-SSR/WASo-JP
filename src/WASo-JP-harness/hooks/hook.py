"""Claude Code の全てのフックのイベントを、管理システムの POST /hook へ渡す。

サーバーに届かないとき、ソサエティーに登録したセッションでは終了コード 2 で止める（検閲を飛ばさない）。
ほかのセッションでは何もしない。

.work/ports/<セッション ID> にポート番号を書いたセッションは、そのポートのサーバーへ渡す。
状態のディレクトリーは .work/society-<ポート番号> になる。
"""
import json
import os
import sys
from pathlib import Path

HARNESS = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(HARNESS))


def route(session):
    """セッションの環境。.work/ports/<セッション ID> があれば、そのポートと状態のディレクトリーを入れる。

    os.environ は書き換えず、写しを返す。このプロセスが起動するサーバーには、写しを渡す。
    """
    env = dict(os.environ)
    file = HARNESS.parent.parent / ".work" / "ports" / session
    if session and file.is_file():
        port = file.read_text(encoding="utf-8").strip()
        env["WASO_PORT"] = port
        env["WASO_STATE_DIR"] = str(HARNESS.parent.parent / ".work" / f"society-{port}")
    return env


def main():
    raw = sys.stdin.buffer.read().decode("utf-8")
    payload = json.loads(raw or "{}")
    session = payload.get("session_id", "")
    env = route(session)
    from society import instance, launch
    try:
        if not launch.alive(env) and launch.registered(session, env):
            launch.ensure_server(env=env)
        _, body = launch.post("/hook", payload, env=env)
    except OSError as e:
        if launch.registered(session, env):
            log = instance.state_dir(env) / "server.log"
            msg = f"WASo-JP harness のサーバーに届かない（{e}）。{log} を読む。\n"
            sys.stderr.buffer.write(msg.encode("utf-8"))
            sys.exit(2)
        return
    out = json.loads(body or b"{}")
    if out:
        sys.stdout.buffer.write(json.dumps(out, ensure_ascii=False).encode("utf-8"))

if __name__ == "__main__":
    main()
