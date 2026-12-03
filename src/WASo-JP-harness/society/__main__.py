"""python -m society serve [--state PATH] | mcp | trial-state SOURCE TEST [--previous PREVIOUS]

serve：管理システムのサーバーを動かす。--state で、状態のデータベースのパスを決める（管理 GUI の試験に使う）。
mcp：Claude Code から stdio でつなぐ MCP の中継。サーバーが動いていなければ起動し、
     JSON-RPC の 1 行ごとに POST /mcp へ渡す。
trial-state：終わったセッションの Σ の写しから、管理 GUI の試験の Σ を作る（docs/society/design-trial.md）。
"""
import argparse
import json
import sys

from society import instance, launch


def relay():
    # Windows の既定の cp932 では日本語の JSON が壊れるので、両方向を UTF-8 にする。
    sys.stdin.reconfigure(encoding="utf-8")
    sys.stdout.reconfigure(encoding="utf-8")
    if not launch.ensure_server():
        print(f"WASo-JP harness のサーバーが起動しない。{instance.state_dir() / 'server.log'} を読む。", file=sys.stderr)
        sys.exit(1)
    for line in sys.stdin:
        if not line.strip():
            continue
        req = json.loads(line)
        try:
            status, body = launch.post("/mcp", req)
        except OSError:
            # サーバーが再起動したときは、起動し直してもう一度送る
            launch.ensure_server()
            status, body = launch.post("/mcp", req)
        if status == 200 and body:
            sys.stdout.write(body.decode("utf-8") + "\n")
            sys.stdout.flush()


def parser():
    p = argparse.ArgumentParser(prog="python -m society")
    sub = p.add_subparsers(dest="cmd")
    serve = sub.add_parser("serve")
    serve.add_argument("--state")
    sub.add_parser("mcp")
    trial = sub.add_parser("trial-state")
    trial.add_argument("source")
    trial.add_argument("test")
    trial.add_argument("--previous")
    return p


def main():
    args = parser().parse_args(sys.argv[1:] or ["serve"])
    if args.cmd == "serve":
        from society import server
        server.serve(args.state)
    elif args.cmd == "mcp":
        relay()
    elif args.cmd == "trial-state":
        from society import trials
        print(trials.make_test_state(args.source, args.test, args.previous))


if __name__ == "__main__":
    main()
