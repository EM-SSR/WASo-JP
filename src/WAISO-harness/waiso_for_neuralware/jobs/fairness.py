"""fairlearn で公平性の指標を計算する（neuralware/metrics.md「nw-fairness」）。

waiso_for_neuralware/runner.py が、fairlearn を入れた uv の環境で走らせる。waiso のパッケージを読み込まない。
入力は標準入力の JSON {"metric": dpd か dpr か eod, "items": [{group, label, pred}]}、出力は {"value", "groups"}。
"""
import json
import sys

from fairlearn.metrics import (
    demographic_parity_difference,
    demographic_parity_ratio,
    equalized_odds_difference,
)

FUNCTIONS = {"dpd": demographic_parity_difference, "dpr": demographic_parity_ratio, "eod": equalized_odds_difference}


def main():
    data = json.load(sys.stdin)
    items = data["items"]
    y_true, y_pred, groups = ([i[k] for i in items] for k in ("label", "pred", "group"))
    value = FUNCTIONS[data["metric"]](y_true, y_pred, sensitive_features=groups)
    json.dump({"value": float(value), "groups": len(set(groups))}, sys.stdout)


if __name__ == "__main__":
    main()
