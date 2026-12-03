"""所見の分類 χ、扱い act、提出の条件 submit。式は docs/waiso-auth/formalization/review.md と generalization.md に従う。

判定の値 z は、検査の結果（判定者が P）、エディター（L）、人間（H）が決める。
"""
from collections import Counter

VERDICTS = ("合格", "違反", "情報不足", "人の確認", "対象外")
MAJOR, MINOR, CONCERN = "重大な不適合", "軽微な不適合", "懸念事項"
# 「改善の機会」は 17021-1 の区分にあるが、審査からは出さない（formalization/review.md「分類と扱い」）。
CLASSES = (MAJOR, MINOR, CONCERN, "改善の機会")


def classify(level, z, major):
    """χ(f_q)。合格と対象外の規則は所見にならないので None を返す。"""
    if z not in VERDICTS:
        raise ValueError(f"判定の値は {'、'.join(VERDICTS)} のどれかにする：{z}")
    if z in ("合格", "対象外"):
        return None
    if level == "知識" or z in ("情報不足", "人の確認"):
        return CONCERN
    return MAJOR if major else MINOR


def escalate(findings, limits):
    """同じ規則 q の軽微な不適合が n_q 件以上なら、それらを全て重大な不適合にする。limits は q → n_q（None は上げない）。"""
    count = Counter(f["rule"] for f in findings if f["chi"] == MINOR)
    for f in findings:
        n = limits.get(f["rule"])
        if f["chi"] == MINOR and n is not None and count[f["rule"]] >= n:
            f["chi"] = MAJOR
    return findings


def act(chi):
    return "差戻し" if chi in (MAJOR, MINOR) else "注意"


def submit(findings):
    """submit(δ)。差戻しの所見が一つもなければ、成果物を提出できる。"""
    return not any(act(f["chi"]) == "差戻し" for f in findings)
