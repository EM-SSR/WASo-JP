"""工程のモデル。プロファイルの成果物の表を読み、organize の工程のモデルに登録する。

表の列は「記号、成果物、15289 の型、15288 の工程、SRR〜ORR、根拠」で、SRR〜ORR のセルは成熟度か「—」である。
"""
from functools import partial
from pathlib import Path

from waiso_auth import REPO

REVIEWS = (("SRR", "システム要求レビュー"), ("PDR", "基本設計レビュー"), ("CDR", "詳細設計レビュー"),
           ("QR", "適格性確認レビュー"), ("AR", "受入れレビュー"), ("ORR", "運用準備レビュー"))


def head(reviews=REVIEWS):
    return ["記号", "成果物", "15289 の型", "15288 の工程", *[r for r, _ in reviews], "根拠"]


def is_head(cells, reviews=REVIEWS):
    """4 列目の見出しは、工程の規格で変わる（CAD は「15288 の工程」、Software は 12207 も含む「工程」）。"""
    want = head(reviews)
    return (cells is not None and len(cells) == len(want) and cells[:3] == want[:3] and cells[3].endswith("工程")
            and cells[4:] == want[4:])


def rows(table_md, reviews=REVIEWS):
    """成果物の表の行。見出しの行がレビューの列の形の表だけを読む。4 列目の値は「15288 の工程」のキーで返す。"""
    out, inside = [], False
    for line in table_md.read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")] if line.startswith("|") else None
        if is_head(cells, reviews):
            inside = True
        elif inside and cells and not set(line) <= set("|-: "):
            out.append(dict(zip(head(reviews), cells)))
        elif inside and cells is None:
            break
    return out


def model(table_md, reviews=REVIEWS, include=None):
    """organize.plan.register に渡す形：(レビューの列, 成果物の列, 成熟度の表)。

    include は (ほかの表のパス, 記号の列) で、その表から記号の行を写さずに加える（Math は Software の 13 行を使う）。
    """
    items, table = [], {}
    shared = [r for r in rows(include[0], reviews) if r["記号"] in include[1]] if include else []
    for r in shared + rows(table_md, reviews):
        need = {k: r[k] for k, _ in reviews if r[k] not in ("—", "-", "", "なし")}
        if not need:
            continue
        first = next(k for k, _ in reviews if k in need)
        items.append((r["記号"], r["成果物"], first))
        table[r["記号"]] = need
    return tuple(reviews), tuple(items), table


_steps: dict = {}
_models: dict = {}


def register(name, table_md, steps=None, domain=None, reviews=REVIEWS, adjust=None, include=None):
    """organize は waiso_auth より先に読み込まれる（society/plugins.py の HARNESSES の順）。

    steps は、手順を持つ成果物（CAD の解析の報告書）のプロファイルが渡す組 (ν, ν̂) である。
    ν(code, review) はそのレビューまでに終える手順の番号、ν̂(path) は終えた手順の番号を返す。
    reviews は表のレビューの列（MG は 13 個）、adjust はテーラリングで成熟度の表を変える関数である。
    """
    from organize import plan

    plan.register(name, partial(model, table_md, reviews, include), adjust)
    if steps:
        _steps[name] = steps
    if domain:
        _models[domain] = (name, table_md)


def models():
    """分野 → (organize のモデルの名前, 成果物の表のパス)。"""
    return dict(_models)


_store = None


def init(store):
    """Σ を持つ。検査の関数は (file, params) だけを受け取るので、organize の状態はここから読む。"""
    global _store
    _store = store


def row(store, path):
    """(organize の状態, δ に当たる成果物の行)。行がなければ (None, None) である。

    path は、リポジトリーのルートからの相対パスか絶対パスである。organize はプロジェクトを絶対パスで登録する。
    """
    from organize import plan

    store = store or _store
    if store is None:
        return None, None
    full = (REPO / path).resolve()
    for proj in store.rows("SELECT root FROM org_projects"):
        root = Path(proj["root"]).resolve()
        if root not in full.parents:
            continue
        snap = plan.snapshot(store, proj["root"])
        found = next((d for d in snap["deliverables"] if d["path"] == full.relative_to(root).as_posix()), None)
        if found is not None:
            return snap, found
    return None, None


def target_maturity(store, path):
    """μ̄(δ)（formalization/review.md「最終成果物」）。δ に当たる成果物の行がなければ None で、δ は途中の成果物である。"""
    from organize import plan

    snap, found = row(store, path)
    if found is None:
        return None
    if found["state"] == "承認":
        return found.get("maturity") or "Final"
    if snap["current"] is None:
        return None
    order = {r["review"]: i for i, r in enumerate(snap["reviews"])}
    return plan.required(snap["maturity"].get(found["code"], {}), order, order[snap["current"]])


def final(store, path):
    """fin(δ) ⟺ μ̄(δ) = Final。"""
    return target_maturity(store, path) == "Final"


def passes(snap, latest):
    """pass_d(k)：organize の P-3（成熟度）に、submit(δ)、ν̂(δ) ≥ ν(δ, k)、hum(δ) を足す。

    latest(path) は、その成果物の最新の審査の所見である（verify.latest）。
    hum(δ) が偽の成果物は、最終成果物で判定者 LH の規則に人間の判定がない成果物である。審査は、その規則の所見を
    判定の値「人の確認」で書くので、最新の所見から数える。
    """
    from organize import plan

    from waiso_auth import review, rules

    nu, nu_hat = _steps.get(snap["model"], (lambda code, k: 0, lambda path: 0))
    aesthetic = {q["ID"] for q in rules.table() if q["判定者"] == "LH"}
    order = {r["review"]: i for i, r in enumerate(snap["reviews"])}

    def found(d):
        # 成果物の所見に、組にした記録（traces。試験の結果の JUnit XML など）の所見も入れる
        return [f for p in [d["path"], *(d.get("traces") or [])] if p for f in latest(p)]

    out = []
    for r in snap["reviews"]:
        # μ*(δ, k) は、k の列に値がなければ、前のレビューで最後に決めた値を引き継ぐ（organize の plan.required）
        due = [d for d in snap["deliverables"] if d["state"] != "除外"
               and plan.required(snap["maturity"].get(d["code"], {}), order, order[r["review"]])]
        blocked = [d["code"] for d in due if d["path"] and not review.submit(found(d))]
        # 成果物のパスはプロジェクトのルートからの相対なので、ルートから解いて渡す
        short = [d["code"] for d in due
                 if nu_hat(d["path"] and f"{snap['root']}/{d['path']}") < nu(d["code"], r["review"])]
        waiting = [d["code"] for d in due if d["path"]
                   and any(f.get("rule") in aesthetic and f.get("z") == "人の確認" for f in found(d))]
        out.append({**r, "passed": r["passed"] and not blocked and not short and not waiting,
                    "unsubmittable": blocked, "steps_short": short, "human_pending": waiting})
    return out
