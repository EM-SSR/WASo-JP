"""Math の規則の表（docs/waiso/rules/math/）が、計画のフェーズ 5 の合格基準を満たすかを確認する。

合格基準は docs/waiso-auth/profiles/bootstrap-docs-management-math.md「規則の表の版 1」にある。
式は docs/waiso-auth/formalization/tree.md「プロファイルの祖先と型の制約」と、
docs/waiso-auth/formalization/review.md「成果物が書くしきい値」にある。
使い方は tools/check/README.md にある。
"""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
RULES_DIR = ROOT / "docs/waiso/rules/math"
RULES_README = ROOT / "docs/waiso/rules/README.md"
AUTH = ROOT / "docs/waiso-auth"
STANDARDS = ROOT / "src/WAISO-harness/data/standards.tsv"
# 原文のユニットの置き場所。購入した本文は md-ref に、無料の原文は .work に置く（translation-docs-management-math.md）。
UNIT_ROOTS = (ROOT / "docs/md-ref/WAISO-JP", ROOT / ".work/units/waiso")

RULE_HEAD = ["ID", "規格", "箇条", "水準", "範囲", "対象", "テスト", "規則", "パラメーター", "判定者", "分野", "重大", "件数"]
# 前の版の見出し「検査」の表も、同じ列として読む（docs/waiso/rules/README.md「表の形」）。
OLD_TEST_COLUMN = "検査"
# 値のないセル。前の版は「—」と書いた。
EMPTY = ("なし", "—", "")
REASON_HEAD = ["ID", "判定者の理由", "重大の理由", "件数の理由"]
DOMAIN = "Math"
# tree.md の anc(Math)。
ANCESTORS = ("SW", "Docs")
LEVELS = ("本文", "無料", "知識")
JUDGES = ("P", "L", "H", "LH")
# review.md の Q^∅ の式が許す対象の形式。
ARTIFACT_FORMATS = ("qmd", "markdown", "TPL の JSON")
# 基準ごとの表示。指摘がなければ合格である。
VERDICT = {False: "合格", True: "不合格"}
ANNEX = re.compile(r"^附属書 ([A-Z])$")
CORRIGENDUM = re.compile(r"^Cor\.(\d+) の (.+)$")
CLAUSE_RANGE = re.compile(r"^(.*?)(\d+)〜\1(\d+)$")
# 節の中の番号付きの点（Knuth 1989 の「§1 の 1」）。ユニットは、節の番号を ID に持つ。
SECTION_POINT = re.compile(r"^§(\d+) の \d+$")


# --- 表の読み込み ------------------------------------------------------------

def split_row(line):
    """表の 1 行をセルに分ける。"""
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def tables(path):
    """ファイルの全ての表を、見出しの行と本体の行の組の列で返す。"""
    found, head, body = [], None, []
    for line in path.read_text(encoding="utf-8").splitlines():
        if not line.startswith("|"):
            if head:
                found.append((head, body))
            head, body = None, []
            continue
        cells = split_row(line)
        if head is None:
            head = cells
        elif not set(line) <= set("|-: "):
            body.append(cells)
    if head:
        found.append((head, body))
    return found


def rows_with_head(path, head):
    """見出しが head の表の行を、列の名前の辞書の列で返す。"""
    return [dict(zip(head, cells)) for found, body in tables(path) if found == head for cells in body]


def first_column(path, head_start, limit=None):
    """見出しが head_start で始まる最初の表の、1 列目の値を「、」で分けて返す。limit は読む行の数である。"""
    for head, body in tables(path):
        if head[: len(head_start)] == head_start:
            return [name.strip() for cells in body[:limit] for name in cells[0].split("、")]
    return []


def rule_files():
    return sorted(p for p in RULES_DIR.glob("*.md") if p.name != "README.md")


def load_rules():
    old_head = [OLD_TEST_COLUMN if name == "テスト" else name for name in RULE_HEAD]
    rows = []
    for path in rule_files():
        rows += [{**row, "file": path.name} for row in rows_with_head(path, RULE_HEAD)]
        rows += [{**row, "テスト": row[OLD_TEST_COLUMN], "file": path.name} for row in rows_with_head(path, old_head)]
    return rows


def load_reasons():
    return {row["ID"]: row for path in rule_files() for row in rows_with_head(path, REASON_HEAD)}


# --- 型と検査の集合（tree.md） ------------------------------------------------

