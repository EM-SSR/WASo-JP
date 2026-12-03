"""工程と成果物（P-1〜P-4）。状態は管理システムの Σ（society.store）に持つ。

σ(δ) の遷移は formalization.md の状態機械に従う。「要更新」へは P-4 の評価だけが移す。
工程のモデルは、ほかのハーネスも register() で足せる。モデルは、レビューの列、成果物の列、
レビューごとに求める成熟度 μ(δ, k) の表を返す（docs/waiso/formalization.md「工程と成果物」）。
"""
import csv
import hashlib
import json
import time
from functools import lru_cache
from pathlib import Path

from organize import DATA

SCHEMA = """
CREATE TABLE IF NOT EXISTS org_projects (
  id INTEGER PRIMARY KEY, root TEXT UNIQUE, model TEXT, created REAL);
CREATE TABLE IF NOT EXISTS org_deliverables (
  id INTEGER PRIMARY KEY, project INTEGER, code TEXT, phase TEXT, title TEXT, path TEXT,
  traces TEXT, state TEXT, reason TEXT, approved_hash TEXT, approved_at REAL, updated REAL);
"""

STATES = ("未着手", "作成中", "レビュー中", "承認", "要更新", "除外")
MOVES = {
    "未着手": {"作成中", "除外"},
    "作成中": {"レビュー中"},
    "レビュー中": {"承認", "作成中"},
    "承認": set(),
    "要更新": {"レビュー中"},
    "除外": {"未着手"},
}


# 成熟度は NASA の SE ハンドブックの表の値で、右ほど進んでいる。
MATURITY = ("Initial", "Preliminary", "Baseline", "Updated", "Final")
_MODELS = {}
_ADJUST = {}


class PlanError(ValueError):
    pass


def register(name, loader, adjust=None):
    """loader() は (レビュー (記号, 名前) の列, 成果物 (記号, 名前, 最初のレビュー) の列, {成果物: {レビュー: 成熟度}})。
    adjust(root, 表) は、プロジェクトごとに変えた成熟度の表を返す（MG のテーラリング。決定 69）。"""
    _MODELS[name] = loader
    _ADJUST[name] = adjust
    model.cache_clear()


def table_of(proj):
    """プロジェクトの成熟度の表。モデルに adjust があれば、adjust で変えた表である。"""
    _, _, table = model(proj["model"])
    adjust = _ADJUST.get(proj["model"])
    return adjust(proj["root"], table) if adjust else table


@lru_cache
def model(name="ecss"):
    if name not in _MODELS:
        raise PlanError("工程のモデルは " + "、".join(_MODELS) + " のどれかにする。")
    return _MODELS[name]()


def ecss():
    """ECSS-E-ST-40C のモデル。成果物は、最初に出すレビューから後の全てで Final を求める。"""
    with open(DATA / "phases.tsv", encoding="utf-8") as f:
        rows = sorted(csv.DictReader(f, delimiter="\t"), key=lambda r: int(r["order"]))
    reviews = list(dict.fromkeys((r["review"], r["review_name"]) for r in rows))
    items = [(r["code"], r["title"], r["review"]) for r in rows if r["code"]]
    return tuple(reviews), tuple(items), {code: {review: "Final"} for code, _, review in items}


register("ecss", ecss)


def rank(maturity):
    # 成熟度を持たない承認（モデルを一般化する前の承認）は Final として扱う。
    return MATURITY.index(maturity) if maturity in MATURITY else len(MATURITY) - 1


def required(table, order, k):
    """レビュー k で求める成熟度。k より前で最後に決めた値を引き継ぐ。決めていなければ None。"""
    due = [(order[r], m) for r, m in table.items() if order[r] <= k]
    return max(due)[1] if due else None


def migrate(store):
    """モデルを一般化する前の Σ に、承認したときの成熟度の列を足す。"""
    names = {r["name"] for r in store.rows("PRAGMA table_info(org_deliverables)")}
    if "maturity" not in names:
        store.run("ALTER TABLE org_deliverables ADD COLUMN maturity TEXT")


def _content(f):
    """ファイルは中身の SHA-256。ディレクトリーは、下の全てのファイルの相対パスと SHA-256 を、パスの順に連結した値の SHA-256。"""
    if f.is_file():
        return hashlib.sha256(f.read_bytes()).digest()
    if not f.is_dir():
        return b"missing"
    h = hashlib.sha256()
    for g in sorted(g for g in f.rglob("*") if g.is_file()):
        h.update(g.relative_to(f).as_posix().encode("utf-8"))
        h.update(hashlib.sha256(g.read_bytes()).digest())
    return h.digest()


def digest(root, paths):
    """H。パスの順に、各パスの中身の値（_content）を連結した値の SHA-256。"""
    h = hashlib.sha256()
    for p in sorted(paths):
        h.update(p.encode("utf-8"))
        h.update(_content(Path(root) / p))
    return h.hexdigest()


