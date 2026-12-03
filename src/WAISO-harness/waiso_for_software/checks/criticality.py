"""重要度の分類の記録の検査。sw-component-map と sw-crit（software/formalization.md「重要度の分類」）。"""
from waiso_auth.checks import finding
from waiso_for_software import components


def component_map(file, params):
    """全てのソースファイル s ∈ Src(δ) が、ちょうど 1 個のコンポーネントに属する。"""
    record = components.load(file)
    owned = {}
    for comp in record.components.values():
        for f in record.files(comp):
            owned.setdefault(f, []).append(comp.id)
    rows = []
    for f in sorted(record.sources_all()):
        owners = owned.get(f, [])
        if len(owners) != 1:
            where = f.relative_to(record.root).as_posix()
            rows.append(dict(finding("sw-component-map", file, f"{where} の持ち主のコンポーネントが {len(owners)} 個ある："
                                     f"{'、'.join(owners) or 'なし'}", where, "ownership"), value=str(len(owners))))
    return rows


def crit(file, params):
    """ψ_crit：記録の c と、c(x) = max_≻ {c0(y) : (x, y) ∈ I*} で計算し直した値が違う。"""
    record = components.load(file)
    rows = []
    for comp in record.components.values():
        expected = record.classification(comp.id)
        if comp.c != expected:
            rows.append(dict(finding("sw-crit", file, f"{comp.id} の分類 c は {expected} である（記録は {comp.c or 'なし'}）。"
                                     "干渉するコンポーネントの最も高い分類を引き継ぐ（ECSS-Q-ST-80C 6.2.2.10）。",
                                     comp.id, "classification"), value=expected))
    return rows
