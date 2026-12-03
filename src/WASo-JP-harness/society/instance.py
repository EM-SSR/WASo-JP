"""管理システムの 1 個の起動（インスタンス）の、状態のディレクトリーとポート。

値は呼ぶたびに環境変数とファイルから読む。読み込みのときに決めないので、試験と hooks/hook.py は、
環境変数を書き換えずに、別の Σ と別のポートを使える。

複数の WASo-JP のリポジトリーで管理システムを動かすと、全てが既定のポート 8765 を使おうとする。
サーバーは、ほかのリポジトリーのサーバーが既定のポートを使っていれば、空いたポートを選び、
状態のディレクトリーの port に書く。クライアントは port を読み、GET /api/identity で同じリポジトリーのサーバーかを確かめる。
"""
import os
import socket
from pathlib import Path

from society import HOST, REPO

DEFAULT_PORT = 8765
# 既定のポートが使われていたときに探す範囲
SEARCH = 100


def state_dir(env=None):
    """Σ のディレクトリー。WASO_STATE_DIR は、動いているサーバーと別の Σ で試すときに使う。"""
    env = os.environ if env is None else env
    return Path(env.get("WASO_STATE_DIR") or REPO / ".work" / "society")


def port_file(env=None):
    return state_dir(env) / "port"


def port(env=None):
    """WASO_PORT、状態のディレクトリーの port、既定の値の順に読む。"""
    env = os.environ if env is None else env
    if env.get("WASO_PORT"):
        return int(env["WASO_PORT"])
    file = port_file(env)
    if file.is_file() and file.read_text(encoding="utf-8").strip().isdigit():
        return int(file.read_text(encoding="utf-8").strip())
    return DEFAULT_PORT


def base(env=None):
    return f"http://{HOST}:{port(env)}"


def identity(env=None):
    """GET /api/identity の値。同じリポジトリーと同じ Σ のサーバーだけを、自分のサーバーとみなす。"""
    return {"repo": str(REPO.resolve()), "state_dir": str(state_dir(env).resolve())}


def free(p):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        return s.connect_ex((HOST, p)) != 0


def choose_port(env=None):
    """サーバーが使うポート。WASO_PORT があればそれを使う。なければ既定の値から空いたポートを探し、port に書く。"""
    env = os.environ if env is None else env
    if env.get("WASO_PORT"):
        return int(env["WASO_PORT"])
    chosen = next((p for p in range(DEFAULT_PORT, DEFAULT_PORT + SEARCH) if free(p)), None)
    if chosen is None:
        raise OSError(f"ポート {DEFAULT_PORT}〜{DEFAULT_PORT + SEARCH - 1} に空きがない。")
    state_dir(env).mkdir(parents=True, exist_ok=True)
    port_file(env).write_text(str(chosen), encoding="utf-8")
    return chosen