def project(store, root):
    return store.one("SELECT * FROM org_projects WHERE root = ?", str(root))


def create(store, root, name="ecss"):
    if project(store, root):
        return project(store, root)
    _, items, _ = model(name)
    pid = store.run("INSERT INTO org_projects (root, model, created) VALUES (?, ?, ?)", str(root), name, time.time())
    for code, title, review in items:
        store.run("INSERT INTO org_deliverables (project, code, phase, title, traces, state, updated) "
                  "VALUES (?, ?, ?, ?, '[]', '未着手', ?)", pid, code, review, title, time.time())
    return project(store, root)


def deliverables(store, proj):
    """成果物の一覧。返す前に P-4 を評価して、変わった承認済みの成果物を「要更新」にする。"""
    rows = store.rows("SELECT * FROM org_deliverables WHERE project = ? ORDER BY id", proj["id"])
    for d in rows:
        d["traces"] = json.loads(d["traces"] or "[]")
        if d["state"] == "承認" and digest(proj["root"], [d["path"], *d["traces"]]) != d["approved_hash"]:
            store.run("UPDATE org_deliverables SET state = '要更新', updated = ? WHERE id = ?", time.time(), d["id"])
            d["state"] = "要更新"
    return rows


def update(store, proj, code, state=None, path=None, traces=None, reason=None, maturity=None):
    d = store.one("SELECT * FROM org_deliverables WHERE project = ? AND code = ?", proj["id"], code)
    if d is None:
        raise PlanError(f"成果物 {code} はこのプロジェクトの表にない。")
    changes = {"updated": time.time()}
    if path is not None:
        changes["path"] = path
    if traces is not None:
        changes["traces"] = json.dumps(traces, ensure_ascii=False)
    if reason is not None:
        changes["reason"] = reason
    if maturity is not None and maturity not in MATURITY:
        raise PlanError("成熟度は " + "、".join(MATURITY) + " のどれかにする。")
    if state and state != d["state"]:
        if state not in MOVES.get(d["state"], set()):
            raise PlanError(f"{code} は「{d['state']}」から「{state}」へ移れない。移れる先："
                            + ("、".join(sorted(MOVES[d["state"]])) or "なし（P-4 の評価で移る）"))
        target = changes.get("path", d["path"])
        if state == "作成中" and not target:
            raise PlanError("「作成中」にするときは、成果物のファイルのパスを渡す。")
        if state == "除外" and not changes.get("reason", d["reason"]):
            raise PlanError("P-2：「除外」にするときは、理由を渡す。")
        if state == "承認":
            paths = [target, *json.loads(changes.get("traces", d["traces"]) or "[]")]
            changes["approved_hash"], changes["approved_at"] = digest(proj["root"], paths), time.time()
            changes["maturity"] = maturity or "Final"
        changes["state"] = state
    sets = ", ".join(f"{k} = ?" for k in changes)
    store.run(f"UPDATE org_deliverables SET {sets} WHERE id = ?", *changes.values(), d["id"])


def ready(d, need):
    return d["state"] == "除外" or (d["state"] == "承認" and rank(d.get("maturity")) >= MATURITY.index(need))


def gates(proj, rows):
    """レビューごとの通過 pass(k)（P-3 を成熟度で広げた式）と、現在の工程 k*。"""
    reviews, _, _ = model(proj["model"])
    table = table_of(proj)
    order = {code: i for i, (code, _) in enumerate(reviews)}
    out, current = [], None
    for code, name in reviews:
        needs = [(d, required(table.get(d["code"], {}), order, order[code])) for d in rows]
        passed = all(ready(d, need) for d, need in needs if need)
        if not passed and current is None:
            current = code
        out.append({"review": code, "name": name, "passed": passed})
    return out, current


def snapshot(store, root):
    proj = project(store, root)
    if proj is None:
        return None
    rows = deliverables(store, proj)
    reviews, current = gates(proj, rows)
    table = table_of(proj)
    return {"root": proj["root"], "model": proj["model"], "reviews": reviews, "current": current,
            "deliverables": rows, "maturity": {d["code"]: table.get(d["code"], {}) for d in rows}}


def text(snap):
    if snap is None:
        return "このルートは工程の表に登録していない。waso_organize_plan で登録する。"
    lines = [f"{snap['root']}（モデル {snap['model']}）現在の工程：{snap['current'] or '全てのレビューを通過'}"]
    for r in snap["reviews"]:
        lines.append(f"## {r['review']} {r['name']}（{'通過' if r['passed'] else '未通過'}）")
        for d in (d for d in snap["deliverables"] if d["phase"] == r["review"]):
            extra = d["path"] or ""
            if d["state"] == "除外":
                extra = f"理由：{d['reason']}"
            elif d["state"] == "承認" and d.get("maturity"):
                extra = f"成熟度 {d['maturity']} {extra}"
            lines.append(f"- {d['code']} {d['title']}：{d['state']} {extra}".rstrip())
    return "\n".join(lines)
