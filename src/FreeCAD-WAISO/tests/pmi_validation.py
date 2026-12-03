"""書き出した STEP のファイルを、ハーネスの検査 pmi で読み、PMI の検証用のプロパティーを確かめる。

PMI は製品と製造の情報（Product and Manufacturing Information）である。
STEP は ISO 10303（Standard for the Exchange of Product model data）である。
検査 pmi は、src/WAISO-harness/waiso_for_cad/checks/validation.py にある。このスクリプトは、
ハーネスのモジュールを読むだけで、ハーネスのファイルを変えない。

確かめる 2 点は、次のとおりである。
- 送り手の値：ファイルに書いた検証用のプロパティーの値が、FreeCAD のドキュメントから数えた値と同じである。
- 検査 pmi：検査 pmi が、MissingData を送らず、指摘を 1 件も返さない。つまり、送り手の値が、
  検査 pmi が実体から数え直した値と同じである。
"""

import sys
from pathlib import Path

HARNESS_ROOT = Path(__file__).resolve().parents[2] / "WAISO-harness"
sys.path.insert(0, str(HARNESS_ROOT))

from waiso_auth.checks import MissingData  # noqa: E402
from waiso_for_cad.checks import part21, validation  # noqa: E402

PROPERTY_NAME = "pmi validation property"


def sent_values(step_path):
    """ファイルの検証用のプロパティーを、部品の水準の数と、幾何公差の datum references に分けて返す。

    datum references は、幾何公差に結び付く DRAUGHTING_CALLOUT の名前（FreeCAD の Name）で引く。
    """
    model = part21.entities(step_path)
    callout_of = callout_names(model)
    counts, references = {}, {}
    for target, items in part21.properties(model, PROPERTY_NAME):
        if "datum references" in items:
            references[callout_of[target]] = items["datum references"]
        else:
            counts.update({name: int(value) for name, value in items.items()})
    return {"counts": counts, "datum_references": references}


def callout_names(model):
    """意味を持つ PMI の実体の番号から、DRAUGHTING_MODEL_ITEM_ASSOCIATION が結ぶ DRAUGHTING_CALLOUT の名前を引く。"""
    out = {}
    for parts in model.values():
        association = parts.get("DRAUGHTING_MODEL_ITEM_ASSOCIATION")
        if association and "DRAUGHTING_CALLOUT" in model[association[4]]:
            out[association[2]] = model[association[4]]["DRAUGHTING_CALLOUT"][0]
    return out


def run_check(step_path):
    """検査 pmi の指摘の列を返す。MissingData なら、その文を返す。"""
    try:
        return {"findings": validation.pmi(step_path, {}), "missing": None}
    except MissingData as error:
        return {"findings": [], "missing": str(error)}


def pmi_validation(step_path):
    return {"sent": sent_values(step_path), "check": run_check(step_path)}
