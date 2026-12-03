"""Docs の規則の表の版 1 について、計画のフェーズ 5 の合格基準のうち 7 個を確認する。

計画は docs/waiso-auth/profiles/bootstrap-docs-management-math.md である。リポジトリーのルートで
次を実行する。

    python tools/check/rules_docs.py

確認する項目は、次の 7 個である。一つでも成り立たなければ、終了コード 1 を返す。

1. 全ての規則が、規格、箇条、水準、判定者、分野を持つ
2. 全ての規則が、重大と件数の理由を持つ
3. 全ての行が、tree.md「プロファイルの祖先と型の制約」の三つの式を満たす
4. threshold が artifact の規則が、review.md の Q^∅ の式を満たす
5. 判定者が LH の規則の範囲が S でない
6. documentation/checks.md の 10 個の検査の各々に、規則が 1 件以上ある
7. 水準が本文か無料の規則の箇条について、その箇条を含む原文のユニットがある
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
# ユニットの先頭のコメントの形は tools/segment/、規則の表の読み方は管理システムのものを使う
sys.path.insert(0, str(ROOT / "tools/segment"))
sys.path.insert(0, str(ROOT / "src/WAISO-harness"))
from md_ref_units import HEAD, MD_REF  # noqa: E402
from waiso import rules as rule_tables  # noqa: E402

FIELD = "Docs"
ID_PREFIX = "WI-"
# Y_Docs。documentation/formalization.md「形式と型」の 15289 の 7 個の型と、記録の型
TYPES = ["記述", "計画", "方針", "手順", "報告", "要求", "仕様", "記録"]
# 全ての分野で共有する型 Y_0（tree.md）
SHARED_TYPES = {"ドキュメント", "要求仕様"}
# K'_Docs。documentation/checks.md「検査の一覧」
CHECKS = ["docs-items", "docs-status", "docs-placeholder", "docs-numbering", "docs-sentence",
          "docs-paragraph", "docs-link", "docs-terms", "docs-language", "docs-readability"]
# K_0。waiso_auth の検査（docs/waiso/rules/README.md の検査の一覧）
SHARED_CHECKS = {"titleblock", "doctype", "requirement"}
# Fmt_Docs。Q^∅ の規則の型の形式は、この集合に入る（review.md）
FORMATS = {"qmd", "markdown"}
JUDGES = {"P", "L", "H", "LH"}
REASONS = "## 判定者、重大、件数の理由"
UNITS = ROOT / ".work/units/waiso/units.jsonl"


def report(name, bad):
    for line in bad[:20]:
        print(f"    {line}")
    print(f"  {name}: {'成り立つ' if not bad else f'成り立たない（{len(bad)} 件）'}")
    return not bad


def targets(row):
    """対象の列の型の集合 y(q)。"""
    return {t.strip() for t in row["対象"].split("、") if t.strip()}


def columns_present(rows):
    """項目 1。"""
    bad = []
    for r in rows:
        empty = [c for c in ("規格", "箇条", "水準", "判定者", "分野") if r.get(c, "") in ("", "—")]
        bad += [f"{r['ID']}: {c} がない" for c in empty]
        if r["水準"] not in rule_tables.LEVELS:
            bad.append(f"{r['ID']}: 水準の値 {r['水準']}")
        if r["判定者"] not in JUDGES:
            bad.append(f"{r['ID']}: 判定者の値 {r['判定者']}")
        if r["分野"] != FIELD:
            bad.append(f"{r['ID']}: 分野の値 {r['分野']}")
    return report("1. 全ての規則が、規格、箇条、水準、判定者、分野を持つ", bad)


def reason_rows(paths):
    """各ファイルの「判定者、重大、件数の理由」の表の行を、ID から (重大の理由, 件数の理由) への辞書にする。"""
    out = {}
    for p in paths:
        section = p.read_text(encoding="utf-8").split(REASONS, 1)
        if len(section) < 2:
            continue
        for line in section[1].split("\n## ", 1)[0].splitlines():
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) == 4 and cells[0].startswith(ID_PREFIX):
                out[cells[0]] = (cells[2], cells[3])
    return out


def reasons_present(rows, paths):
    """項目 2。理由の欄が空か「—」なら、理由がないと数える。"""
    have = reason_rows(paths)
    bad = []
    for r in rows:
        maj, count = have.get(r["ID"], ("", ""))
        bad += [f"{r['ID']}: {name}の理由がない" for name, text in (("重大", maj), ("件数", count))
                if text in ("", "—")]
    return report("2. 全ての規則が、重大と件数の理由を持つ", bad)


def tree_formulas(rows, others):
    """項目 3。型が互いに素、S の規則の検査が K_Docs にある、y(q) が Y*_Docs に入る。"""
    other_types = SHARED_TYPES | {t for r in others if r["分野"] != FIELD for t in targets(r)}
    bad = [f"Y_Docs と、ほかの分野の型が重なる: {t}" for t in sorted(set(TYPES) & other_types)]
    for r in rows:
        if r["範囲"] == "S" and r["検査"] not in set(CHECKS) | SHARED_CHECKS:
            bad.append(f"{r['ID']}: 検査 {r['検査']} が K_Docs にない")
        bad += [f"{r['ID']}: 型 {t} が Y*_Docs にない" for t in sorted(targets(r) - set(TYPES))]
    return report("3. tree.md の三つの式を満たす", bad)


def parameters(row):
    # 値がないセルは「なし」と書く（docs/waiso/rules/README.md「表の形」）。前の版の「—」も読む
    if row["パラメーター"] in ("", "—", "なし"):
        return {}
    return json.loads(row["パラメーター"])


def artifact_thresholds(rows):
    """項目 4。Docs の型の形式は全て qmd か markdown なので、型が Y_Docs に入れば形式の条件を満たす。"""
    bad, n = [], 0
    for r in rows:
        if parameters(r).get("threshold") != "artifact":
            continue
        n += 1
        if r["判定者"] != "P":
            bad.append(f"{r['ID']}: 判定者が P でない")
        bad += [f"{r['ID']}: 型 {t} の形式が {sorted(FORMATS)} の外" for t in sorted(targets(r) - set(TYPES))]
    print(f"  threshold が artifact の規則: {n} 個")
    return report("4. threshold が artifact の規則が Q^∅ の式を満たす", bad)


def aesthetic_scope(rows):
    """項目 5。"""
    bad = [f"{r['ID']}: 範囲が S" for r in rows if r["判定者"] == "LH" and r["範囲"] == "S"]
    return report("5. 判定者が LH の規則の範囲が S でない", bad)


def checks_covered(rows):
    """項目 6。"""
    for name in CHECKS:
        ids = [r["ID"] for r in rows if r["検査"] == name]
        print(f"    {name}: {len(ids)} 件（{'、'.join(ids)}）")
    bad = [f"検査 {name} の規則がない" for name in CHECKS if not any(r["検査"] == name for r in rows)]
    return report("6. 10 個の検査の各々に、規則が 1 件以上ある", bad)


def known_units():
    """units.jsonl と、docs/md-ref/WAISO-JP/ の購入した本文のユニットの (規格, ユニットの ID) の集合。"""
    have = set()
    with open(UNITS, encoding="utf-8") as f:
        for line in f:
            u = json.loads(line)
            have.add((u["standard"], u["id"].split("#")[0]))
    for p in MD_REF.rglob("*.en.md"):
        m = re.match(re.escape(HEAD) + r"(\S+) \| standard: (.+?) \| kind:", p.read_text(encoding="utf-8"))
        if m:
            have.add((m.group(2), m.group(1).split("#")[0]))
    return have


def unit_id(standard, clause):
    """箇条の番号から、その箇条のユニットの ID を作る。分け方は docs-management-math-standards.md による。"""
    if standard == "ASD-STE100":
        return f"rule-{clause}"
    if standard == "Diátaxis":
        return clause.lower().replace(" ", "-")
    return clause.split(" ")[0]


def units_present(rows):
    """項目 7。"""
    have, bad, n = known_units(), [], 0
    for r in rows:
        if r["水準"] not in ("本文", "無料"):
            continue
        for clause in (c.strip() for c in r["箇条"].split("、")):
            n += 1
            uid = unit_id(r["規格"], clause)
            if (r["規格"], uid) not in have:
                bad.append(f"{r['ID']}: {r['規格']} の箇条 {clause} のユニット {uid} がない")
    print(f"  水準が本文か無料の規則の箇条: {n} 個")
    return report("7. 水準が本文か無料の規則の箇条に、原文のユニットがある", bad)


def main():
    all_rows = rule_tables.rows()
    rows = [r for r in all_rows if r["ID"].startswith(ID_PREFIX)]
    paths = sorted({rule_tables.RULES_DIR / r["file"] for r in rows})
    print(f"Docs の規則: {len(rows)} 個（{len(paths)} 個のファイル）")
    results = [columns_present(rows), reasons_present(rows, paths), tree_formulas(rows, all_rows),
               artifact_thresholds(rows), aesthetic_scope(rows), checks_covered(rows), units_present(rows)]
    sys.exit(0 if all(results) else 1)


if __name__ == "__main__":
    main()
