"""成果物 δ を審査し、所見の集合 F(δ) を作る（formalization/review.md「判定の値と所見」）。

判定者が P の規則は検査で、H の規則は人間の決定で判定する。L の規則は、検閲の回のエディターが判定する。
LH の規則（美しさなど、決定 41）は、最終成果物か人間が評定した成果物では H、ほかでは L として扱う。
所見には、規則の出典（規格、箇条、水準）、判定の値 z、分類 χ、扱い、証拠を付ける。
"""
import hashlib
import json
import time
from pathlib import Path

from waiso_auth import REPO, artifact, process, review, rules, thresholds
from waiso_auth.checks import MissingData, finding, registry

SCHEMA = """
CREATE TABLE IF NOT EXISTS waiso_findings (
  id INTEGER PRIMARY KEY, path TEXT, sha256 TEXT, rule TEXT, eta TEXT, z TEXT, chi TEXT, action TEXT,
  kind TEXT, location TEXT, value TEXT, message TEXT, theta TEXT, tool TEXT, version TEXT, created REAL,
  domain TEXT);
CREATE TABLE IF NOT EXISTS waiso_human (
  rule TEXT, sha256 TEXT, z TEXT, note TEXT, decided_at REAL, PRIMARY KEY (rule, sha256));
"""
COLUMNS = ("path", "sha256", "rule", "eta", "z", "chi", "action", "kind", "location", "value", "message", "theta",
           "tool", "version", "domain")

_store = None


def init(store):
    global _store
    _store = store
    store.script(SCHEMA)
    # 分野の列を足す前の Σ にも、列を足す
    if "domain" not in {c["name"] for c in store.rows("PRAGMA table_info(waiso_findings)")}:
        store.run("ALTER TABLE waiso_findings ADD COLUMN domain TEXT")


def applicable(types, domain="0"):
    """Q(δ) のうち、審査で判定する規則。型が合い、分野が 0 か成果物の分野かその祖先で、承認した規則である。

    判定者が L の規則は、検閲の回のエディターが判定するので除く。LH の規則は、judge_of で H か L に決める。
    """
    domains = {"0"} | artifact.lineage(domain)
    return [r for r in rules.table() if rules.targets(r) & set(types) and r["分野"] in domains and r["state"] == "承認"
            and r["判定者"] in ("P", "H", "LH")]


def judge_of(rule, path, digest):
    """η(q, δ)（formalization/review.md「成熟度で変わる判定者」）。LH の規則は、最終成果物か人間が評定した成果物で H になる。"""
    if rule["判定者"] != "LH":
        return rule["判定者"]
    rated = _store.one("SELECT 1 FROM waiso_human WHERE rule = ? AND sha256 = ?", rule["ID"], digest) if _store else None
    return "H" if rated or process.final(_store, path) else "L"


def ratings(path, domain=None):
    """管理 GUI の「評定」のビューの値。成果物に当てる LH の規則ごとに、今の判定者 η(q, δ) と人間の評定の値を返す。

    途中の成果物では人間の評定は任意で、評定すると、その値がエディターの判定より優先する（決定 41）。
    """
    file = resolve(path)
    digest = sha256(file)
    kinds = artifact.types(file)
    rows = [r for r in applicable(kinds, artifact.domain(file, kinds, domain)) if r["判定者"] == "LH"]
    out = []
    for r in rows:
        row = _store.one("SELECT z, note, decided_at FROM waiso_human WHERE rule = ? AND sha256 = ?", r["ID"], digest)
        out.append({"rule": r["ID"], "text": r["規則"], "standard": f"{r['規格']} {r['箇条']}", "sha256": digest,
                    "eta": judge_of(r, path, digest), "final": process.final(_store, path),
                    "human": row["z"] if row else None, "note": row["note"] if row else ""})
    return out


def editor_judges(rule, paths):
    """エディターに LH の規則を渡すか。渡すのは、対象のどれかで η(q, δ) = L のときである（「コンテクストの組立て」）。"""
    return any(judge_of(rule, p, sha256(resolve(p))) == "L" for p in paths)


def resolve(path):
    """相対パスは、リポジトリーのルートから解く。管理サーバーの作業ディレクトリーは WASo-JP harness だからである。"""
    full = Path(path) if Path(path).is_absolute() else REPO / path
    if not full.is_file():
        raise ValueError(f"検査するファイルがない：{path}。パスは WASo-JP のリポジトリーのルートからの相対パスで渡す。")
    return full


def sha256(file):
    return hashlib.sha256(file.read_bytes()).hexdigest()


def human_verdict(rule_id, digest):
    """η = H の規則の z。人間が決めるまでは「人の確認」である。"""
    row = _store.one("SELECT z FROM waiso_human WHERE rule = ? AND sha256 = ?", rule_id, digest) if _store else None
    return row["z"] if row else "人の確認"


def decide_human(rule_id, digest, z, note=""):
    if z not in review.VERDICTS:
        raise ValueError(f"判定の値は {'、'.join(review.VERDICTS)} のどれかにする。")
    _store.run("INSERT OR REPLACE INTO waiso_human (rule, sha256, z, note, decided_at) VALUES (?, ?, ?, ?, ?)",
               rule_id, digest, z, note, time.time())


