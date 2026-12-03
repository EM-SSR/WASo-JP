"""成果物が書く計算の値 Θ^∅_calc（rules.md「成果物が書く計算の値」）。

各キーは value と written を持つ。value か written がないか、値の条件を満たさないときは MissingData（情報不足）。
written が評価の日付より後のキーは、遅れて書いた値として返す（判定の値は違反）。
"""
import re

from waiso_auth import thresholds
from waiso_auth.checks import MissingData

DISTRIBUTIONS = ("triangular",)
EAC_NAMES = {"ACWP", "BAC", "BCWP", "CPI", "SPI"}


def _int(lo):
    return lambda v: isinstance(v, int) and not isinstance(v, bool) and v >= lo


CONDITIONS = {
    "kappa": lambda v: isinstance(v, (int, float)) and v > 0,
    "eac": lambda v: isinstance(v, str) and set(re.findall(r"[A-Za-z_]\w*", v)) <= EAC_NAMES,
    "jcl_distribution": lambda v: v in DISTRIBUTIONS,
    "jcl_samples": _int(1),
    "jcl_seed": _int(0),
    "replan_max": _int(1),
    "launch": lambda v: v in (0, 1),
    "split_yes": lambda v: isinstance(v, int) and 0 < v <= 11,
    "split_no": lambda v: isinstance(v, int) and 0 <= v < 11,
}


def evaluated(head, rule_id=None):
    """t_eval(δ)：results の評価の開始の日付。規則の results がなければ、最上位の evaluated。"""
    result = (head.get("results") or {}).get(rule_id) or {}
    value = result.get("evaluated") or head.get("evaluated")
    if value is None:
        raise MissingData("評価の日付（results の evaluated）がない。")
    return value


def entry_of(params, key):
    """キーの value と written。どちらかがないか、値の条件を満たさないときは MissingData。"""
    entry = params.get(key) or {}
    if entry.get("value") is None or entry.get("written") is None:
        raise MissingData(f"parameters の {key} に、value か written がない。")
    if not CONDITIONS[key](entry["value"]):
        raise MissingData(f"parameters の {key} の値 {entry['value']} が、値の条件を満たさない。")
    return entry


def use(head, keys, when):
    """(キー → 値, written が when より後のキーの列)。"""
    params = head.get("parameters") or {}
    entries = {key: entry_of(params, key) for key in keys}
    values = {key: e["value"] for key, e in entries.items()}
    if {"split_yes", "split_no"} <= set(values) and values["split_no"] >= values["split_yes"]:
        raise MissingData("split_no は split_yes より小さい。")
    return values, [key for key, e in entries.items() if not thresholds.before(e["written"], when)]
