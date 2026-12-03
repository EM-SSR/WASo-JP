"""Software の検査 K'_SW と、成果物の型 Y_SW。読み込むと waiso_auth に登録する。

検査は共通の形式（JUnit XML、LCOV、SARIF）と qmd だけを読み、言語を引数に持たない（software/formalization.md「言語のアダプター」）。
sw-cov-just は η = L の規則なので、プログラムの検査を持たない。
"""
from waiso_auth import artifact
from waiso_auth.checks import register
from waiso_for_software import DOMAIN, adapters
from waiso_for_software.checks import (
    coverage_rate,
    criticality,
    diagnostics,
    testing,
    trace,
)
from waiso_for_software.formats import is_junit

register({
    "sw-test": testing.sw_test,
    **{f"sw-cov-{m}": coverage_rate.for_metric(m) for m in coverage_rate.COUNTERS},
    "sw-lint": diagnostics.for_quantity("lint"), "sw-type": diagnostics.for_quantity("type"),
    "sw-complexity": diagnostics.complexity,
    "sw-5055": diagnostics.weaknesses, "sw-proof": diagnostics.proof, "sw-trace": trace.sw_trace,
    "sw-component-map": criticality.component_map, "sw-crit": criticality.crit,
}, DOMAIN)


def _xml(path):
    return {"試験の結果"} if is_junit(path) else set()



artifact.register({**{s: {"ソースコード"} for s in adapters.all_suffixes()}, ".xml": artifact.Detector(_xml, {"試験の結果"}),
                   ".info": {"網羅率の記録"}, ".lcov": {"網羅率の記録"}, ".sarif": {"診断の記録"}}, DOMAIN)
artifact.register_types({"トレース行列", "重要度の分類の記録", "設計ドキュメント", "試験計画", "試験報告", "検証報告",
                         "ユーザーマニュアル", "開発計画"}, DOMAIN)
