"""CAD のプロファイル（waiso_for_cad）を管理システムにつなぐ。society/plugins.py が読む。

MCP のツールと GUI のビューは持たない。検査は waiso_check から、工程は organize の工程のビューから使う。
"""
from waiso_auth import artifact, process
from waiso_for_cad import DOMAIN, MODEL, PARENT, PROCESS_MD, steps

NAME = "waiso-for-cad"
DEPENDS = ("waiso-for-docs",)
TOOLS: dict = {}
GUI_VIEWS = None


def init(store):
    import waiso_for_cad.checks  # noqa: F401  読み込むと検査と型が waiso_auth に登録される

    artifact.depends(DOMAIN, PARENT)
    # 成果物の表は、bootstrap.md のフェーズ 8 でライターが書く。表ができるまで、工程のモデルは登録しない。
    if PROCESS_MD.is_file():
        process.register(MODEL, PROCESS_MD, (steps.required, steps.done), domain=DOMAIN)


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
