"""テーラリングの表の値 x(δ, k)（formalization.md「テーラリング」、design.md「テーラリングの表」）。

テーラリングは、規格の要求を見直し、要求ごとにプロジェクトで適用するかどうかを表に書く手続である
（ECSS-E-ST-40C Rev.1 の附属書 S.1）。行のない組の値は、承認した SEMP の λ（parameters.launch）で決める。
λ = 0 なら FRR と LRR の列で x = 1、λ = 1 か SEMP がないなら、全ての列で x = 0 である。
"""
import time
from pathlib import Path

from waiso_auth import thresholds

SCHEMA = """
CREATE TABLE IF NOT EXISTS mg_tailoring (
  root TEXT, code TEXT, review TEXT, tailored_out INTEGER, reason TEXT, actor TEXT, decided_at REAL,
  PRIMARY KEY (root, code, review));
"""
LAUNCH_REVIEWS = ("FRR", "LRR")
_store = None


def init(store):
    global _store
    _store = store
    store.script(SCHEMA)


def launch(root):
    """承認した SEMP の λ。SEMP がないか、値がなければ None。"""
    row = _store.one("SELECT d.path FROM org_deliverables d JOIN org_projects p ON d.project = p.id "
                     "WHERE p.root = ? AND d.code = 'SEMP' AND d.state = '承認'", root)
    if not row or not row["path"]:
        return None
    entry = (thresholds.header(Path(root) / row["path"]).get("parameters") or {}).get("launch") or {}
    return entry.get("value")


def values(root, codes, reviews):
    """{(code, review): x}。表の行があればその値、なければ λ で決めた値である。"""
    default_out = set(LAUNCH_REVIEWS) if launch(root) == 0 else set()
    out = {(c, k): int(k in default_out) for c in codes for k in reviews}
    for r in _store.rows("SELECT code, review, tailored_out FROM mg_tailoring WHERE root = ?", root):
        out[(r["code"], r["review"])] = int(r["tailored_out"])
    return out


def adjust(root, table):
    """成熟度の表から、x = 1 の列を除いた表。μ* は、除いた後の列で organize.plan.required が計算し直す。"""
    reviews = sorted({k for need in table.values() for k in need})
    x = values(root, list(table), reviews)
    return {code: {k: m for k, m in need.items() if not x[(code, k)]} for code, need in table.items()}


def decide(root, code, review, tailored_out, reason, actor):
    """人間が管理 GUI で x を変える。x = 1 にするときは、理由を必ず書く。"""
    if tailored_out and not (reason or "").strip():
        raise ValueError("テーラリングで要求を適用しないときは、理由を書く。")
    _store.run("INSERT OR REPLACE INTO mg_tailoring VALUES (?, ?, ?, ?, ?, ?, ?)",
               root, code, review, int(bool(tailored_out)), reason or "", actor, time.time())
