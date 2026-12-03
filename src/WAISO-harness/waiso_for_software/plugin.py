"""Software のプロファイル（waiso_for_software）を管理システムにつなぐ。society/plugins.py が読む。

MCP のツールと GUI のビューは持たない。検査は waiso_check から、工程は organize の工程のビューから使う。
共通の形式のファイルは、python -m waiso_for_software.adapters で作る。
"""
from waiso_auth import artifact, process
from waiso_for_software import DOMAIN, MODEL, PARENT, PROCESS_MD

NAME = "waiso-for-software"
DEPENDS = ("waiso-for-docs",)
TOOLS: dict = {}
GUI_VIEWS = None


def init(store):
    import waiso_for_software.checks  # noqa: F401  読み込むと検査と型が waiso_auth に登録される

    artifact.depends(DOMAIN, PARENT)
    process.register(MODEL, PROCESS_MD, domain=DOMAIN)


def handlers():
    return {}


def api_get(path, query):
    return None


def api_post(path, body):
    return None


def hook_notes(name, tool_input):
    return []


def gui_file(rel):
    return None
