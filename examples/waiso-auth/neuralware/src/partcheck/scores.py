"""評価の量を計算する（PCHK-SDD の「評価」）。

式は、docs/waiso-auth/neuralware/metrics.md の式と同じである。モデルの評価の報告書（PCHK-EVLR）の欄 results の値は、
この関数で計算した値である。陽性は不良（1）である。
"""
import math
from dataclasses import dataclass


@dataclass(frozen=True)
class Confusion:
    tp: int
    tn: int
    fp: int
    fn: int


def confusion(labels: list[int], preds: list[int], positive: int = 1) -> Confusion:
    pairs = list(zip(labels, preds))
    tp = sum(y == positive and p == positive for y, p in pairs)
    tn = sum(y != positive and p != positive for y, p in pairs)
    fp = sum(y != positive and p == positive for y, p in pairs)
    fn = sum(y == positive and p != positive for y, p in pairs)
    return Confusion(tp, tn, fp, fn)


def classification(c: Confusion) -> dict[str, float]:
    """ISO/IEC TS 4213 の 3.2 の式。"""
    return {"accuracy": (c.tp + c.tn) / (c.tp + c.tn + c.fp + c.fn), "f1": 2 * c.tp / (2 * c.tp + c.fp + c.fn),
            "precision": c.tp / (c.tp + c.fp), "recall": c.tp / (c.tp + c.fn), "specificity": c.tn / (c.tn + c.fp),
            "fpr": c.fp / (c.fp + c.tn)}


def bin_index(confidence: float, bins: int) -> int:
    """B_m = ((m − 1)/M, m/M]。確信度 0 は B_1 に入れる。返す番号は m − 1 である。"""
    return max(0, math.ceil(confidence * bins) - 1)


def calibration(confidences: list[float], correct: list[int], bins: int = 15) -> dict[str, float]:
    """Guo ら 2017 の ECE と MCE。"""
    groups: list[list[tuple[float, int]]] = [[] for _ in range(bins)]
    for c, k in zip(confidences, correct):
        groups[bin_index(c, bins)].append((c, k))
    filled = [g for g in groups if g]
    gaps = [abs(sum(k for _, k in g) / len(g) - sum(c for c, _ in g) / len(g)) for g in filled]
    ece = sum(len(g) / len(confidences) * gap for g, gap in zip(filled, gaps))
    return {"ece": ece, "mce": max(gaps)}


def rates_by_group(labels: list[int], preds: list[int], groups: list[str]) -> dict[str, tuple[float, float, float]]:
    """群ごとの（選択率、真陽性率、偽陽性率）。"""
    out = {}
    for g in sorted(set(groups)):
        ys = [y for y, gg in zip(labels, groups) if gg == g]
        ps = [p for p, gg in zip(preds, groups) if gg == g]
        c = confusion(ys, ps)
        out[g] = (sum(ps) / len(ps), c.tp / (c.tp + c.fn), c.fp / (c.fp + c.tn))
    return out


def fairness(labels: list[int], preds: list[int], groups: list[str]) -> dict[str, float]:
    """DPD、DPR、EOD。fairlearn の demographic_parity_difference などと同じ式である。"""
    rates = list(rates_by_group(labels, preds, groups).values())
    selection = [r[0] for r in rates]
    tpr_gap = max(r[1] for r in rates) - min(r[1] for r in rates)
    fpr_gap = max(r[2] for r in rates) - min(r[2] for r in rates)
    return {"dpd": max(selection) - min(selection), "dpr": min(selection) / max(selection),
            "eod": max(tpr_gap, fpr_gap)}


def quantization(reference: list[float], quantized: list[float]) -> dict[str, float]:
    """SQNR（dB）と正規化 L2 誤差。誤差が 0 のとき、SQNR は無限大である。"""
    signal = math.sqrt(sum(x * x for x in reference))
    noise = math.sqrt(sum((x - y) ** 2 for x, y in zip(reference, quantized)))
    sqnr = math.inf
    if noise > 0:
        sqnr = 20 * math.log10(signal / noise)
    return {"sqnr": sqnr, "l2": noise / signal}
