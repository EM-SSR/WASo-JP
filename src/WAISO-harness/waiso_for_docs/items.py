"""必須の項目 R(y) と、has_r(δ)、miss(δ)（docs/waiso-auth/documentation/formalization.md「必須の項目 R(y)」）。

MG の検査 mg-items も、このモジュールの miss を、MG の項目の表で使う。
"""
import re

from waiso_auth import artifact, thresholds
from waiso_auth.checks import MissingData
from waiso_for_docs import TYPES, blocks, prose

# 全ての型に求める項目 R_0 の types の値
ALL = None


def item(key, where, names=(), types=ALL, cond=None):
    return {"key": key, "where": where, "names": tuple(names) or (key,), "types": types, "cond": cond}


def uses_symbols(file):
    """記号と略語の項目を求める条件：地の文に大文字のラテン文字の 2 字以上の語があるか、数式のブロックがある。"""
    text = " ".join(b["text"] for b in prose.prose(file))
    return bool(re.search(r"\b[A-Z]{2,}\b", text)) or any(b["kind"] == "math" for b in blocks.blocks(file))


IDENTIFICATION = ("legal_owner", "identification_number", "revision_index", "date_of_issue", "language_code")
MANAGEMENT = ("responsible_department", "creator", "document_type", "document_status")
# 記録の型の欄（WD-16：記録した日、対象の識別番号と改訂の記号、ツールとその版、結果）
RECORD = ("recorded", "target", "tool", "tool_version", "result")

# 規則のパラメーターの項目の定義の cond の名前 → 項目を求める条件
CONDITIONS = {"abbreviation": uses_symbols}

# 元の規格の見出し（ユーザーの指示、2026-12-02）。ECSS-E-ST-40C Rev.1 の DRD（附属書 I、M、O、P）の見出しを、
# docs/sources/standards/process/ecss-2025-e-st-40c-rev1-software.txt から写した。成果物は、15289 の見出しか、この見出しを使える
# Scope、References、Notation for description、Glossary、Change history は、ISO/IEC/IEEE 15289:2019 の 7.2（Description の
# Generic content）の項目の名前である。SyRS overview と System scope は、ISO/IEC/IEEE 29148:2018 の 9.5 の見出しである
STANDARD_HEADINGS = {
    "scope": ("Introduction", "Scope", "SyRS overview", "System scope"),
    "references": ("Applicable and reference documents", "Reference documents", "References"),
    "symbols": ("Terms, definitions and abbreviated terms", "Notation for description", "Glossary"),
    "history": ("Change history",),
    "purpose": ("Introduction", "Management objectives and priorities", "Review objectives"),
    "activities": ("Verification activities", "Software development approach", "Review process",
                   "Software verification process overview"),
    "schedule": ("Master schedule", "Review schedule"),
    "method": ("Tools, techniques and methods", "Strategy to the software development", "Review process"),
    "responsibility": ("Responsibilities", "Organization", "Participants", "Staffing plan"),
    "resources": ("Resource summary", "Staffing plan", "Logistics"),
    "risks": ("Risk management", "Identification of risks and level of independence",
              "Identification of risks and level of independence."),
    "object": ("Introduction",),
    "results": ("Verification activities reporting and monitoring",),
    "conclusion": ("Conclusions and recommendations",),
}


def heading_item(key, names, types=ALL, cond=None):
    return item(key, "heading", [*names, *STANDARD_HEADINGS.get(key, ())], types, cond)


DEFAULTS = [
    item("title", "yaml"),
    *[item(k, "yaml") for k in IDENTIFICATION + MANAGEMENT],
    heading_item("scope", ["範囲"]),
    heading_item("references", ["参照するドキュメント"]),
    heading_item("symbols", ["記号と略語", "略語", "記号", "用語と定義"], cond=uses_symbols),
    heading_item("history", ["変更の履歴"]),
    *[heading_item(k, [n], {"計画"}) for k, n in (("purpose", "目的"), ("activities", "活動"), ("schedule", "日程"),
                                                ("method", "方法"), ("responsibility", "責任"), ("resources", "資源"),
                                                ("risks", "リスク"))],
    item("steps", "list", types={"手順"}),
    *[heading_item(k, [n], {"報告"}) for k, n in (("object", "対象"), ("results", "結果"), ("conclusion", "結論"))],
    *[item(k, "heading", [n], {"方針"}) for k, n in (("policy", "方針"), ("decisions", "適用する決定"))],
    *[item(k, "yaml", types={"記録"}) for k in RECORD],
]