def type_tables():
    """分野ごとの型と形式。各分野の formalization.md の「型 $y \\in Y_d$」の表から読む。"""
    found = {}
    for path in sorted(AUTH.glob("*/formalization.md")):
        for head, body in tables(path):
            match = re.match(r"型 \$y \\in Y_\{\\text\{(\w+)\}\}\$", head[0])
            if match:
                found[match.group(1)] = {name.strip(): cells[1] for cells in body for name in cells[0].split("、")}
    found["Docs"] = {name: "qmd" for name in set_in(AUTH / "documentation/formalization.md", r"Y_\{\\text\{Docs\}\} = Y\^\{15289\} = ")}
    found["0"] = {name: "qmd" for name in set_in(AUTH / "formalization/tree.md", r"Y_0 = ")}
    return found


def set_in(path, prefix):
    """数式の「prefix \\{\\text{a},\\ \\text{b}\\}」の要素の名前を返す。"""
    match = re.search(prefix + r"\\\{(.*?)\\\}", path.read_text(encoding="utf-8"))
    if match is None:
        return []
    return re.findall(r"\\text\{([^}]*)\}", match.group(1))


def check_names():
    """K_0 と、Math とその祖先の K'_d。"""
    return {
        "0": first_column(RULES_README, ["テスト", "ファイル"], limit=1)
             or first_column(RULES_README, [OLD_TEST_COLUMN, "ファイル"], limit=1),
        "Math": first_column(AUTH / "math/formalization.md", ["検査", "入力"]),
        "SW": first_column(AUTH / "software/formalization.md", ["検査", "入力"]),
        "Docs": first_column(AUTH / "documentation/checks.md", ["検査", "入力から取り出す値"]),
    }


def targets(rule):
    return [name.strip() for name in rule["対象"].split("、") if name.strip()]


# --- 原文のユニット -------------------------------------------------------------

def unit_ids(clause):
    """箇条の列の値を、原文のユニットの ID の列にする。"""
    ids = []
    for token in (part.strip() for part in clause.split("、")):
        annex, corrigendum, span = ANNEX.match(token), CORRIGENDUM.match(token), CLAUSE_RANGE.match(token)
        point = SECTION_POINT.match(token)
        if point:
            ids.append(point.group(1))
        elif annex:
            ids.append("annex-" + annex.group(1).lower())
        elif corrigendum:
            ids.append(f"cor{corrigendum.group(1)}-{corrigendum.group(2)}")
        elif span:
            prefix, low, high = span.group(1), int(span.group(2)), int(span.group(3))
            ids.extend(f"{prefix}{number}" for number in range(low, high + 1))
        else:
            ids.append(token)
    return ids


def standard_dirs(standard):
    """規格の ID を英小文字とハイフンにした名前のディレクトリーを探す（bootstrap の フェーズ 1）。"""
    name = re.sub(r"[/ ]+", "-", standard.lower())
    return [path for root in UNIT_ROOTS for path in root.glob(f"**/{name}") if path.is_dir()]


def unit_exists(dirs, unit):
    """ユニットのファイルは {ID}.md、{ID}.en.md、{ID}-NN.en.md のどれかである。"""
    pattern = re.compile(re.escape(unit) + r"(-\d+)?(\.en)?\.md$")
    return any(pattern.fullmatch(path.name) for directory in dirs for path in directory.rglob("*.md"))


# --- 合格基準 -------------------------------------------------------------------

def standard_ids():
    lines = STANDARDS.read_text(encoding="utf-8").splitlines()[1:]
    return {line.split("\t")[0] for line in lines if line.strip()}


def missing_columns(rule, known):
    """基準 1：全ての q が (s, c, ℓ, η, d) を持つ。"""
    if rule["規格"] not in known:
        return f"規格 {rule['規格']} が standards.tsv にない"
    if rule["箇条"] in EMPTY:
        return "箇条がない"
    if rule["水準"] not in LEVELS:
        return f"水準 {rule['水準']}"
    if rule["判定者"] not in JUDGES:
        return f"判定者 {rule['判定者']}"
    if rule["分野"] != DOMAIN:
        return f"分野 {rule['分野']}"
    return None


def missing_reasons(rule, reasons):
    """基準 2：全ての q が、重大と件数の理由を持つ。LH の規則は判定者の理由も持つ。"""
    reason = reasons.get(rule["ID"])
    if reason is None:
        return "理由の表に行がない"
    needed = ["重大の理由", "件数の理由"]
    if rule["判定者"] == "LH":
        needed.append("判定者の理由")
    empty = [column for column in needed if reason.get(column, "") in EMPTY]
    if empty:
        return "理由がない：" + "、".join(empty)
    return None


def disjoint_types(types):
    """基準 3 の一つ目の式：d ≠ d' ⇒ Y_d ∩ Y_d' = ∅。"""
    errors, domains = [], sorted(types)
    for index, first in enumerate(domains):
        for second in domains[index + 1:]:
            common = set(types[first]) & set(types[second])
            if common:
                errors.append(f"Y_{first} と Y_{second} が型 {'、'.join(sorted(common))} を共有する")
    return errors