def _finding(rule, z, row, path, digest, theta):
    """指摘の path は、渡されたパスのままにする。記録に手元の絶対パスを入れないためである。"""
    chi = review.classify(rule["水準"], z, rule["重大"] == "1")
    return dict(row, path=str(path), sha256=digest, rule=rule["ID"], standard=rule["規格"], clause=rule["箇条"],
                level=rule["水準"], eta=rule["判定者"], z=z, chi=chi, theta=theta, domain=rule["分野"])


def _checked(rule, file, path, digest, checks):
    """パラメーターの kinds は、どの検査にも使える。一つの検査を複数の規則が使うとき、規則ごとに受け持つ指摘の種類を分ける。"""
    params = json.loads(rule["パラメーター"]) if rule["パラメーター"] not in ("", "—", "なし") else {}
    theta = json.dumps(params, ensure_ascii=False, sort_keys=True)
    kinds = set(params.pop("kinds", []))
    try:
        if thresholds.applies(params):
            broken, row = thresholds.judge(rule["ID"], file, params, checks[rule["検査"]])
            return [_finding(rule, "違反", row, path, digest, theta)] if broken else []
        rows = checks[rule["検査"]](file, params)
    except MissingData as e:
        return [_finding(rule, "情報不足", finding(rule["検査"], path, str(e)), path, digest, theta)]
    # 行は区分 z（違反、人の確認、情報不足）を持てる。持たない行は違反である（design/checks.md「指摘の形と判定の値」）
    return [_finding(rule, f.get("z", "違反"), f, path, digest, theta) for f in rows if not kinds or f["kind"] in kinds]


def run(path, target=None, domain=None):
    """F(δ)。型は artifact.types で決め、決まらないときは target を使う。domain は審査に渡したプロファイルの分野 d_Π である。"""
    file = resolve(path)
    digest = sha256(file)
    checks = registry()
    out = []
    kinds = artifact.types(file, target)
    for r in applicable(kinds, artifact.domain(file, kinds, domain)):
        eta = judge_of(r, path, digest)
        if eta == "H":
            if (z := human_verdict(r["ID"], digest)) not in ("合格", "対象外"):
                out.append(dict(_finding(r, z, finding("human", path, r["規則"]), path, digest, ""), eta="H"))
        elif eta == "P":
            out += _checked(r, file, path, digest, checks)
    limits = {r["ID"]: int(r["件数"]) for r in rules.table() if r["件数"].isdigit()}
    for f in review.escalate(out, limits):
        f["action"] = review.act(f["chi"])
    return out


def audit(path, target=None, domain=None):
    """審査して、所見を Σ に書く。同じ成果物（同じ SHA-256）の前の所見は、書き直す。"""
    found = run(path, target, domain)
    digest = sha256(resolve(path))
    _store.run("DELETE FROM waiso_findings WHERE path = ? AND sha256 = ?", str(path), digest)
    for f in found:
        values = [str(f.get(c)) if f.get(c) is not None else None for c in COLUMNS]
        _store.run(f"INSERT INTO waiso_findings ({', '.join(COLUMNS)}, created) VALUES "
                   f"({', '.join('?' for _ in COLUMNS)}, ?)", *values, time.time())
    return found


def latest(path):
    """path の最新の審査（最後に記録した SHA-256）の所見。審査していなければ空である。"""
    row = _store.one("SELECT sha256 FROM waiso_findings WHERE path = ? ORDER BY created DESC", str(path))
    if row is None:
        return []
    return _store.rows("SELECT * FROM waiso_findings WHERE path = ? AND sha256 = ?", str(path), row["sha256"])


def listing(query):
    """Σ の所見を、path、chi、z、eta、domain の値で絞って返す。値のない条件は絞らない。"""
    keys = [k for k in ("path", "chi", "z", "eta", "domain") if query.get(k)]
    where = " AND ".join(f"{k} = ?" for k in keys) or "1"
    return _store.rows(f"SELECT * FROM waiso_findings WHERE {where} ORDER BY id", *[query[k] for k in keys])


def text(path, target=None, domain=None):
    file = resolve(path)
    types = artifact.types(file, target)
    if not applicable(types, artifact.domain(file, types, domain)):
        return f"型「{'、'.join(sorted(types)) or '不明'}」に当てる、承認した規則はまだない。"
    found = audit(path, target, domain)
    if not found:
        return f"{path}：承認した規則の所見はない。提出できる。"
    lines = [(f"{path} の所見（差戻し {sum(f['action'] == '差戻し' for f in found)} 件、注意 "
              f"{sum(f['action'] == '注意' for f in found)} 件）。提出{'できる' if review.submit(found) else 'できない'}：")]
    lines += [f"- [{f['action']}・{f['chi']}・{f['z']}] {f['rule']}（{f['standard']} {f['clause']}、{f['level']}）"
              f"{' ' + f['location'] if f.get('location') else ''}：{f['message']}" for f in found]
    return "\n".join(lines)
