"""tokens-syntax：DTCG の Format Module 2025.10 と Color Module 2025.10 の規則（design/checks.md「tokens-syntax」）。"""
import json

from waiso_auth.checks import finding
from waiso_for_design import tokens

UNITS = {"dimension": ("px", "rem"), "duration": ("ms", "s")}


def row(file, kind, location, value, message):
    return dict(finding("tokens-syntax", file, message, location, kind), value=str(value))


def color_ok(value):
    return (isinstance(value, dict) and value.get("colorSpace") in tokens.COLOR_SPACES
            and isinstance(value.get("components"), list) and len(value["components"]) == 3
            and 0 <= float(value.get("alpha", 1)) <= 1)


def check(file, params):
    try:
        tree = tokens.load(file)
    except json.JSONDecodeError as e:
        return [row(file, "json", str(file), e.msg, "JSON として読めない")]
    rows = [row(file, "name", n, n, f"名前 {n} に使えない文字がある") for n in tree.bad_names]
    for name, token in tree.tokens.items():
        target = tree.target(token.value)
        if target is not None and tree.resolve(name) is None:
            rows.append(row(file, "reference", name, target, f"{name} の参照 {target} を解決できない"))
            continue
        kind = tree.type_of(name)
        if not kind:
            rows.append(row(file, "type-unresolved", name, "", f"{name} の型を決められない"))
        elif kind not in tokens.TYPES:
            rows.append(row(file, "type", name, kind, f"型 {kind} は DTCG の型にない"))
        elif target is None and kind == "color" and not color_ok(token.value):
            rows.append(row(file, "color", name, json.dumps(token.value, ensure_ascii=False), f"{name} の色の値が形式に反する"))
        elif target is None and kind in UNITS and isinstance(token.value, dict) and token.value.get("unit") not in UNITS[kind]:
            rows.append(row(file, "unit", name, token.value.get("unit"), f"{name} の単位 {token.value.get('unit')} は使えない"))
    return rows
