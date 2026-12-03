"""MG のプロファイル（waiso_for_management）を管理システムにつなぐ。society/plugins.py が読む。

親は Docs である（決定 53）。ツール waiso_plan はタスクの計画 TPL を記録に入れる。start_refusals は、タスクを作業中に
する前に society が呼ぶ（共通の部分の設計「作業中に移る条件」）。
"""
from urllib.parse import parse_qs

from waiso import HARNESS
from waiso_auth import artifact, process
from waiso_for_management import (
    DOMAIN,
    MODEL,
    PARENT,
    PROCESS_MD,
    REVIEWS,
    cpm,
    plan,
    tailoring,
    tasks,
)

NAME = "waiso-for-management"
DEPENDS = ("waiso-for-docs",)
TOOLS = {"waiso_plan": ("タスクの計画 TPL（.plan.json）を読み、タスクの記録に入れる。辺に閉路があれば拒み、記録は変えない。",
                        {"path": {"type": "string"}}, ["path"])}
GUI = HARNESS / "gui" / "management"
GUI_VIEWS = {"name": NAME, "module": f"/harness/{NAME}/views.js",
             "views": [{"id": "mg-tailoring", "title": "テーラリングの表", "export": "createTailoring"},
                       {"id": "mg-plan", "title": "タスクの計画", "export": "createPlan"}]}


def init(store):
    import waiso_for_management.checks  # noqa: F401  読み込むと検査と型が waiso_auth に登録される

    artifact.depends(DOMAIN, PARENT)
    tasks.init(store)
    tailoring.init(store)
    process.register(MODEL, PROCESS_MD, domain=DOMAIN, reviews=REVIEWS, adjust=tailoring.adjust)


def t_plan(session, agent, path):
    return f"TPL の {tasks.load(session, path)} 個のタスクを、記録に入れた。"


def handlers():
    return {"waiso_plan": t_plan}


def start_refusals(session, task):
    return tasks.start_refusals(session, task)


def plan_view(session):
    path = tasks.export(session)
    p = plan.load(path)
    es, ef = cpm.forward(p)
    _, _, tf = cpm.backward(p, es, ef)
    from waiso_auth import verify

    return {"path": str(path), "findings": verify.run(str(path), domain=DOMAIN),
            "tasks": [{"id": a, "es": es[a], "ef": ef[a], "tf": tf[a]} for a in p.activities]}


def tailoring_view(root):
    from organize import plan as organize_plan

    reviews, items, table = organize_plan.model(MODEL)
    x = tailoring.values(root, list(table), [k for k, _ in reviews])
    return {"reviews": [k for k, _ in reviews], "rows": [{"code": c, "title": t, "x": {k: x[(c, k)] for k, _ in reviews}}
                                                        for c, t, _ in items]}


def api_get(path, query):
    q = {k: v[0] for k, v in parse_qs(query).items()}
    if path == f"/api/{NAME}/tailoring":
        return tailoring_view(q["root"])
    if path == f"/api/{NAME}/plan":
        return plan_view(q["session"])
    return None


def api_post(path, body):
    if path == f"/api/{NAME}/tailoring":
        tailoring.decide(body["root"], body["code"], body["review"], body["tailored_out"], body.get("reason"), "人間")
        return {"ok": True}
    return None


def hook_notes(name, tool_input):
    return []


def gui_file(rel):
    file = (GUI / rel).resolve()
    return file if GUI.resolve() in file.parents and file.is_file() else None
