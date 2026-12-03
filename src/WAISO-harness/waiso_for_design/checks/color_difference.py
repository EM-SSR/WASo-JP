"""color-difference：トークンの色の対の CIEDE2000（design/checks.md「color-difference」）。

しきい値は出典にないので、トークンのファイルの最上位の $extensions の "org.waiso" の thresholds に、成果物が書く（決定 42）。
最初の CHK の記録の θ から変わり、人間がその変更を承認していないとき、違反にする。
"""
from waiso_auth.checks import finding
from waiso_for_design import reports, runner, tokens

KEYS = {"distinct": ("from", "deltaE00-distinct", "too-close"), "match": ("to", "deltaE00-match", "too-far")}


def row(file, kind, location, value, message, z="違反"):
    return dict(finding("color-difference", file, message, location, kind), value=str(value), z=z)


def pairs(tree):
    """(種類, トークン, 相手) の列。半透明の色を含む対は、別に返す。"""
    out, translucent = [], []
    for name in tree.tokens:
        if tree.type_of(name) != "color":
            continue
        for kind, (key, _, _) in KEYS.items():
            for item in tree.waiso(name).get(kind) or []:
                other = tokens.reference(item[key])
                colors = (tree.color(name), tree.color(other))
                if any(c is None for c in colors):
                    continue
                if any(float(c.get("alpha", 1)) < 1 for c in colors):
                    translucent.append((name, other))
                else:
                    out.append((kind, name, other))
    return out, translucent


def check(file, params):
    tree = tokens.load(file)
    found, translucent = pairs(tree)
    rows = [row(file, "translucent", f"{a}、{b}", "", "半透明の色の色差は計算しない", "情報不足") for a, b in translucent]
    if not found:
        return rows
    theta = tree.top_waiso().get("thresholds") or {}
    if any(KEYS[kind][1] not in theta for kind, _, _ in found):
        return rows + [row(file, "no-threshold", str(file), len(found), "対があるのに、しきい値がない", "情報不足")]
    first, approved = reports.first_threshold(file, "color-difference")
    if first is not None and theta != first and theta not in approved:
        rows.append(row(file, "threshold-changed", str(file), f"{theta}、{first}", "しきい値が最初の記録から変わった"))
    colors = {n: tree.color(n) for _, a, b in found for n in (a, b)}
    measured = runner.run("colors", stdin={"colors": colors, "pairs": [[a, b] for _, a, b in found]})["de00"]
    for (kind, a, b), de in zip(found, measured):
        bound, name = theta[KEYS[kind][1]], KEYS[kind][2]
        if (kind == "distinct" and de < bound) or (kind == "match" and de > bound):
            relation = "小さい" if kind == "distinct" else "大きい"
            rows.append(row(file, name, f"{a}、{b}", f"{de:.4f}、{bound}", f"{a}、{b} の色差 {de:.4f} が {bound} より{relation}"))
    return rows
