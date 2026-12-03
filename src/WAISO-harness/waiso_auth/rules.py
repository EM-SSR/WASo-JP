"""規則の状態 σ_q と扱い act(q)。式は docs/waiso/formalization.md の「規則」に従う。

承認の状態は Σ の waiso_rules に、規則の文のハッシュと組で持つ。文が変わると、承認は「要確認」に戻る。
"""
import hashlib
import time

from waiso import REPO
from waiso import rules as data
from waiso_auth import artifact

RULES_DIR = data.RULES_DIR
HEAD = data.HEAD
LEVELS = data.LEVELS
SCHEMA = """
CREATE TABLE IF NOT EXISTS waiso_rules (
  id TEXT PRIMARY KEY, text_hash TEXT, state TEXT, decided_at REAL, note TEXT);
"""

_store = None


def init(store):
    global _store
    _store = store
    store.script(SCHEMA)


def digest(rule):
    """表にある列の全てから求める。判定者、分野、重大、件数の列を足すと、承認は「要確認」に戻る。"""
    return hashlib.sha256("\t".join(rule[k] for k in rule["columns"]).encode("utf-8")).hexdigest()


def state(rule):
    """σ_q。Σ に記録がなければ「提案」、承認の後に文が変わっていれば「要確認」。"""
    row = _store.one("SELECT * FROM waiso_rules WHERE id = ?", rule["ID"]) if _store else None
    if row is None:
        return "提案"
    if row["state"] == "承認" and row["text_hash"] != digest(rule):
        return "要確認"
    return row["state"]


def table():
    # RULES_DIR はこのモジュールの値を読む。試験は一時的な表のディレクトリーに差し替える。
    return [dict(r, state=state(r)) for r in data.rows(RULES_DIR)]


def decide(rule_id, new_state, note=""):
    """人間が管理 GUI で規則の状態を決める（WAISO の決定 11）。"""
    rule = next((r for r in table() if r["ID"] == rule_id), None)
    if rule is None or new_state not in ("承認", "廃止"):
        raise ValueError("規則の ID と、状態（承認か廃止）を渡す。")
    _store.run("INSERT OR REPLACE INTO waiso_rules (id, text_hash, state, decided_at, note) VALUES (?, ?, ?, ?, ?)",
               rule_id, digest(rule), new_state, time.time(), note)


def decide_file(file, new_state, note=""):
    """表のファイル 1 個の、承認を待つ規則（提案と要確認）を、まとめて同じ状態に決める。決めた数を返す。"""
    pending = [r["ID"] for r in table() if r["file"] == file and r["state"] in ("提案", "要確認")]
    for rule_id in pending:
        decide(rule_id, new_state, note)
    return len(pending)


def targets(rule):
    """規則の対象 y(q) の型の集合。対象の列には、型を「、」で並べられる（2D 図面の 3 形式に当てる規則など）。"""
    return {t.strip() for t in rule["対象"].split("、") if t.strip()}


def lookup(rule_id):
    return next((r["規則"] for r in table() if r["ID"] == rule_id), None)


def action(rule):
    """act(q)。根拠が無料か本文の規則は差し戻し、知識の規則は注意にする（WAISO の決定 7）。"""
    return "注意" if rule["水準"] == "知識" else "差戻し"


def censor_text(censor, paths=None):
    """WASo-JP のエディター censor（W'、N、F）に渡すルールの本文に足す節。

    渡すのは、承認した、判定者が L の規則と、対象のどれかで η(q, δ) = L になる LH の規則である。
    paths（レビューの対象）の型が分かるときは、その型を対象にする規則に絞る（formalization/review.md「コンテクストの組立て」）。
    """
    from waiso_auth import verify

    files = [REPO / p for p in paths or [] if (REPO / p).is_file()]
    types = set().union(*(artifact.types(f) for f in files))
    domains = {"0"}.union(*(artifact.lineage(artifact.domain(f, artifact.types(f))) for f in files))
    rows = [r for r in table() if r["範囲"] == censor and r["state"] == "承認" and r["判定者"] in ("L", "LH")
            and (not types or targets(r) & types) and (not files or r["分野"] in domains)
            and (r["判定者"] == "L" or not files or verify.editor_judges(r, files))]
    if not rows:
        return ""
    return ("## 規格から取った規則（WAISO）\n\n"
            "指摘には、規格、箇条、水準を書く。水準が知識の規則への違反は、重大度を Minor にする。\n\n"
            + "\n".join(f"- {r['ID']}（{r['規格']} {r['箇条']}、{r['水準']}）：{r['規則']}" for r in rows))
