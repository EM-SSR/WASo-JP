"""MG の検査 K'_MG と、成果物の型 Y_MG。読み込むと waiso_auth に登録する（design.md「登録」）。

拡張子の規則は 3 個である。.xer は日程。.xml は根の要素が MSPDI の Project か P6 の APIBusinessObjects のとき日程。
.json は名前が .plan.json で終わるときタスクの計画。.xml と .json の関数は、ほかの分野の関数と型が重ならない。
"""
import re

from waiso_auth import artifact
from waiso_auth.checks import register
from waiso_for_management import DOMAIN, PLAN, SCHEDULE, TYPES
from waiso_for_management.checks import documents, earned_value, load, network, wbs

register({"mg-acyclic": network.check_acyclic, "mg-logic": network.check_logic,
          "mg-critical-path": network.check_critical_path, "mg-float": network.check_float,
          "mg-resource-load": load.check_resource_load, "mg-vertical-trace": load.check_vertical_trace,
          "mg-wbs-cover": wbs.check_cover, "mg-split": wbs.check_split, "mg-evm": earned_value.check_evm,
          "mg-jcl": earned_value.check_jcl, "mg-risk-index": documents.check_risk_index,
          "mg-items": documents.check_items, "mg-gate": documents.check_gate}, DOMAIN)


def _xml(path):
    with open(path, encoding="utf-8", errors="replace") as f:
        head = f.read(2000)
    root = re.search(r"<(?!\?|!)([\w:.-]+)", head)
    return {SCHEDULE} if root and root.group(1).split(":")[-1] in ("Project", "APIBusinessObjects") else set()


def _json(path):
    return {PLAN} if str(path).lower().endswith(".plan.json") else set()



artifact.register({".xer": {SCHEDULE}, ".xml": artifact.Detector(_xml, {SCHEDULE}), ".json": artifact.Detector(_json, {PLAN})}, DOMAIN)
artifact.register_types(set(TYPES), DOMAIN)
