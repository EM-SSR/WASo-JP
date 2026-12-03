"""2D 図面の検査 drawing-ap242 と drawing-dxf（docs/waiso-auth/cad/drawing.md）。

params の psi が "286" なら ψ_286（公差クラスが params の classes の表にない）、"2D=3D" なら ψ_2D=3D を判定する。
"""
import json
import re
import subprocess
from collections import Counter
from pathlib import Path

import yaml

from waiso_auth.checks import MissingData, finding
from waiso_for_cad.checks import part21, validation

EZDXF = ["uv", "run", "--no-project", "--python", "3.12", "--with", "ezdxf==1.4.2", "python"]
DXF_JOB = Path(__file__).resolve().parents[1] / "jobs" / "dxf_annotations.py"
# ISO 286 の基礎となる寸法許容差の記号（穴は大文字、軸は小文字）と、IT の等級。基準寸法の数の後か、はめあいの / の後に
# あるものだけを取る。ねじの M6 や半径の R5 は、記号と等級の形が公差クラスと同じである
CLASS = re.compile(r"(?:(?<=\d)|(?<=\d )|(?<=/))(ZA|ZB|ZC|CD|EF|FG|JS|[A-HJ-NPR-Z]|za|zb|zc|cd|ef|fg|js|[a-hj-npr-z])(01|0|1[0-8]|[1-9])(?![0-9])")

DIMENSION = validation.DIM_LOCATION | validation.DIM_SIZE
ANGULAR = {"ANGULAR_SIZE", "ANGULAR_LOCATION"}
# CAx-IF の PMI の推奨手順 4.1 の表 18 の名前 → その表示が結び付いてよい意味の PMI の型
TABLE_18 = {
    "angularity": {"ANGULARITY_TOLERANCE"}, "circular runout": {"CIRCULAR_RUNOUT_TOLERANCE"},
    "circularity": {"ROUNDNESS_TOLERANCE"}, "roundness": {"ROUNDNESS_TOLERANCE"},
    "coaxiality": {"COAXIALITY_TOLERANCE"}, "concentricity": {"CONCENTRICITY_TOLERANCE"},
    "cylindricity": {"CYLINDRICITY_TOLERANCE"}, "flatness": {"FLATNESS_TOLERANCE"},
    "parallelism": {"PARALLELISM_TOLERANCE"}, "perpendicularity": {"PERPENDICULARITY_TOLERANCE"},
    "position": {"POSITION_TOLERANCE"}, "profile of line": {"LINE_PROFILE_TOLERANCE"},
    "profile of surface": {"SURFACE_PROFILE_TOLERANCE"}, "straightness": {"STRAIGHTNESS_TOLERANCE"},
    "symmetry": {"SYMMETRY_TOLERANCE"}, "total runout": {"TOTAL_RUNOUT_TOLERANCE"},
    "general tolerance": validation.TOLERANCE,
    "linear dimension": DIMENSION - ANGULAR, "radial dimension": DIMENSION - ANGULAR,
    "diameter dimension": DIMENSION - ANGULAR, "angular dimension": ANGULAR,
    "ordinate dimension": DIMENSION - ANGULAR, "curve dimension": DIMENSION - ANGULAR, "general dimension": DIMENSION,
    "datum": {"DATUM_FEATURE", "DATUM"}, "datum target": {"PLACED_DATUM_TARGET_FEATURE", "DATUM_TARGET"},
}


def _semantic(parts):
    return bool(DIMENSION & parts.keys() or "DATUM_FEATURE" in parts or "PLACED_DATUM_TARGET_FEATURE" in parts
                or validation._is_tolerance(parts))


def _types(parts):
    """意味の PMI の型の集合。GEOMETRIC_TOLERANCE_WITH_* だけの実体は GEOMETRIC_TOLERANCE とみなす。"""
    return set(parts) | ({"GEOMETRIC_TOLERANCE"} if validation._is_tolerance(parts) else set())


def _name(parts):
    return (parts.get("REPRESENTATION_ITEM") or next(iter(parts.values())))[0]


def _table_names(model, callout):
    """表示の注記の、表 18 の名前の集合。名前は注記の集合（tessellated_geometric_set など）の name である。"""
    names = set()
    for occurrence in model[callout]["DRAUGHTING_CALLOUT"][1]:
        args = next(iter(model[occurrence].values()))
        names.add(_name(model[args[2]]).lower())
    return names & TABLE_18.keys()


def _unicode(model):
    return {target: items["equivalent unicode string"]
            for target, items in part21.properties(model, "pmi validation property") if "equivalent unicode string" in items}


def _value(model, rep):
    """寸法の表現の 'nominal value' の値。同じ表現の 'upper limit' と 'lower limit' の要素は使わない。"""
    for item in next(iter(model[rep].values()))[1]:
        parts = model[item]
        if "MEASURE_WITH_UNIT" in parts and _name(parts) == "nominal value":
            return parts["MEASURE_WITH_UNIT"][0][1][0]
    return None


