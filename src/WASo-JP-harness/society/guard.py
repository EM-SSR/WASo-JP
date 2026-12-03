"""形 A：PreToolUse によるツールの呼出しの拒否（docs/society/guard.md、guard-exempt.md、design-guard.md）。

停止したエージェントの、Ω_r の外のツールの呼出しと、管理システムに達する経路の文字列 λ ∈ Λ を含む呼出しを拒否する。
拒否しない集合 Ξ = Ξ_ens ∪ Ξ_pane ∪ Ξ_src は、メインエージェント o の呼出しだけを含む。
"""
import os
from pathlib import Path

from society import HARNESS, REPO, instance, store, tools

UI_PREFIXES = ("mcp__claude-in-chrome__", "mcp__computer-use__")
PANE_PREFIX = "mcp__Claude_Browser__"
PANE_JS = "mcp__Claude_Browser__javascript_tool"
RUNNABLE_EXTENSIONS = (".py", ".ps1", ".psm1", ".bat", ".cmd", ".sh", ".js", ".mjs", ".cjs", ".ts", ".html")
FILE_TOOLS = ("Edit", "Write", "NotebookEdit", "MultiEdit")
# T_file：Ξ_src の対象のツール（guard-exempt.md）
SOURCE_TOOLS = ("Edit", "Write", "NotebookEdit")
SILENT = ("Read", "Grep", "Glob", "Agent")
SHELLS = ("Bash", "PowerShell")
RUN_ROUTES = ("hooks/hook.py", "-m society", "import society", "from society")
STATE_ROUTES = (".work/society", ".work/ports")


def norm(s):
    return s.lower().replace("\\", "/")


def state_routes():
    """Λ_state：既定の文字列と、今の状態のディレクトリーの絶対パス。WASO_STATE_DIR を別の場所にしても経路を拒否する。"""
    folder = instance.state_dir()
    return (*STATE_ROUTES, norm(os.path.realpath(folder)), norm(str(folder)))


def lambdas():
    """Λ = Λ_addr ∪ Λ_state ∪ Λ_run。Λ_addr は、このサーバーのポート P から作る。"""
    p = instance.port()
    return (f"127.0.0.1:{p}", f"localhost:{p}", f"[::1]:{p}", f"0.0.0.0:{p}", *state_routes(), *RUN_ROUTES)


def strings(value):
    if isinstance(value, str):
        return [value]
    if isinstance(value, dict):
        return [s for v in value.values() for s in strings(v)]
    if isinstance(value, list):
        return [s for v in value for s in strings(v)]
    return []


def file_text(tool_input):
    path = tool_input.get("file_path") or tool_input.get("notebook_path") or ""
    parts = [path]
    if path.lower().endswith(RUNNABLE_EXTENSIONS):
        parts += [tool_input.get(k) or "" for k in ("content", "new_string", "new_source")]
        parts += [e.get("new_string", "") for e in tool_input.get("edits") or []]
    return parts


def input_text(tool, tool_input):
    """norm(str(u))：判定に読む、入力の文字列の値の連結（guard.md の str(u) の表）。"""
    if tool in SILENT or tool.startswith("mcp__waso__"):
        return ""
    parts = file_text(tool_input) if tool in FILE_TOOLS else strings(tool_input)
    return norm("\n".join(parts))


def route_hit(tool, tool_input):
    """該当した λ か、T_ui か、j_pane。該当しなければ None。"""
    if tool.startswith(UI_PREFIXES):
        return "T_ui"
    if tool == PANE_JS:
        return "j_pane"
    text = input_text(tool, tool_input)
    return next((lam for lam in lambdas() if lam in text), None)


def ensure_command():
    """c_ens：サーバーを起動するだけのコマンド（design-guard.md「集合 Ξ」）。"""
    harness = HARNESS.as_posix()
    return f'py -3.12 "{harness}/hooks/ensure.py" {instance.port()} "{instance.state_dir().as_posix()}"'


def writer_stopped(session):
    return store.one("SELECT id FROM agents WHERE session = ? AND role = 'ライター' AND state = '停止'", session) is not None


def source_path(tool, tool_input):
    """Ξ_src：src/WASo-JP-harness/ の下で、Σ のディレクトリーの外のファイルか。"""
    if tool not in SOURCE_TOOLS:
        return False
    path = tool_input.get("file_path") or tool_input.get("notebook_path")
    if not path:
        return False
    q = norm(os.path.realpath(path))
    root = norm(os.path.realpath(HARNESS)) + "/"
    sigma = [norm(os.path.realpath(instance.state_dir())), norm(os.path.realpath(Path(REPO) / ".work" / "ports"))]
    return q.startswith(root) and not any(q.startswith(d) for d in sigma)


def exempt(session, agent, tool, tool_input):
    """u ∈ Ξ。"""
    if agent != "o":
        return False
    if tool in SHELLS and tool_input.get("command", "").strip() == ensure_command() and writer_stopped(session):
        return True
    if tool.startswith(PANE_PREFIX) and tool != PANE_JS:
        return True
    return source_path(tool, tool_input)


def stopped_reason(session, agent):
    me = tools.name_of(session, agent)
    note = store.one("SELECT content FROM messages WHERE session = ? AND rcv = ? AND act = 'stop' ORDER BY id DESC",
                     session, me)
    return ((note["content"] if note else "人間が、管理 GUI であなたの作業を止めた。")
            + "呼べるツールは " + "、".join(tools.OMEGA_R) + " だけである。作業を終える。")


def route_reason(session, agent, tool, hit):
    reason = (f"管理システムに達する経路（{hit}）を含む呼出しは拒否する。Σ は waso_state と waso_status で読む。"
              "人間だけが実行できる操作は、人間が管理 GUI で行う。")
    if agent == "o" and tool in SHELLS and writer_stopped(session):
        reason += f"\nサーバーを起動するときは、次のコマンドをそのまま実行する：{ensure_command()}"
    return reason


def guard_pre(session, agent, tool, tool_input):
    """deny(u) = deny_stop(u) ∨ deny_h^A(u)。拒否するときは理由の文を、しないときは None を返す。"""
    me = store.one("SELECT state FROM agents WHERE id = ?", agent)
    base = tool.split("__")[-1]
    if me and me["state"] == "停止" and base not in tools.OMEGA_R:
        hit, reason = "stopped", stopped_reason(session, agent)
    elif not exempt(session, agent, tool, tool_input) and (hit := route_hit(tool, tool_input)):
        reason = route_reason(session, agent, tool, hit)
    else:
        return None
    store.event(session, "guard_deny", tool=tool, hit=hit, agent=agent)
    return reason