def doc_type(file, types=TYPES):
    """y(δ)：type(δ) と型の集合の共通部分の要素。空なら None。2 個以上なら MissingData。"""
    found = artifact.types(file) & set(types)
    if len(found) > 1:
        raise MissingData(f"type に {'、'.join(sorted(found))} の 2 個以上の型がある。1 個のドキュメントの型は 1 個までである。")
    return next(iter(found), None)


def name(heading):
    """name(h)：見出しの文字列から、先頭の番号（1、2.3、A.1 など）を除いた文字列。"""
    return re.sub(r"^\s*([0-9A-Z]+(\.[0-9]+)*\.?)\s+", "", heading["text"]).strip()


def yaml_status(file, entry):
    return "present" if thresholds.header(file).get(entry["key"]) not in (None, "", [], {}) else "absent"


def list_status(file, entry):
    return "present" if any(b["kind"] == "list_item" and b["ordered"] for b in blocks.blocks(file)) else "absent"


def heading_status(file, entry):
    found = [h for h in blocks.headings(file) if name(h) in entry["names"]]
    if any(h["body"] for h in found):
        return "present"
    return "empty" if found else "absent"


# 項目の状態：present、empty（見出しはあるが内容がない）、absent
STATUS = {"yaml": yaml_status, "list": list_status, "heading": heading_status}
KIND = {("yaml", "absent"): "missing-field", ("list", "absent"): "missing-section",
        ("heading", "absent"): "missing-section", ("heading", "empty"): "empty-section"}


def required(file, entry, y, wanted):
    """項目 r を δ に求めるか：受け持つ項目で、型が合い、cond_r(δ) が真である。"""
    if entry["key"] not in wanted or (entry["types"] is not ALL and y not in entry["types"]):
        return False
    return not entry["cond"] or entry["cond"](file)


# 15289 の見出しの名前 → STANDARD_HEADINGS のキー。規則のパラメーターの items は、見出しを日本語の名前で指定する
JAPANESE_KEY = {n: e["key"] for e in DEFAULTS if e["where"] == "heading" and e["key"] in STANDARD_HEADINGS
                for n in e["names"] if n not in STANDARD_HEADINGS[e["key"]]}


def with_standard(names):
    """見出しの名前の列に、その名前に対応する元の規格の見出しを加えた列。"""
    extra = [h for n in names for h in STANDARD_HEADINGS.get(JAPANESE_KEY.get(n), ())]
    return tuple(dict.fromkeys([*names, *extra]))


def miss(file, params=None, table=DEFAULTS, types=TYPES):
    """(項目, kind) の列。kind は missing-field、missing-section、empty-section のどれかである。"""
    params = params or {}
    y = doc_type(file, types)
    # 規則のパラメーターの items の要素は、表のキーの文字列か、項目の定義（key、where、names、types）の辞書である
    given = params.get("items") or []
    table = list(table) + [item(e["key"], e["where"], e.get("names", ()), set(e["types"]) if e.get("types") else ALL,
                                CONDITIONS[e["cond"]] if e.get("cond") else None)
                           for e in given if isinstance(e, dict)]
    wanted = {e if isinstance(e, str) else e["key"] for e in given} or {e["key"] for e in table}
    names = params.get("names") or {}
    out = []
    for entry in (e for e in table if required(file, e, y, wanted)):
        entry = dict(entry, names=with_standard(names.get(entry["key"], entry["names"])))
        kind = KIND.get((entry["where"], STATUS[entry["where"]](file, entry)))
        if kind:
            out.append((entry, kind))
    return out
