"""形 B：人間だけが実行できる操作の API の認可（docs/society/guard.md「形 B」、design-guard.md）。

人間の鍵 κ_h とワンタイムトークン τ は、メモリーにだけ置く。ファイルとログには書かない。
"""
import hmac
import secrets
import threading
from http.cookies import SimpleCookie

from society import HOST, instance


class Keys:
    """κ_h、τ、used(τ)、待ち受けるポートと、それを守るロック。モジュールは、このクラスのインスタンスを 1 個だけ持つ。"""

    def __init__(self):
        self.lock = threading.Lock()
        self.kappa = None
        self.tau = None
        self.used = False
        self.port = None


_keys = Keys()


def start(port=None):
    """κ_h, τ ← 256 ビットの乱数、used(τ) ← 偽。τ を返す。port は、このサーバーが待ち受けるポートである。"""
    with _keys.lock:
        _keys.kappa = secrets.token_hex(32)
        _keys.tau = secrets.token_hex(32)
        _keys.used = False
        _keys.port = port
        return _keys.tau


def own_port():
    # ファイル port は、同じ Σ のほかのサーバーが書き換えることがある。待ち受けるポートを優先する
    return _keys.port or instance.port()


def cookie_name():
    """waso_h_ポート。ブラウザーはクッキーをポートで区別しないので、同じ端末のほかのサーバーの鍵で上書きされないようにする。"""
    return f"waso_h_{own_port()}"


def origin():
    return f"http://{HOST}:{own_port()}"


def needs_human(method, path):
    """route(r) ∈ A_h：POST の /api/ のうち、/api/pair 以外。"""
    return method == "POST" and path.startswith("/api/") and path != "/api/pair"


def human_ok(headers):
    """(真か偽, 偽になった項)。cookie(r)[waso_h_ポート] = κ_h ∧ Origin(r) = O。"""
    jar = SimpleCookie(headers.get("Cookie") or "")
    name = cookie_name()
    sent = jar[name].value if name in jar else ""
    kappa = _keys.kappa or ""
    if not (kappa and hmac.compare_digest(sent, kappa)):
        return False, "cookie"
    if headers.get("Origin") != origin():
        return False, "origin"
    return True, None


def pair(token):
    """τ' = τ ∧ ¬used(τ) なら used(τ) ← 真にして Set-Cookie の値を返す。偽なら PermissionError を発生させる。"""
    with _keys.lock:
        if _keys.used:
            raise PermissionError("used")
        if not (_keys.tau and hmac.compare_digest(str(token or ""), _keys.tau)):
            raise PermissionError("mismatch")
        _keys.used = True
        pair_file().unlink(missing_ok=True)
        return f"{cookie_name()}={_keys.kappa}; HttpOnly; SameSite=Strict; Path=/"


def pair_file():
    # 既定のブラウザーが開かないときに人間が貼り付ける URL。Σ のディレクトリーはエージェントが読めない
    return instance.state_dir() / "pair.txt"


def write_pair_url(url):
    pair_file().write_text(url + "\n", encoding="utf-8")
