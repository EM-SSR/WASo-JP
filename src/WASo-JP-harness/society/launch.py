"""サーバーへの接続と、サーバーが動いていないときの起動。"""
import ctypes
import json
import os
import subprocess
import sys
import time
import urllib.error
import urllib.request

from society import HARNESS, instance


def post(path, payload, timeout=300, env=None):
    req = urllib.request.Request(instance.base(env) + path, data=json.dumps(payload, ensure_ascii=False).encode("utf-8"),
                                 headers={"Content-Type": "application/json"}, method="POST")
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.status, r.read()


def alive(env=None):
    """このリポジトリーと同じ Σ のサーバーが動いているか。ほかのリポジトリーのサーバーは、動いていないとみなす。"""
    try:
        with urllib.request.urlopen(instance.base(env) + "/api/identity", timeout=2) as r:
            return json.loads(r.read()) == instance.identity(env)
    except (urllib.error.URLError, OSError, ValueError):
        # エラーの応答（HTTPError も URLError の派生である）は、このリポジトリーのサーバーの応答とみなさない。
        # /api/identity は Σ を読まないので、自分のサーバーはエラーを返さない
        return False


def spawn(env=None):
    """サーバーのプロセスを、表示しないコンソールを持たせて起動する。

    コンソールを持たないプロセスの子は、npx や node のたびに新しいウィンドウを開く。
    子は親のコンソールを引き継ぐので、表示しないコンソールを持つサーバーの子は、ウィンドウを開かない。
    """
    folder = instance.state_dir(env)
    folder.mkdir(parents=True, exist_ok=True)
    flags = subprocess.CREATE_NO_WINDOW | subprocess.CREATE_NEW_PROCESS_GROUP if os.name == "nt" else 0
    with open(folder / "server.log", "ab") as log:
        subprocess.Popen([sys.executable, "-m", "society", "serve"], cwd=HARNESS, stdout=log, stderr=log,
                         stdin=subprocess.DEVNULL, creationflags=flags, close_fds=True,
                         env=None if env is None else dict(env))


def without_console():
    """Windows で、このプロセスがコンソールを持たないか。GetConsoleCP は、コンソールがないときに 0 を返す。"""
    return os.name == "nt" and ctypes.windll.kernel32.GetConsoleCP() == 0


def take_lock(lock, wait):
    """spawn.lock を作れたら真。起動の途中で落ちたプロセスの印は、wait 秒を過ぎたら古いものとして消す。"""
    lock.parent.mkdir(parents=True, exist_ok=True)
    if lock.exists() and time.time() - lock.stat().st_mtime > wait:
        lock.unlink(missing_ok=True)
    try:
        os.close(os.open(lock, os.O_CREAT | os.O_EXCL))
        return True
    except FileExistsError:
        return False


def wait_alive(wait, env):
    end = time.time() + wait
    while time.time() < end:
        if alive(env):
            return True
        time.sleep(0.5)
    return False


def ensure_server(wait=30, env=None):
    """サーバーが動いていなければ起動する。同時に動くフックがそれぞれ起動しないように、spawn.lock を作れた 1 個だけが起動する。"""
    if alive(env):
        return True
    lock = instance.state_dir(env) / "spawn.lock"
    owner = take_lock(lock, wait)
    try:
        if owner and not alive(env):
            spawn(env)
        return wait_alive(wait, env)
    finally:
        if owner:
            lock.unlink(missing_ok=True)


def registered(session, env=None):
    path = instance.state_dir(env) / "sessions.txt"
    return path.exists() and session in path.read_text(encoding="utf-8").split()
