"""WBS の検査 mg-wbs-cover、mg-split（checks.md「検査」）。

WBS の YAML の欄 elements は、id、parent、answers（ECSS-M-ST-10C の附属書 H の 11 個の質問への答え）を持つ。
欄 schedule は、日程か TPL のパス（WBS のディレクトリーからの相対パス）である。
"""
from pathlib import Path

from waiso_auth import thresholds
from waiso_auth.checks import MissingData
from waiso_for_management import parameters, plan
from waiso_for_management.checks.network import row

YES = (True, "はい", "yes")


def leaves(head):
    elements = head.get("elements") or []
    if not elements:
        raise MissingData("WBS の YAML に、欄 elements がない。")
    parents = {str(e.get("parent")) for e in elements if e.get("parent")}
    return [e for e in elements if str(e["id"]) not in parents]


def check_cover(file, params):
    head = thresholds.header(Path(file))
    if not head.get("schedule"):
        raise MissingData("WBS の YAML に、欄 schedule がない。")
    p = plan.load(Path(file).parent / head["schedule"])
    packages = {str(e["id"]) for e in leaves(head)}
    work = [a for a in p.activities.values() if a.id not in (p.start, p.finish)]
    out = [row("mg-wbs-cover", file, f"作業 {a.id} の WBS のコード「{a.account}」が、作業パッケージにない", a.id,
               "uncovered-activity", a.account) for a in work if a.account not in packages]
    used = {a.account for a in work}
    out += [row("mg-wbs-cover", file, f"作業パッケージ {w} に作業がない", w, "empty-package", w)
            for w in sorted(packages - used)]
    return out


def check_split(file, params):
    """s(w) ≥ y⁺ の葉は違反（分解する）。y⁻ < s(w) < y⁺ の葉は、人間が判定する行（判定の値は人の確認）。"""
    head = thresholds.header(Path(file))
    values, late = parameters.use(head, ["split_yes", "split_no"], parameters.evaluated(head, "WR-16"))
    if late:
        return [row("mg-split", file, f"計算の値 {'、'.join(late)} を、評価の後に書いた", str(file), "parameter-late")]
    out = []
    for w in leaves(head):
        s = sum(1 for answer in w.get("answers") or [] if answer in YES)
        if s >= values["split_yes"]:
            out.append(row("mg-split", file, f"作業パッケージ {w['id']} は、「はい」が {s} 個で、分解する", w["id"], "split", s))
        elif s > values["split_no"]:
            out.append(dict(row("mg-split", file, f"作業パッケージ {w['id']} は、「はい」が {s} 個で、人間が判定する",
                                w["id"], "split", s), z="人の確認"))
    return out
