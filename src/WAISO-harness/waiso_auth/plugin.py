"""分野によらない審査（waiso_auth）を管理システムにつなぐ。society/plugins.py が読む。"""
from pathlib import Path
from urllib.parse import parse_qs

from waiso_auth import GUI, REPO, ops, process, rules, verify, views

NAME = "waiso-auth"
# organize は、工程の表を登録する先である（formalization/tree.md「読み込みの順序」）
DEPENDS = ("waiso", "organize")
_store = None
STR = {"type": "string"}

TOOLS = {
    "waiso_rules": ("規則の一覧を返す。standard（規格）、state（提案、承認、要確認、廃止）で絞れる。",
                    {"standard": STR, "state": STR}, []),
    "waiso_check": (("成果物のファイルを、承認した強いルールで検査する。target は、拡張子と YAML の type で型が決まらないときの型"
                     "（回路図、ドキュメント、要求仕様など）。domain は審査するプロファイルの分野（PCB、CAD、Design、SW、NW）で、"
                     "省くと型から決める。"), {"path": STR, "target": STR, "domain": STR}, ["path", "target"]),
    "waiso_request": ("取り消せない操作（製造のデータの書き出しなど）の承認を、人間に依頼する。結果は管理 GUI で決まる。",
                      {"kind": STR, "target": STR, "reason": STR}, ["kind", "target", "reason"]),
}

GUI_VIEWS = {"name": NAME, "module": f"/harness/{NAME}/views.js",
             "views": [{"id": "waiso-profiles", "title": "プロファイル", "export": "createProfiles"},
                       {"id": "waiso-findings", "title": "所見", "export": "createFindings"},
                       {"id": "waiso-ratings", "title": "評定", "export": "createRatings"},
                       {"id": "waiso-rules", "title": "ルール", "export": "createRules"},
                       {"id": "waiso-approvals", "title": "承認リクエスト", "export": "createApprovals"},
                       {"id": "waiso-tree", "title": "依存の木", "export": "createTree"}]}


def init(store):
    global _store
    _store = store
    rules.init(store)
    ops.init(store)
    verify.init(store)
    process.init(store)


def rules_text(standard=None, state=None):
    rows = [r for r in rules.table() if (not standard or r["規格"] == standard) and (not state or r["state"] == state)]
    if not rows:
        return "条件に合う規則はない。"
    return "\n".join(f"- {r['ID']}（{r['規格']} {r['箇条']}、{r['水準']}、{r['範囲']}、{r['state']}）：{r['規則']}"
                     for r in rows)


def gates(root):
    """organize のプロジェクトの pass_d(k)。成果物のパスはプロジェクトのルートからの相対で、所見のパスはリポジトリーからの相対である。"""
    from organize import plan
    from organize.plugin import root_of

    # organize は、プロジェクトをリポジトリーから解いた絶対パスで登録する。相対パスも同じ形に直す
    snap = plan.snapshot(_store, str(root_of(root)))
    if snap is None:
        return None
    base = Path(snap["root"]).resolve()

    def latest(rel):
        full = base / rel
        return verify.latest(full.relative_to(REPO).as_posix() if REPO in full.parents else str(full))

    return process.passes(snap, latest)


def handlers():
    def rules_tool(session, agent, standard=None, state=None):
        return rules_text(standard, state)

    def request_tool(session, agent, kind, target, reason):
        op_id = ops.request(kind, target, reason, agent or "o")
        return f"依頼 {op_id} を出した。人間が管理 GUI の「承認リクエスト」で決めるまで、操作を実行しない。"

    def check_tool(session, agent, path, target, domain=None):
        return verify.text(path, target, domain)

    return {"waiso_rules": rules_tool, "waiso_check": check_tool, "waiso_request": request_tool}


def pending():
    """管理 GUI の上の帯に出す、「承認リクエスト」のビューで人間が決める件数。"""
    n = len(ops.listing()) + sum(g["count"] for g in views.approval_groups())
    return [{"view": "waiso-approvals", "title": "承認リクエスト", "count": n}]


def api_get(path, query):
    q = {k: v[0] for k, v in parse_qs(query).items()}
    if path == f"/api/{NAME}/rules":
        return [r for r in rules.table() if not q.get("state") or r["state"] == q["state"]]
    if path == f"/api/{NAME}/findings":
        return verify.listing(q)
    if path == f"/api/{NAME}/ratings":
        return verify.ratings(q["path"], q.get("domain") or None)
    if path == f"/api/{NAME}/gates":
        return gates(q["root"])
    if path == f"/api/{NAME}/profiles":
        return views.profiles()
    if path == f"/api/{NAME}/tree":
        return views.tree()
    if path == f"/api/{NAME}/approvals":
        return {"groups": views.approval_groups(), "ops": ops.listing()}
    return None


def api_post(path, body):
    if path == f"/api/{NAME}/rules/decide":
        rules.decide(body["id"], body["state"], body.get("note", ""))
    elif path == f"/api/{NAME}/rules/decide-file":
        return {"ok": True, "decided": rules.decide_file(body["file"], body["state"], body.get("note", ""))}
    elif path == f"/api/{NAME}/findings/decide":
        verify.decide_human(body["rule"], body["sha256"], body["z"], body.get("note", ""))
    elif path == f"/api/{NAME}/ops/decide":
        ops.decide(int(body["id"]), body["state"], body.get("note", ""))
    else:
        return None
    return {"ok": True}


def hook_notes(name, tool_input):
    return []


def gui_file(rel):
    file = (GUI / rel).resolve()
    return file if GUI.resolve() in file.parents and file.is_file() else None