def outside_domain(rule, checks, types):
    """基準 3 の二つ目と三つ目の式。r(q) = S ⇒ check(q) ∈ dom(K_d)、y(q) ⊆ Y*_d。"""
    lineage = (DOMAIN,) + ANCESTORS
    allowed_checks = set(checks["0"]).union(*(checks[name] for name in lineage))
    if rule["範囲"] == "S" and rule["テスト"] not in allowed_checks:
        return f"テスト {rule['テスト']} が K_Math にない"
    allowed_types = set().union(*(types[name] for name in lineage))
    outside = [name for name in targets(rule) if name not in allowed_types]
    if outside:
        return "対象が Y*_Math にない：" + "、".join(outside)
    return None


def artifact_threshold(rule, types):
    """基準 4：threshold が artifact の規則は、η = P で、対象の形式が qmd、markdown、TPL の JSON である。"""
    if rule["パラメーター"] in EMPTY:
        return None
    theta = json.loads(rule["パラメーター"])
    if theta.get("threshold") != "artifact":
        return None
    if rule["判定者"] != "P":
        return "Q^∅ の規則の判定者が P でない"
    if theta.get("compare") not in ("<=", ">=") or not isinstance(theta.get("tolerance"), (int, float)):
        return "compare か tolerance がない"
    forms = {name: types[DOMAIN].get(name, "") for name in targets(rule)}
    wrong = [name for name, form in forms.items() if not form.startswith(ARTIFACT_FORMATS)]
    if wrong:
        return "Q^∅ の対象の形式が qmd、markdown、TPL の JSON でない：" + "、".join(wrong)
    return None


def strong_aesthetic(rule):
    """基準 5：LH の規則は r(q) ≠ S。"""
    if rule["判定者"] == "LH" and rule["範囲"] == "S":
        return "LH の規則の範囲が S"
    return None


def missing_units(rule):
    """基準 7：水準が本文か無料の規則の箇条を含む原文のユニットがある。"""
    if rule["水準"] == "知識":
        return None
    dirs = standard_dirs(rule["規格"])
    if not dirs:
        return f"規格 {rule['規格']} のユニットのディレクトリーがない"
    absent = [unit for unit in unit_ids(rule["箇条"]) if not unit_exists(dirs, unit)]
    if absent:
        return "原文のユニットがない：" + "、".join(absent)
    return None


def unused_checks(rules, checks):
    """基準 6：Math の各検査に、規則が 1 件以上ある。"""
    used = {rule["テスト"] for rule in rules}
    return [f"検査 {name} の規則がない" for name in checks[DOMAIN] if name not in used]


def evaluate():
    """基準ごとに、指摘の文の列を返す。"""
    rules, reasons = load_rules(), load_reasons()
    types, checks, known = type_tables(), check_names(), standard_ids()
    per_rule = {
        "1 規格、箇条、水準、判定者、分野": lambda rule: missing_columns(rule, known),
        "2 重大と件数の理由": lambda rule: missing_reasons(rule, reasons),
        "3 tree.md の三つの式": lambda rule: outside_domain(rule, checks, types),
        "4 review.md の Q^∅ の式": lambda rule: artifact_threshold(rule, types),
        "5 LH の規則の範囲": strong_aesthetic,
        "7 原文のユニット": missing_units,
    }
    results = {name: [f"{rule['file']} {rule['ID']}：{msg}" for rule in rules if (msg := test(rule))] for name, test in per_rule.items()}
    results["3 tree.md の三つの式"] = disjoint_types(types) + results["3 tree.md の三つの式"]
    results["6 検査ごとの規則"] = unused_checks(rules, checks)
    return rules, checks, dict(sorted(results.items()))


def summary(rules, checks):
    counts = {name: [rule["ID"] for rule in rules if rule["テスト"] == name] for name in checks[DOMAIN]}
    return {"rules": len(rules), "checks": counts}


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--json", action="store_true", help="結果を JSON で出す")
    args = parser.parse_args()
    rules, checks, results = evaluate()
    if args.json:
        print(json.dumps({"summary": summary(rules, checks), "results": results}, ensure_ascii=False, indent=2))
    else:
        print(f"規則：{len(rules)} 個")
        for name, ids in summary(rules, checks)["checks"].items():
            print(f"  {name}：{len(ids)} 個（{'、'.join(ids)}）")
        for name, errors in results.items():
            print(f"[{VERDICT[bool(errors)]}] {name}")
            for error in errors:
                print("  " + error)
    return int(any(results.values()))


if __name__ == "__main__":
    sys.exit(main())
