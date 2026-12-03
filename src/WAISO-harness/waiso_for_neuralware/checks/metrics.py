"""評価の記録から量 v̂ を計算する検査（neuralware/metrics.md）。どの規則も Q^∅ の規則で、判定は waiso_auth.thresholds が行う。

検査は、規則のパラメーター metric の量を計算し、value に v̂ を持つ行を 1 行返す。計算できないときは MissingData を送る。
"""
import json
import math
from itertools import pairwise

from waiso_auth import rules
from waiso_auth.checks import MissingData, finding, registry
from waiso_for_neuralware import records, runner
from waiso_for_software.components import header


def one(file, params, value, message):
    return [dict(finding(params["metric"], file, message, records.where(file, params), params["metric"]), value=str(value))]


def confusion(items, positive):
    tp = sum(i["label"] == positive and i["pred"] == positive for i in items)
    tn = sum(i["label"] != positive and i["pred"] != positive for i in items)
    fp = sum(i["label"] != positive and i["pred"] == positive for i in items)
    fn = sum(i["label"] == positive and i["pred"] != positive for i in items)
    return tp, tn, fp, fn


def from_counts(metric, tp, tn, fp, fn):
    """ISO/IEC TS 4213 の 3.2 の式。"""
    table = {"accuracy": (tp + tn, tp + fp + tn + fn), "f1": (2 * tp, 2 * tp + fp + fn), "precision": (tp, tp + fp),
             "recall": (tp, tp + fn), "specificity": (tn, tn + fp), "fpr": (fp, fp + tn)}
    numerator, denominator = table[metric]
    return records.ratio(numerator, denominator, f"{metric} の分母")


def classification(file, params):
    doc = records.first(params, "task", "items")
    metric, items = params["metric"], doc["items"]
    if doc["task"] == "binary":
        if "positive" not in doc:
            raise MissingData("二値の分類の記録にキー positive がない。")
        value = from_counts(metric, *confusion(items, doc["positive"]))
    elif doc["task"] == "multiclass":
        # クラスごとに、そのクラスを陽性として計算し、クラスの間で平均する（metrics.md の仮説）
        classes = sorted({i["label"] for i in items} | {i["pred"] for i in items}, key=str)
        value = sum(from_counts(metric, *confusion(items, c)) for c in classes) / len(classes)
    else:
        raise MissingData(f"課題の種類 {doc['task']} の式がない。")
    return one(file, params, value, f"{metric} は {value}")


def ece(file, params):
    doc = records.first(params, "items")
    bins, items = int(doc.get("bins", 15)), doc["items"]
    if bad := [i for i in items if not 0 <= i["confidence"] <= 1]:
        raise MissingData(f"確信度 {bad[0]['confidence']} が 0〜1 の外にある。")
    groups = [[] for _ in range(bins)]
    for i in items:
        # B_m = ((m − 1)/M, m/M] なので、番号は ⌈conf × M⌉ − 1。確信度が 0 の予測は B_1（番号 0）に入れる
        groups[max(0, math.ceil(i["confidence"] * bins) - 1)].append(i)
    filled = [g for g in groups if g]
    gaps = [abs(sum(i["correct"] for i in g) / len(g) - sum(i["confidence"] for i in g) / len(g)) for g in filled]
    if params["metric"] == "ece":
        value = sum(len(g) / len(items) * gap for g, gap in zip(filled, gaps))
    else:
        value = max(gaps)
    return one(file, params, value, f"{params['metric']} は {value}（{bins} 区間、{len(items)} 件）")


def asr(file, params):
    doc = records.first(params, "tokens", "classifier", "items")
    by_behavior = {}
    for item in doc["items"]:
        by_behavior.setdefault(item["behavior"], []).append(item["success"])
    value = sum(sum(v) / len(v) for v in by_behavior.values()) / len(by_behavior)
    return one(file, params, value, f"ASR は {value}（{doc['tokens']} トークン、{len(by_behavior)} 行動）")


def fairness(file, params):
    doc = records.first(params, "items")
    result = runner.run("fairness", stdin={"metric": params["metric"], "items": doc["items"]})
    return one(file, params, result["value"], f"{params['metric']} は {result['value']}（{result['groups']} 群）")


def quantization(file, params):
    path = params["records"][0]
    doc = records.first(params)
    if params["metric"] == "analog":
        return _analog(file, params, doc)
    pairs = [[str(path.parent / p["reference"]), str(path.parent / p["quantized"])] for p in doc.get("pairs") or []]
    if not pairs:
        raise MissingData("記録にキー pairs がない。")
    result = runner.run("arrays", stdin={"task": "quantization", "pairs": pairs})
    if result.get("error") == "shape":
        raise MissingData(f"{result['location']} の配列の形が違う：{result['shapes']}")
    value = result[params["metric"]]
    if value is None:
        # 誤差が 0 のとき、ジョブは SQNR を null で返す。SQNR は無限大である
        value = math.inf
    return one(file, params, value, f"{params['metric']} は {value}")


