"""同じ管理システムを使うハーネス群の読込み。

各ハーネスは src/<ディレクトリー>/ に置き、<パッケージ>.plugin が次のものを持つ。
NAME、TOOLS（名前 → (説明, 入力の項目, 必須の項目)）、GUI_VIEWS、
init(store)、handlers()、api_get(path, query)、api_post(path, body)、hook_notes(name, tool_input)、
gui_file(rel)。<パッケージ>.rules は省ける。rules.censor_text(censor) を持つハーネスは、エディターのルールの本文に節を足す。

HARNESSES は、依存される部分を先に置く（docs/waiso-auth/formalization/tree.md「読み込みの順序」）。init(store) も同じ順に呼ぶ。
"""
import importlib
import importlib.util
import sys

from society import REPO

HARNESSES = [("WASo-organize-harness", "organize"), ("WAISO-harness", "waiso"), ("WAISO-harness", "waiso_auth"),
             ("WAISO-harness", "waiso_for_docs"), ("WAISO-harness", "waiso_for_pcb"), ("WAISO-harness", "waiso_for_cad"),
             ("WAISO-harness", "waiso_for_design"), ("WAISO-harness", "waiso_for_software"),
             ("WAISO-harness", "waiso_for_neuralware"), ("WAISO-harness", "waiso_for_management"),
             ("WAISO-harness", "waiso_for_math")]


def _rules(package):
    name = f"{package}.rules"
    return importlib.import_module(name) if importlib.util.find_spec(name) else None


def _load():
    loaded = []
    for directory, package in HARNESSES:
        path = str(REPO / "src" / directory)
        if path not in sys.path:
            sys.path.insert(0, path)
        loaded.append((importlib.import_module(f"{package}.plugin"), _rules(package)))
    return loaded


PLUGINS = _load()


def init(store):
    for plugin, _ in PLUGINS:
        plugin.init(store)


def tools():
    return {name: spec for plugin, _ in PLUGINS for name, spec in plugin.TOOLS.items()}


def handlers():
    return {name: fn for plugin, _ in PLUGINS for name, fn in plugin.handlers().items()}


def api_get(path, query):
    for plugin, _ in PLUGINS:
        if path.startswith(f"/api/{plugin.NAME}/"):
            return plugin.api_get(path, query)
    return None


def api_post(path, body):
    for plugin, _ in PLUGINS:
        if path.startswith(f"/api/{plugin.NAME}/"):
            return plugin.api_post(path, body)
    return None


def pending():
    """人間が決める件数を、ビューごとに {view, title, count} で返す。pending() を持つハーネスだけが返す。"""
    return [p for plugin, _ in PLUGINS if hasattr(plugin, "pending") for p in plugin.pending()]


def check_start(session, task):
    """タスクを作業中にする前に、start_refusals(session, task) を持つハーネスの理由を集める。理由があれば ValueError。"""
    reasons = [r for plugin, _ in PLUGINS if hasattr(plugin, "start_refusals")
               for r in plugin.start_refusals(session, task)]
    if reasons:
        raise ValueError(f"タスク {task} は作業中にできない。\n" + "\n".join(f"- {r}" for r in reasons))


def strong_findings(path):
    """レビューの強いルールに加える、ハーネスの指摘。strong_findings(path) を持つハーネスだけが返す。"""
    return [f for plugin, _ in PLUGINS if hasattr(plugin, "strong_findings") for f in plugin.strong_findings(path)]


def hook_notes(name, tool_input):
    return [note for plugin, _ in PLUGINS for note in plugin.hook_notes(name, tool_input)]


def censor_text(censor, paths=None):
    """paths はレビューの対象のパス（メッセージの検閲では None）。ハーネスは、対象の型で規則を絞れる。"""
    return "\n\n".join(t for _, rules in PLUGINS
                       if hasattr(rules, "censor_text") and (t := rules.censor_text(censor, paths)))


def rule_lookup(rule_id):
    """ハーネスの規則の ID から本文を引く。rules.lookup(rule_id) を持つハーネスだけを見る。"""
    for _, rules in PLUGINS:
        if hasattr(rules, "lookup") and (text := rules.lookup(rule_id)):
            return text
    return ""


def gui_views():
    return [plugin.GUI_VIEWS for plugin, _ in PLUGINS if plugin.GUI_VIEWS]


def gui_file(name, rel):
    plugin = next((p for p, _ in PLUGINS if p.NAME == name), None)
    return plugin.gui_file(rel) if plugin else None