def semantic_annotations(model):
    """意味の PMI の注記：寸法の値の多重集合と、公差クラスの多重集合。"""
    values = Counter()
    for parts in model.values():
        args = parts.get("DIMENSIONAL_CHARACTERISTIC_REPRESENTATION")
        if args and (v := _value(model, args[1])) is not None:
            values[round(v, 4)] += 1
    classes = Counter(f"{a[0]}{a[2]}" for parts in model.values() if (a := parts.get("LIMITS_AND_FITS")))
    return values, classes


def ap242_mismatches(model):
    """表示と意味の結び付き、表 18 の型、等価な Unicode 文字列を比べ、(kind, 場所, 説明) を返す。"""
    semantic = {n for n, parts in model.items() if _semantic(parts)}
    callouts = {n for n, parts in model.items() if "DRAUGHTING_CALLOUT" in parts}
    links = {(a[2], a[4]) for parts in model.values() if (a := parts.get("DRAUGHTING_MODEL_ITEM_ASSOCIATION"))
             if a[2] in semantic and a[4] in callouts}
    strings, out = _unicode(model), []
    for n in sorted(semantic - {s for s, _ in links}):
        out.append(("表示がない", f"#{n}", f"意味の PMI #{n}（{', '.join(sorted(model[n]))}）に、結び付いた表示がない"))
    for c in sorted(callouts - {c for _, c in links}):
        if _table_names(model, c):
            out.append(("意味がない", f"#{c}", f"表示 #{c}（{', '.join(sorted(_table_names(model, c)))}）に、結び付いた意味の PMI がない"))
    for s, c in sorted(links):
        names = _table_names(model, c)
        if names and not any(TABLE_18[n] & _types(model[s]) for n in names):
            out.append(("型", f"#{c}", f"表示 #{c} の型 {sorted(names)} が、意味の PMI #{s} の型 {sorted(model[s])} と合わない"))
        if s in strings and c in strings and strings[s] != strings[c]:
            out.append(("文字列", f"#{c}", f"等価な Unicode 文字列が違う：意味 '{strings[s]}'、表示 '{strings[c]}'"))
    return out


def _classes(params, found, path, check):
    if "classes" not in params:
        raise MissingData("規則のパラメーターに、ISO 286-2 の公差クラスの表 classes がない。")
    return [finding(check, path, f"公差クラス {c} は、ISO 286-2 の表にない", c, "公差クラス")
            for c in sorted(set(found) - set(params["classes"]))]


def drawing_ap242(path, params):
    model = part21.entities(path)
    if params.get("psi") == "286":
        _, classes = semantic_annotations(model)
        strings = " ".join(_unicode(model).values())
        return _classes(params, list(classes) + ["".join(m) for m in CLASS.findall(strings)], path, "drawing-ap242")
    return [finding("drawing-ap242", path, message, place, kind) for kind, place, message in ap242_mismatches(model)]


def dxf_annotations(path):
    """ezdxf で DXF を読み、寸法の値の列と、文字列の列を返す。"""
    proc = subprocess.run([*EZDXF, str(DXF_JOB), str(path)], capture_output=True, text=True, encoding="utf-8",
                          errors="replace", check=False)
    if proc.returncode != 0:
        raise RuntimeError(proc.stderr.strip().splitlines()[-1] if proc.stderr.strip() else "ezdxf が失敗した")
    return json.loads(proc.stdout)


def paired_step(path):
    """DXF の相手の STEP。DXF と同じディレクトリーかその親の qmd の YAML の drawings の欄で指す（決定 32）。"""
    path = Path(path).resolve()
    for folder in (path.parent, path.parent.parent):
        for qmd in sorted(folder.glob("*.qmd")):
            text = qmd.read_text(encoding="utf-8")
            if not text.startswith("---"):
                continue
            head = yaml.load(text.split("---", 2)[1], Loader=yaml.BaseLoader) or {}
            for pair in head.get("drawings") or []:
                if (qmd.parent / pair.get("dxf", "")).resolve() == path:
                    return qmd.parent / pair["step"]
    raise MissingData("DXF の相手の STEP を指す qmd の YAML の欄 drawings がない。")


def drawing_dxf(path, params):
    ann = dxf_annotations(path)
    found = [m for s in ann["strings"] for m in ("".join(g) for g in CLASS.findall(s))]
    if params.get("psi") == "286":
        return _classes(params, found, path, "drawing-dxf")
    values, classes = semantic_annotations(part21.entities(paired_step(path)))
    drawn = Counter(round(v, 4) for v in ann["values"])
    out = [finding("drawing-dxf", path, f"寸法の値 {v:g}：図面 {drawn[v]} 個、3D {values[v]} 個", f"{v:g}", "寸法")
           for v in sorted(set(drawn) | set(values)) if drawn[v] != values[v]]
    found = Counter(found)
    out += [finding("drawing-dxf", path, f"公差クラス {c}：図面 {found[c]} 個、3D {classes[c]} 個", c, "公差クラス")
            for c in sorted(set(found) | set(classes)) if found[c] != classes[c]]
    return out