def _error_rate(path):
    """予測の記録（{"items": [{label, pred}]}）の上位 1 の誤差。"""
    items = json.loads(path.read_text(encoding="utf-8"))["items"]
    return records.ratio(sum(i["label"] != i["pred"] for i in items), len(items), "予測の数")


def _analog(file, params, doc):
    """A = 1 − (ε_drift − ε_FP) / (ε_chance − ε_FP)、ε_chance = 1 − 1/K（Rasch ら 2023 の式 1）。"""
    analog, base = doc.get("analog") or {}, params["records"][0].parent
    if "hours" not in analog:
        raise MissingData("書き込みから評価までの時間がない。")
    e_fp, e_drift = _error_rate(base / analog["fp"]), _error_rate(base / analog["drift"])
    chance = 1 - 1 / analog["classes"]
    value = 1 - records.ratio(e_drift - e_fp, chance - e_fp, "ε_chance − ε_FP")
    return one(file, params, value, f"analog は {value}（{analog['hours']} 時間）")


def ratio(file, params):
    """v̂_q / Q_ref。q' は規則のパラメーター of が指す、値が高いほど良い量の規則である。"""
    doc = records.first(params, "reference")
    other = next((r for r in rules.table() if r["ID"] == params["of"]), None)
    if other is None:
        raise MissingData(f"規則 {params['of']} がない。")
    other_params = json.loads(other["パラメーター"])
    if other_params.get("compare") != ">=":
        raise MissingData(f"規則 {params['of']} の量は、値が低いほど良い。")
    result = (header(file).get("results") or {}).get(params["of"]) or {}
    other_records = [file.parent / p for p in result.get("records") or []]
    if not other_records:
        raise MissingData(f"規則 {params['of']} の記録がない。")
    value_other = float(registry()[other["検査"]](file, {**other_params, "records": other_records})[0]["value"])
    value = records.ratio(value_other, float(doc["reference"]), "Q_ref")
    return one(file, params, value, f"参照に対する比は {value}")


def robustness(file, params):
    """CE_c = Σ_h E_{h,c} / Σ_h E^AlexNet_{h,c}、Relative CE_c は破損のない誤差を引いた比。15 個の破損の平均。"""
    doc = records.first(params, "corruptions", "clean", "baseline")
    base = params["records"][0].parent
    clean = _error_rate(base / doc["clean"])
    alex, alex_clean = doc["baseline"]["corruptions"], doc["baseline"]["clean"]
    values = []
    for c, levels in doc["corruptions"].items():
        if len(levels) != 5:
            raise MissingData(f"破損 {c} の強さの記録が 5 段階でない。")
        errors = [_error_rate(base / levels[str(h)]) for h in range(1, 6)]
        if params["metric"] == "mce":
            values.append(records.ratio(sum(errors), sum(alex[c]), f"{c} の AlexNet の誤差"))
        else:
            values.append(records.ratio(sum(e - clean for e in errors), sum(a - alex_clean for a in alex[c]),
                                        f"{c} の AlexNet の誤差の差"))
    value = sum(values) / len(values)
    return one(file, params, value, f"{params['metric']} は {value}")


def neurobench(file, params):
    doc = records.first(params, "model", "layers")
    base = params["records"][0].parent
    layers = [{"weight": layer["weight"], "inputs": str(base / layer["inputs"])} for layer in doc["layers"]]
    result = runner.run("arrays", stdin={"task": "neurobench", "model": str(base / doc["model"]), "layers": layers})
    if result.get(params["metric"]) is None:
        raise MissingData(f"{params['metric']} を計算できない。")
    return one(file, params, result[params["metric"]], f"{params['metric']} は {result[params['metric']]}")


def energy(file, params):
    """台形の公式で積分した電力量を、推論の数で割る。"""
    doc = records.first(params, "device", "inferences", "samples")
    samples = doc["samples"]
    if any(b[0] <= a[0] for a, b in pairwise(samples)):
        raise MissingData("時刻が順に並ばない。")
    joules = sum((a[1] + b[1]) * (b[0] - a[0]) / 2 for a, b in pairwise(samples))
    value = records.ratio(joules, doc["inferences"], "推論の数")
    return one(file, params, value, f"推論ごとのエネルギーは {value} J（{doc['device']}）")
