"""管理 GUI のビューの値：プロファイル、依存の木。式は docs/waiso-auth/formalization/gui.md に従う。

所見のビューは verify.listing を使う。
"""
from collections import Counter

from waiso import standards
from waiso_auth import artifact, process, rules
from waiso_auth.checks import names_by_domain

STATES = ("提案", "承認", "要確認", "廃止")


def profiles():
    """分野ごとの |S_d|、σ_q ごとの |Q_d|、検査、工程のモデル、|Δ_d|。

    分野 0 の規格と規則は、全ての分野に数える。祖先のプロファイルの規格、規則、検査も数える（Neuralware は Software を含む）。
    """
    checks = names_by_domain()
    table = rules.table()
    models = process.models()
    out = []
    for d in sorted({*checks, *artifact.domains()} - {"0"}):
        shared = {"0"} | artifact.lineage(d)
        count = Counter(r["state"] for r in table if r["分野"] in shared)
        name, table_md = models.get(d, (None, None))
        out.append({
            "domain": d,
            "ancestors": sorted(artifact.lineage(d) - {d}),
            "standards": sum(standards.DOMAIN.get(s["group"]) in shared for s in standards.table()),
            "rules": {s: count[s] for s in STATES},
            "checks": [c for k in sorted(shared) for c in checks.get(k, [])],
            "types": sorted(artifact.domains().get(d, [])),
            "model": name,
            "deliverables": len(process.rows(table_md)) if table_md else 0,
        })
    return out


def approval_groups():
    """承認を待つ規則の、表のファイルごとの要約。人間は要約を読み、ファイルごとに 1 回で決める。"""
    pending = [r for r in rules.table() if r["state"] in ("提案", "要確認")]
    out = []
    for file in sorted({r["file"] for r in pending}):
        rows = [r for r in pending if r["file"] == file]
        out.append({
            "file": file,
            "path": f"docs/waiso/rules/{file}",
            "count": len(rows),
            "states": dict(Counter(r["state"] for r in rows)),
            "eta": dict(Counter(r["判定者"] for r in rows)),
            "levels": dict(Counter(r["水準"] for r in rows)),
            "major": [r["ID"] for r in rows if r["重大"] == "1"],
            "escalate": [f"{r['ID']}（{r['件数']} 件）" for r in rows if r["件数"].isdigit()],
            "human": [r["ID"] for r in rows if r["判定者"] == "H"],
            "standards": sorted({r["規格"] for r in rows}),
            "rules": rows,
        })
    return out


def tree():
    """依存の木 (P, E) の mermaid の定義。ノードには、society/plugins.py が読み込む順の番号を付ける。"""
    from society import plugins

    names = [p.NAME for p, _ in plugins.PLUGINS]
    lines = ["flowchart BT"]
    lines += [f'  n{i}["{i + 1}. {name}"]' for i, name in enumerate(names)]
    for i, (p, _) in enumerate(plugins.PLUGINS):
        lines += [f"  n{i} --> n{names.index(dep)}" for dep in getattr(p, "DEPENDS", ()) if dep in names]
    return {"order": names, "mermaid": "\n".join(lines)}
