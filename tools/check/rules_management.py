"""MG の規則の表の版 1 について、計画のフェーズ 5 の合格基準のうち 7 個を確認する。

計画は docs/waiso-auth/profiles/bootstrap-docs-management-math.md である。リポジトリーのルートで次を実行する。

    python tools/check/rules_management.py

確認する項目は、次の 7 個である。一つでも成り立たなければ、終了コード 1 を返す。

1. 列：全ての規則が、規格、箇条、水準、判定者、分野を持つ
2. 理由：全ての規則が、節「判定者、重大、件数の理由」に重大と件数の理由を持つ。判定者が P でない規則は、判定者の理由も持つ
3. 型の制約：tree.md「プロファイルの祖先と型の制約」の三つの式が成り立つ
4. Q^∅：threshold が artifact の規則が、review.md の Q^∅ の式を満たす
5. LH：判定者が LH の規則の範囲が、S でない
6. 検査：management/checks.md の 13 個の検査の各々に、規則が 1 件以上ある
7. 原文：水準が本文か無料の規則の箇条について、その箇条を含む原文のユニットが units.jsonl にある
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RULES = ROOT / "docs/waiso/rules"
MG_DIR = RULES / "management"
MG_FILES = sorted(MG_DIR.glob("*.md"))
UNITS = ROOT / ".work/units/waiso/units.jsonl"
MG_FORMALIZATION = ROOT / "docs/waiso-auth/management/formalization.md"
MG_CHECKS = ROOT / "docs/waiso-auth/management/checks.md"
DOCS_FORMALIZATION = ROOT / "docs/waiso-auth/documentation/formalization.md"
DOCS_CHECKS = ROOT / "docs/waiso-auth/documentation/checks.md"
TREE = ROOT / "docs/waiso-auth/formalization/tree.md"

HEAD = ["ID", "規格", "箇条", "水準", "範囲", "対象", "検査", "規則", "パラメーター", "判定者", "分野", "重大", "件数"]
REASON_HEAD = ["ID", "判定者の理由", "重大の理由", "件数の理由"]
LEVELS = {"本文", "無料", "知識"}
JUDGES = {"P", "L", "H", "LH"}
# K_0 は、全ての分野で共有する検査である（tree.md「auth が出す関数と型」）。
SHARED_CHECKS = {"titleblock", "doctype", "requirement"}
# Q^∅ の規則の対象に許す形式（review.md「規則の表のパラメーターの列」）。
QEMPTY_FORMATS = {"qmd", "markdown", "TPL の JSON"}
# 原文のユニットの ID が箇条の番号と違う箇条の、ユニットの ID。
CLAUSE_UNITS = {
    "最良の実践 2": "best-practice-2",
    "最良の実践 5": "best-practice-5",
    "最良の実践 7": "best-practice-7",
    "附属書 IV": "appendix-iv",
    "附属書 VI": "appendix-vi",
    "表 23": "table-23",
    "附属書 H": "annex-h",
}


def cells(line):
    """表の行を、前後の空白を除いたセルの列にする。表の行でなければ None を返す。"""
    if not line.startswith("|"):
        return None
    return [c.strip() for c in line.strip().strip("|").split("|")]


def tables(path, head):
    """ファイルの中で、見出しが head の表の行を、列の名前から値への dict の列で返す。"""
    rows, inside = [], False
    for line in path.read_text(encoding="utf-8").splitlines():
        row = cells(line)
        if row == head:
            inside = True
        elif row is None:
            inside = False
        elif inside and not set(line) <= set("|-: "):
            rows.append(dict(zip(head, row), file=path.name))
    return rows


def split_list(value):
    return [v.strip() for v in value.split("、") if v.strip()]


def check_columns(rules):
    bad = []
    for r in rules:
        for col in ("規格", "箇条", "水準", "判定者", "分野"):
            if r.get(col, "") in ("", "—"):
                bad.append(f"{r['ID']}: {col} がない")
        if r["水準"] not in LEVELS:
            bad.append(f"{r['ID']}: 水準 {r['水準']}")
        if r["判定者"] not in JUDGES:
            bad.append(f"{r['ID']}: 判定者 {r['判定者']}")
    return bad


def check_reasons(rules, reasons):
    by_id = {r["ID"]: r for r in reasons}
    bad = []
    for r in rules:
        reason = by_id.get(r["ID"])
        if reason is None:
            bad.append(f"{r['ID']}: 理由の行がない")
            continue
        for col in ("重大の理由", "件数の理由"):
            if reason[col] in ("", "—"):
                bad.append(f"{r['ID']}: {col} がない")
        if r["判定者"] != "P" and reason["判定者の理由"] in ("", "—"):
            bad.append(f"{r['ID']}: 判定者の理由がない")
    return bad


def mg_types():
    """management/formalization.md の型の表から、型から形式の集合への対応を返す。"""
    head = ["型 $y \\in Y_{\\text{MG}}$", "形式", "$g(y)$", "出典"]
    types = {}
    for row in tables(MG_FORMALIZATION, head):
        formats = {format_name(f) for f in split_list(row["形式"])}
        for name in split_list(row[head[0]]):
            types[name] = formats
    return types


def format_name(text):
    """型の表の形式の値を、review.md の形式の名前にする。"""
    if text.startswith("qmd"):
        return "qmd"
    if ".plan.json" in text:
        return "TPL の JSON"
    return text


def math_set(path, pattern):
    """式の行の \\text{...} の集合を取り出す。"""
    for line in path.read_text(encoding="utf-8").splitlines():
        if re.search(pattern, line):
            return set(re.findall(r"\\text\{([^}]*)\}", line.split("=")[-1]))
    raise SystemExit(f"{path} に {pattern} の行がない")


def check_names(path, prefix):
    names = set()
    for line in path.read_text(encoding="utf-8").splitlines():
        row = cells(line)
        if row and row[0].startswith(prefix):
            names.add(row[0])
    return names


def other_domain_types(y_shared):
    """MG、Docs、0 でない分野の規則の対象の型から、Y_0 と Y_Docs を除いた集合。"""
    types = set()
    for path in RULES.rglob("*.md"):
        if MG_DIR in path.parents:
            continue
        for r in tables(path, HEAD):
            if r.get("分野") not in ("MG", "Docs", "0"):
                types |= set(split_list(r.get("対象", "")))
    return types - y_shared


def check_tree(rules, y_mg, y_docs, y_zero):
    bad = []
    for name, other in (("Y_Docs", y_docs), ("Y_0", y_zero), ("ほかの分野", other_domain_types(y_docs | y_zero))):
        common = set(y_mg) & other
        if common:
            bad.append(f"Y_MG と {name} が共通の型を持つ: {sorted(common)}")
    k_mg = SHARED_CHECKS | check_names(MG_CHECKS, "mg-") | check_names(DOCS_CHECKS, "docs-")
    y_star = set(y_mg) | y_docs
    for r in rules:
        if r["範囲"] == "S" and r["検査"] not in k_mg:
            bad.append(f"{r['ID']}: 検査 {r['検査']} が K_MG にない")
        if r["分野"] != "0":
            extra = set(split_list(r["対象"])) - y_star
            if extra:
                bad.append(f"{r['ID']}: 対象 {sorted(extra)} が Y*_MG にない")
    return bad


def check_qempty(rules, y_mg):
    bad = []
    for r in rules:
        param = parameter(r)
        if param.get("threshold") != "artifact":
            continue
        if r["判定者"] != "P":
            bad.append(f"{r['ID']}: Q^∅ の規則の判定者が P でない")
        if param.get("compare") not in ("<=", ">="):
            bad.append(f"{r['ID']}: compare が <= か >= でない")
        tolerance = param.get("tolerance")
        if not isinstance(tolerance, (int, float)) or tolerance < 0:
            bad.append(f"{r['ID']}: tolerance が 0 以上の数でない")
        for name in split_list(r["対象"]):
            formats = y_mg.get(name, {"qmd"})
            if not formats <= QEMPTY_FORMATS:
                bad.append(f"{r['ID']}: 対象 {name} の形式 {sorted(formats)} が Q^∅ の形式でない")
    return bad


def parameter(rule):
    text = rule["パラメーター"]
    if text in ("", "—"):
        return {}
    return json.loads(text)


def check_lh(rules):
    return [f"{r['ID']}: LH で範囲が S" for r in rules if r["判定者"] == "LH" and r["範囲"] == "S"]


def check_coverage(rules):
    used = {r["検査"] for r in rules}
    missing = sorted(check_names(MG_CHECKS, "mg-") - used)
    return [f"検査 {name} の規則がない" for name in missing]


def unit_ids():
    ids = {}
    for line in UNITS.read_text(encoding="utf-8").splitlines():
        unit = json.loads(line)
        ids.setdefault(unit["standard"], set()).add(unit["id"].split("#")[0])
    return ids


def clause_unit(clause, ids):
    """箇条を含むユニットの ID を返す。DRD の X.2.1 のユニットがなければ、附属書の全体のユニットを使う。"""
    unit = CLAUSE_UNITS.get(clause, clause)
    if unit in ids:
        return unit
    annex = re.match(r"^([A-Z])\.\d", clause)
    if annex and f"annex-{annex.group(1).lower()}" in ids:
        return f"annex-{annex.group(1).lower()}"
    return None


def check_units(rules):
    all_ids = unit_ids()
    bad = []
    for r in rules:
        if r["水準"] == "知識":
            continue
        ids = all_ids.get(r["規格"], set())
        for clause in split_list(r["箇条"]):
            if clause_unit(clause, ids) is None:
                bad.append(f"{r['ID']}: {r['規格']} の {clause} のユニットがない")
    return bad


def report(name, bad):
    print(f"{'OK' if not bad else 'NG'} {name}")
    for line in bad:
        print(f"  {line}")
    return not bad


def main():
    rules = [r for path in MG_FILES for r in tables(path, HEAD)]
    reasons = [r for path in MG_FILES for r in tables(path, REASON_HEAD)]
    y_mg = mg_types()
    y_docs = math_set(DOCS_FORMALIZATION, r"^Y_\{\\text\{Docs\}\} =")
    y_zero = set(re.findall(r"\\text\{([^}]*)\}", re.search(r"\$Y_0 = \\\{(.*?)\\\}\$", TREE.read_text(encoding="utf-8")).group(1)))
    results = [
        report("1. 列", check_columns(rules)),
        report("2. 理由", check_reasons(rules, reasons)),
        report("3. 型の制約", check_tree(rules, y_mg, y_docs, y_zero)),
        report("4. Q^∅", check_qempty(rules, y_mg)),
        report("5. LH", check_lh(rules)),
        report("6. 検査", check_coverage(rules)),
        report("7. 原文", check_units(rules)),
    ]
    by_check = {}
    for r in rules:
        by_check.setdefault(r["検査"], []).append(r["ID"])
    print(f"規則の数: {len(rules)}")
    for name, ids in sorted(by_check.items()):
        print(f"  {name}: {len(ids)}（{'、'.join(ids)}）")
    return 0 if all(results) else 1


if __name__ == "__main__":
    sys.exit(main())
