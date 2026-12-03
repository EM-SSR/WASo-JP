# checks

Software の判定 $\mathrm{judge}_\omega$ である。式は docs/waiso-auth/software/formalization.md「検査」にある。規則の表の「検査」の列が、次の名前を指す。

| 検査 | モジュール | 成果物の型 | 規則のパラメーター |
|---|---|---|---|
| sw-test | testing.py | 試験の結果（JUnit XML） | なし |
| sw-cov-stmt、sw-cov-dec、sw-cov-mcdc | coverage_rate.py | 網羅率の記録（LCOV） | defaults：分類 → 出典のしきい値 |
| sw-lint、sw-type | diagnostics.py | 診断の記録（SARIF） | なし。しきい値は分類の記録の thresholds |
| sw-complexity | diagnostics.py | 診断の記録 | max（既定 10）、relaxed（既定 15） |
| sw-5055 | diagnostics.py | 診断の記録 | cwe：ISO/IEC 5055 の特性 → CWE の番号の列。特性のキー χ（reliability など）で、記録のしきい値の欄 cwe-χ を読む |
| sw-proof | diagnostics.py | 診断の記録 | なし |
| sw-trace | trace.py | トレース行列（qmd） | なし |
| sw-component-map、sw-crit | criticality.py | 重要度の分類の記録（qmd） | なし |

sw-cov-just は、判定者が L の規則で、エディターが判定する。

LCOV と SARIF の成果物は、成果物のディレクトリーから親へたどって最初に見付けた、重要度の分類の記録を使う（components.find）。記録がないか、同じディレクトリーに 2 個あるとき、判定の値は情報不足になる。
