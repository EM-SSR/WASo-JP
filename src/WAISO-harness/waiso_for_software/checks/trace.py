"""sw-trace：トレース行列の欠け n_gap（software/formalization.md「トレースの欠け」）。

行列は qmd の YAML の欄 trace に置く。欄は requirements、design、code、tests（識別子の列）、links（識別子の組の列）、
justified（設計の単位にトレースできない理由を付けたコードの部分の列）である。
"""
from waiso_auth.checks import MissingData, finding
from waiso_for_software.components import header


def gap(sources, targets, links):
    """gap(P → Q) = {p ∈ P : ∄ q ∈ Q, (p, q) ∈ L ∪ L⁻¹}。"""
    linked = {(a, b) for a, b in links} | {(b, a) for a, b in links}
    return [p for p in sources if not any((p, q) in linked for q in targets)]


def sw_trace(file, params):
    t = header(file).get("trace")
    if not t or not t.get("links"):
        raise MissingData("YAML のヘッダーに trace の欄（links を含む）がない。")
    req, des, code, tst = (list(map(str, t.get(k) or [])) for k in ("requirements", "design", "code", "tests"))
    links = [tuple(map(str, pair)) for pair in t["links"]]
    justified = set(map(str, t.get("justified") or []))
    missing = [("要求から設計", p) for p in gap(req, des, links)] + [("設計からコード", p) for p in gap(des, code, links)]
    missing += [("コードから設計", p) for p in gap(code, des, links) if p not in justified]
    missing += [("要求から試験", p) for p in gap(req, tst, links)]
    return [dict(finding("sw-trace", file, f"{kind}のリンクがない：{p}", p, kind), value=p) for kind, p in missing]
