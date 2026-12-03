"""Neuralware のプロファイル（waiso_for_neuralware）を管理システムにつなぐ。society/plugins.py が読む。

Software のプロファイルの上に作る（決定 38）。init は、分野の依存の辺 (NW, SW) を waiso_auth に登録する。
"""
from waiso_auth import artifact, process
from waiso_for_neuralware import DOMAIN, MODEL, PARENT, PROCESS_MD

NAME = "waiso-for-neuralware"
DEPENDS = ("waiso-for-software",)
TOOLS: dict = {}
GUI_VIEWS = None


def init(store):
    import waiso_for_neuralware.checks  # noqa: F401  読み込むと検査と型が waiso_auth に登録される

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
