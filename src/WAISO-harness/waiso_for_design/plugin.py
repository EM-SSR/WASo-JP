"""Design のプロファイル（waiso_for_design）を管理システムにつなぐ。society/plugins.py が読む。

MCP のツールは持たない。検査は waiso_check から、工程は organize の工程のビューから使う。
API の redo は、評価の結果で ISO 9241-210 の活動 p に戻ったときのやり直し redo(p)（design/formalization.md「工程と成果物」）。
"""
from waiso import HARNESS
from waiso_auth import artifact, process
from waiso_for_design import DOMAIN, MODEL, PARENT, PROCESS_MD, rework

NAME = "waiso-for-design"
DEPENDS = ("waiso-for-docs",)
TOOLS: dict = {}
GUI = HARNESS / "gui" / "design"
GUI_VIEWS = {"name": NAME, "module": f"/harness/{NAME}/views.js",
             "views": [{"id": "design-redo", "title": "やり直し", "export": "createRedo"}]}
_store = None


def init(store):
    global _store
    import waiso_for_design.checks  # noqa: F401  読み込むと検査と型が waiso_auth に登録される

    _store = store
    artifact.depends(DOMAIN, PARENT)
    process.register(MODEL, PROCESS_MD, domain=DOMAIN)


def handlers():
    return {}


def api_get(path, query):
    if path == f"/api/{NAME}/activities":
        return rework.ACTIVITIES
    return None


def api_post(path, body):
    if path == f"/api/{NAME}/redo":
        return {"ok": True, "reopened": rework.redo(_store, body["root"], body["activity"])}
    return None


def hook_notes(name, tool_input):
    return []


def gui_file(rel):
    file = (GUI / rel).resolve()
    return file if GUI.resolve() in file.parents and file.is_file() else None
