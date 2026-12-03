"""docs-readability：和文の読みやすさ X を、jReadability の記録から計算する（design.md「docs-readability」）。

規則 WI-38 は Q^∅ の規則で、比べ方と日付の条件は waiso_auth.thresholds.judge が判定する。
X = −0.056 ℓ̄ − 0.126 r_漢語 − 0.042 r_和語 − 0.145 r_動詞 − 0.044 r_助詞 + 11.724（Lee の式。r は百分率）。
"""
import json

from waiso_auth.checks import MissingData, finding

COEFFICIENTS = {"mean_length": -0.056, "kango": -0.126, "wago": -0.042, "verb": -0.145, "particle": -0.044}
INTERCEPT = 11.724


def score(record):
    if missing := [k for k in COEFFICIENTS if k not in record]:
        raise MissingData(f"読みやすさの記録に、{'、'.join(missing)} の値がない。")
    return sum(c * float(record[k]) for k, c in COEFFICIENTS.items()) + INTERCEPT


def check(file, params):
    records = params.get("records") or []
    if len(records) != 1:
        raise MissingData("読みやすさの記録は 1 個のファイルである。")
    value = score(json.loads(records[0].read_text(encoding="utf-8")))
    return [dict(finding("docs-readability", file, f"読みやすさ X = {value:.3f}", str(file), "readability"),
                 value=f"{value:.3f}")]
