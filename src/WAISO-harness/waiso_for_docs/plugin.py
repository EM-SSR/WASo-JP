"""Docs のプロファイル（waiso_for_docs）を管理システムにつなぐ。society/plugins.py が読む。

Docs はプロファイルの依存の木の根なので、artifact.depends を呼ばない。API は成果物の条件 deliv の 1 個である。
"""
from urllib.parse import parse_qs

from waiso_auth import process
from waiso_for_docs import DOMAIN, MODEL, PROCESS_MD, deliv

NAME = "waiso-for-docs"
DEPENDS = ("waiso-auth",)
TOOLS: dict = {}
GUI_VIEWS = None
_store = None


def init(store):
    global _store
    import waiso_for_docs.checks  # noqa: F401  読み込むと検査と型が waiso_auth に登録される

    _store = store
    process.register(MODEL, PROCESS_MD, domain=DOMAIN)


def handlers():
    return {}


def api_get(path, query):
    if path == f"/api/{NAME}/deliv":
        return deliv.deliv(_store, parse_qs(query)["path"][0])
    return None


def api_post(path, body):
    return None


def hook_notes(name, tool_input):
    return []


def gui_file(rel):
    return None
