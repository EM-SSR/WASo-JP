"""タスクの 4 個の記録、TPL の読み込みと書き出し、作業中に移る条件（bootstrap-docs-management-math-design.md
「タスクの記録と作業中への遷移」）。

作業中に移る条件：先行のタスクが全て完了で、書き出した TPL の審査に差戻しのテスト結果がない（accept(𝒫_micro)）。
"""
import json
import time

from waiso_auth import REPO, review, verify
from waiso_auth.checks import MissingData
from waiso_for_management import DOMAIN, cpm, plan

SCHEMA = """
CREATE TABLE IF NOT EXISTS task_edges (pred INTEGER, succ INTEGER, kind TEXT, lag REAL);
CREATE TABLE IF NOT EXISTS task_estimates (task INTEGER PRIMARY KEY, d_lo REAL, d_ml REAL, d_hi REAL, written TEXT);
CREATE TABLE IF NOT EXISTS task_resources (task INTEGER, resource TEXT, lo REAL, ml REAL, hi REAL);
CREATE TABLE IF NOT EXISTS task_budgets (task INTEGER PRIMARY KEY, amount REAL, account TEXT);
"""
EXPORT_DIR = REPO / ".work" / "waiso-auth" / "tasks"
MILESTONES = ("start", "finish")
_store = None


def init(store):
    global _store
    _store = store
    store.script(SCHEMA)


def replace(act, written):
    """1 個のタスクの記録を、TPL の値に置き換える。先行の辺も消し、後で TPL の辺を入れる。"""
    task = int(act.id)
    for table in ("task_estimates", "task_resources", "task_budgets"):
        _store.run(f"DELETE FROM {table} WHERE task = ?", task)
    _store.run("DELETE FROM task_edges WHERE succ = ?", task)
    _store.run("INSERT INTO task_estimates VALUES (?, ?, ?, ?, ?)", task, *act.d, written)
    for r, (lo, ml, hi) in act.resources.items():
        _store.run("INSERT INTO task_resources VALUES (?, ?, ?, ?, ?)", task, r, lo, ml, hi)
    _store.run("INSERT INTO task_budgets VALUES (?, ?, ?)", task, act.budget, act.account)


def parse(path):
    """TPL を読み、計画を作る。辺に閉路があるか、読めないときは ValueError。"""
    data = json.loads((REPO / path).read_text(encoding="utf-8"))
    try:
        p = plan.from_tpl(data)
        cpm.order(p)
    except (MissingData, cpm.Cycle) as err:
        raise ValueError(f"TPL を読み込めない：{err}") from None
    return data, p


def task_ids(session, p):
    """TPL のタスクの ID の列。開始と終了のマイルストーンを除く。Σ にないタスクがあれば ValueError。"""
    known = {str(r["id"]) for r in _store.rows("SELECT id FROM tasks WHERE session = ?", session)}
    ids = [a for a in p.activities if a not in (p.start, p.finish)]
    if unknown := sorted(set(ids) - known):
        raise ValueError(f"TPL のタスク {'、'.join(unknown)} は、このセッションのタスクにない。")
    return ids


def load(session, path):
    """TPL を読み、記録に入れる。Σ にないタスクを指すか、辺に閉路があれば ValueError で拒み、記録は変えない。"""
    data, p = parse(path)
    ids = task_ids(session, p)
    written = str(data.get("written") or time.strftime("%Y-%m-%dT%H:%M:%S"))
    for a in ids:
        replace(p.activities[a], written)
    for e in (e for e in p.edges if e.pred in ids and e.succ in ids):
        _store.run("INSERT INTO task_edges VALUES (?, ?, ?, ?)", int(e.pred), int(e.succ), e.kind, e.lag)
    _store.event(session, "tpl_loaded", path=str(path))
    return len(ids)


def last_loaded(session):
    row = _store.one("SELECT data FROM events WHERE session = ? AND kind = 'tpl_loaded' ORDER BY id DESC LIMIT 1",
                     session)
    return json.loads((REPO / row["data"]["path"]).read_text(encoding="utf-8")) if row else {}


def task_row(t):
    """記録にあるタスクの TPL の行。見積りの記録がなければ None。"""
    est = _store.one("SELECT * FROM task_estimates WHERE task = ?", t["id"])
    if est is None:
        return None
    budget = _store.one("SELECT * FROM task_budgets WHERE task = ?", t["id"]) or {}
    res = {r["resource"]: [r["lo"], r["ml"], r["hi"]]
           for r in _store.rows("SELECT * FROM task_resources WHERE task = ?", t["id"])}
    return {"task": str(t["id"]), "title": t["title"], "state": t["state"], "d": [est["d_lo"], est["d_ml"], est["d_hi"]],
            "resources": res, "budget": budget.get("amount") or 0, "account": budget.get("account") or "",
            "actual": {"cost": None}}


def edge_rows(ids):
    """記録の辺に、先行のないタスクへの開始からの辺と、後続のないタスクから終了への辺を加えた列。"""
    edges = [{"pred": str(e["pred"]), "succ": str(e["succ"]), "kind": e["kind"], "lag": e["lag"]}
             for e in _store.rows("SELECT * FROM task_edges") if str(e["pred"]) in ids and str(e["succ"]) in ids]
    preds, succs = {e["succ"] for e in edges}, {e["pred"] for e in edges}
    return (edges + [{"pred": "start", "succ": a, "kind": "FS", "lag": 0} for a in sorted(ids - preds)]
            + [{"pred": a, "succ": "finish", "kind": "FS", "lag": 0} for a in sorted(ids - succs)])


def export(session):
    """記録から TPL を作り、.work/waiso-auth/tasks/{session}.plan.json に書く。トークンの実績は、取得の方法が決まる
    まで null である（決めた点 10）。"""
    rows = [r for t in _store.rows("SELECT id, title, state FROM tasks WHERE session = ?", session) if (r := task_row(t))]
    base = last_loaded(session)
    data = {"type": "タスクの計画", "start": "start", "finish": "finish",
            "tasks": [{"task": m, "d": 0} for m in MILESTONES] + rows, "edges": edge_rows({r["task"] for r in rows}),
            **{k: base[k] for k in ("limits", "t_star", "parameters", "thresholds", "results") if k in base}}
    EXPORT_DIR.mkdir(parents=True, exist_ok=True)
    out = EXPORT_DIR / f"{session}.plan.json"
    out.write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
    return out


def start_refusals(session, task):
    """タスクを作業中にできない理由の列。記録に入っていないタスクは、条件を持たないので空である。"""
    if _store.one("SELECT task FROM task_estimates WHERE task = ?", task) is None:
        return []
    reasons = [f"先行のタスク {r['id']}「{r['title']}」が完了していない（{r['state']}）。"
               for r in _store.rows("SELECT t.id, t.title, t.state FROM task_edges e JOIN tasks t ON t.id = e.pred "
                                    "WHERE e.succ = ? AND t.state != '完了'", task)]
    found = verify.run(str(export(session).relative_to(REPO)), domain=DOMAIN)
    if not review.submit(found):
        reasons += [f"タスクの計画の差戻しのテスト結果：{f.get('rule')} {f.get('message')}" for f in found
                    if f.get("action") == "差戻し"]
    return reasons
