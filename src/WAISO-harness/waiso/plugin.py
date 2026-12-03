"""規格のデータ（waiso）を管理システムにつなぐ。society/plugins.py が読む。"""
from collections import Counter
from pathlib import Path

from waiso import GUI, quotes, rules, standards

NAME = "waiso"
DEPENDS = ()

TOOLS: dict = {
    "waiso_standards": ("WAISO が使う規格の一覧を返す。版、対応する JIS、無料の原文の数、水準ごとの規則の数を含む。", {}, []),
}

GUI_VIEWS = {"name": NAME, "module": f"/harness/{NAME}/views.js",
             "views": [{"id": "waiso-standards", "title": "規格", "export": "createStandards"}]}


def init(store):
    pass


def standards_rows():
    count = Counter((r["規格"], r["水準"]) for r in rules.rows())
    return [dict(s, files=standards.sources(s), rules={lv: count[(s["id"], lv)] for lv in rules.LEVELS})
            for s in standards.table()]


def handlers():
    def standards_tool(session, agent):
        lines = [standards.text(), "", "水準ごとの規則の数（知識／無料／本文）："]
        lines += [f"- {s['id']}：{s['rules']['知識']}／{s['rules']['無料']}／{s['rules']['本文']}" for s in standards_rows()]
        return "\n".join(lines)

    return {"waiso_standards": standards_tool}


def api_get(path, query):
    if path == "/api/waiso/standards":
        return standards_rows()
    return None


def api_post(path, body):
    return None


EDIT_TOOLS = ("Write", "Edit", "MultiEdit")


def hook_notes(name, tool_input):
    """規則の表を書いた後に、原文の引用でない規則を知らせる。"""
    path = tool_input.get("file_path")
    if name not in EDIT_TOOLS or not path or not Path(path).is_file():
        return []
    found = quotes.findings(path)
    return [f"{path} の規則の文の指摘（原文の引用でない）：\n" + "\n".join(f"- {m}" for m in found)] if found else []


def strong_findings(path):
    """レビューの強いルールに加える指摘。規則の表の、原文の引用でない規則である。"""
    return [{"rule": "引用", "quote": m.split("：", 1)[0], "line": 1, "check": "quote", "message": m, "rebuttable": False}
            for m in quotes.findings(path)]


def gui_file(rel):
    file = (GUI / rel).resolve()
    return file if GUI.resolve() in file.parents and file.is_file() else None
