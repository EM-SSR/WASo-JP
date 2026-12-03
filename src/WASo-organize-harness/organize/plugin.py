"""WASo-JP harness の管理システムにつなぐ口。society/plugins.py が読む。

ルートは、絶対パスか WASo-JP のリポジトリーからの相対パスで受け取る。
"""
from pathlib import Path
from urllib.parse import parse_qs

from organize import GUI, REPO, plan, rules, scan, tree

NAME = "organize"
STR = {"type": "string"}
LIST = {"type": "array", "items": STR}

TOOLS = {
    "waso_organize_scan": ("プロジェクトの構造を強い規則（docs/organize/rules.md の範囲 S）で検査する。",
                           {"root": STR}, ["root"]),
    "waso_organize_plan": ("プロジェクトを工程の表に登録する。model は ecss か、ほかのハーネスが足したモデル（waiso など）。",
                           {"root": STR, "model": STR}, ["root"]),
    "waso_organize_deliverable": ("成果物の状態、パス、依るファイル（traces）、除外の理由を変える。承認するときは、達した成熟度（maturity）を渡す。",
                                  {"root": STR, "code": STR, "state": STR, "path": STR, "traces": LIST,
                                   "reason": STR, "maturity": STR}, ["root", "code"]),
    "waso_organize_state": ("工程と成果物の状態を返す。承認の後に変わった成果物は「要更新」になる。",
                            {"root": STR}, ["root"]),
}

GUI_VIEWS = {"name": NAME, "module": f"/harness/{NAME}/views.js",
             "views": [{"id": "structure", "title": "構造", "export": "createStructure"},
                       {"id": "process", "title": "工程", "export": "createProcess"}]}

_store = None


def init(store):
    global _store
    _store = store
    store.script(plan.SCHEMA)
    plan.migrate(store)


def root_of(value):
    path = Path(value or ".")
    return tree.resolve(path if path.is_absolute() else REPO / path)


def handlers():
    def scan_tool(session, agent, root):
        return scan.text(scan.scan(root_of(root)))

    def plan_tool(session, agent, root, model="ecss"):
        plan.create(_store, root_of(root), model)
        return plan.text(plan.snapshot(_store, root_of(root)))

    def deliverable_tool(session, agent, root, code, **changes):
        proj = plan.project(_store, root_of(root))
        if proj is None:
            raise ValueError("先に waso_organize_plan でプロジェクトを登録する。")
        if changes.get("state") == "除外":
            # 除外の成果物はレビューの通過の条件を満たすので、エージェントだけでレビューを通せないように、除外は人間が決める
            raise ValueError("除外は、人間が管理 GUI の「工程」で決める。除外の理由を reason に書くと、GUI の成果物の欄に出る。")
        plan.update(_store, proj, code, **changes)
        return plan.text(plan.snapshot(_store, root_of(root)))

    def state_tool(session, agent, root):
        return plan.text(plan.snapshot(_store, root_of(root)))

    return {"waso_organize_scan": scan_tool, "waso_organize_plan": plan_tool,
            "waso_organize_deliverable": deliverable_tool, "waso_organize_state": state_tool}


def api_get(path, query):
    q = {k: v[0] for k, v in parse_qs(query).items()}
    if path == "/api/organize/scan":
        return scan.scan(root_of(q.get("root")))
    if path == "/api/organize/state":
        root = root_of(q.get("root"))
        return {"root": str(root), "plan": plan.snapshot(_store, root), "models": sorted(plan._MODELS),
                "levels": plan.MATURITY,
                "rules": rules.table(), "states": plan.STATES, "moves": {k: sorted(v) for k, v in plan.MOVES.items()}}
    return None


def api_post(path, body):
    root = root_of(body.get("root"))
    if path == "/api/organize/plan":
        plan.create(_store, root, body.get("model") or "ecss")
    elif path == "/api/organize/deliverable":
        proj = plan.project(_store, root)
        if proj is None:
            raise ValueError("先にプロジェクトを登録する。")
        plan.update(_store, proj, body["code"], state=body.get("state"), path=body.get("path"),
                    traces=body.get("traces"), reason=body.get("reason"), maturity=body.get("maturity"))
    else:
        return None
    return {"ok": True}


def hook_notes(name, tool_input):
    """Edit と Write の後に、書いたファイルとそのディレクトリーの指摘を返す。"""
    raw = tool_input.get("file_path") or ""
    if name not in ("Edit", "Write", "MultiEdit") or not raw:
        return []
    path = Path(raw).resolve()
    if not path.is_file() or REPO.resolve() not in path.parents:
        return []
    root = REPO.resolve()
    found = scan.file_findings(root, path)
    if name == "Write":
        kids = [k for k in path.parent.iterdir() if not tree.ignored(root, k)]
        found += [f for f in tree.check_dir(root, path.parent, kids) if f["rule"] in ("D-2", "D-3", "D-5")]
    if not found:
        return []
    return [f"{tree.rel(root, path)} の構造の指摘（docs/organize/rules.md）：\n"
            + "\n".join(f"- [{f['rule']}] {f['path']}{':' + str(f['line']) if f['line'] else ''} {f['message']}"
                        for f in found)]


def gui_file(rel):
    file = (GUI / rel).resolve()
    return file if GUI.resolve() in file.parents and file.is_file() else None
