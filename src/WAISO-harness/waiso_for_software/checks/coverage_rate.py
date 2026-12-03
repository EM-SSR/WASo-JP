"""sw-cov-stmt、sw-cov-dec、sw-cov-mcdc：コンポーネントごとの網羅率 cov_m(x) としきい値 θ_m(c(x)) を比べる。

cov_m(x) = (Σ_{s∈files(x)} h_m(s) + |J_m(x)|) / Σ_{s∈files(x)} t_m(s)（software/formalization.md「網羅率」）。
J_m(x) の数は、重要度の分類の記録のコンポーネントの欄 justified（m → 分析で振る舞いを確認した箇所の数）に書く。
規則のパラメーターは {"defaults": {"A": 1, "B": 1}} の形で、defaults は出典にある分類ごとの値である。m は検査の名前で決まる。
"""
import datetime
from pathlib import Path

from waiso_auth.checks import MissingData, finding
from waiso_for_software import adapters, components
from waiso_for_software.formats import lcov

COUNTERS = {"stmt": ("LH", "LF"), "dec": ("BRH", "BRF"), "mcdc": ("MCH", "MCF")}


def _evaluated(file):
    """評価の時刻は、網羅率の記録を書いた時刻である。"""
    return datetime.datetime.fromtimestamp(file.stat().st_mtime)


def _sums(record, comp, table, metric):
    """(網羅した数, 全体の数, LCOV がコンポーネントのファイルを 1 個でも持つか)。"""
    hit_key, total_key = COUNTERS[metric]
    mine = [counts for sf, counts in table.items() if record.owner(sf) is comp]
    return sum(c[hit_key] for c in mine), sum(c[total_key] for c in mine), bool(mine)


def for_metric(metric):
    def check(file, params):
        return sw_cov(file, params, metric)
    return check


def languages_of(table):
    """LCOV の SF の拡張子から決まる言語の集合。網羅率は言語のアダプターごとに別の LCOV に書くので、
    ほかの言語のコンポーネントは、この LCOV では判定しない。"""
    suffixes = {Path(sf).suffix.lower() for sf in table}
    return {name for name, a in adapters.languages().items() if suffixes & set(a.suffixes)}


def sw_cov(file, params, metric):
    record, table = components.find(file), lcov(file)
    langs = languages_of(table)
    rows = []
    for comp in record.components.values():
        if comp.language not in langs:
            continue
        if metric not in adapters.get(comp.language).cap:
            raise MissingData(f"{comp.language} のツールは {metric} の網羅を測れない。")
        hit, total, measured = _sums(record, comp, table, metric)
        if measured and total == 0:
            # 分岐や条件を 1 個も持たないソースは、網羅する箇所がないので、比べない
            continue
        theta = components.threshold(record, comp, metric, params.get("defaults", {}), _evaluated(file))
        if not measured:
            if theta > 0:
                rows.append(dict(finding(f"sw-cov-{metric}", file, f"{comp.id} のソースが LCOV に 1 行もない。試験が {comp.id} を"
                                     f"読み込んでいないので、網羅率を 0 とする（分類 {record.classification(comp.id)}）。",
                                     comp.id, metric), value="0"))
            continue
        rate = (hit + int(comp.justified.get(metric, 0))) / total
        if rate < theta:
            rows.append(dict(finding(f"sw-cov-{metric}", file, f"{comp.id} の {metric} の網羅率 {rate:.4f} が "
                                     f"しきい値 {theta} を下回る（分類 {record.classification(comp.id)}）。", comp.id, metric),
                             value=f"{rate:.4f}"))
    return rows
