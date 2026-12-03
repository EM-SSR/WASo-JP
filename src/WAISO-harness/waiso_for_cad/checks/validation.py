"""送り手が書いた検証用のプロパティー n_s と、実体から数え直した n_r を比べる検査（pmi、gvp-assembly）。

PMI の数は CAx-IF の PMI の推奨手順 4.1 の表 22、データムの参照の並びは表 24 の形で読む。
アセンブリーの子の数は、CAx-IF の GVP の推奨手順 4.6 の 7.1 節の形で読む。
"""
from waiso_auth.checks import MissingData, finding
from waiso_for_cad.checks import part21

DIM_LOCATION = {"DIMENSIONAL_LOCATION", "ANGULAR_LOCATION", "DIMENSIONAL_LOCATION_WITH_PATH",
                "DIRECTED_DIMENSIONAL_LOCATION"}
DIM_SIZE = {"DIMENSIONAL_SIZE", "ANGULAR_SIZE", "DIMENSIONAL_SIZE_WITH_PATH", "DIMENSIONAL_SIZE_WITH_DATUM_FEATURE"}
# GEOMETRIC_TOLERANCE_WITH_DATUM_REFERENCE の下位の型。単一の実体では、5 番目の属性が datum_system である
WITH_DATUM = {"ANGULARITY_TOLERANCE", "CIRCULAR_RUNOUT_TOLERANCE", "COAXIALITY_TOLERANCE", "CONCENTRICITY_TOLERANCE",
              "PARALLELISM_TOLERANCE", "PERPENDICULARITY_TOLERANCE", "SYMMETRY_TOLERANCE", "TOTAL_RUNOUT_TOLERANCE"}
TOLERANCE = WITH_DATUM | {"GEOMETRIC_TOLERANCE", "CYLINDRICITY_TOLERANCE", "FLATNESS_TOLERANCE",
                          "LINE_PROFILE_TOLERANCE", "POSITION_TOLERANCE", "ROUNDNESS_TOLERANCE",
                          "STRAIGHTNESS_TOLERANCE", "SURFACE_PROFILE_TOLERANCE"}


def _is_tolerance(parts):
    return any(t in TOLERANCE or t.startswith("GEOMETRIC_TOLERANCE_WITH_") for t in parts)


def _composite(parts):
    args = parts.get("GEOMETRIC_TOLERANCE_RELATIONSHIP")
    return bool(args) and args[0] == "composite"


# 表 22 の integer_representation_item の名前 → 実体を数える述語。number of datum features は 4.0.7 より前の名前である
COUNTS = {
    "number of dimensional locations": lambda p: bool(DIM_LOCATION & p.keys()),
    "number of dimensional sizes": lambda p: bool(DIM_SIZE & p.keys()),
    "number of geometric tolerances": _is_tolerance,
    "number of composite tolerances": _composite,
    "number of datums": lambda p: "DATUM" in p,
    "number of datum targets": lambda p: "PLACED_DATUM_TARGET_FEATURE" in p,
    "number of datum features": lambda p: "DATUM_FEATURE" in p,
}


def _datum_name(model, ref):
    parts = model[ref]
    if "DATUM" in parts:
        return parts["DATUM"][4]
    return _datum_name(model, parts["DATUM_REFERENCE_ELEMENT"][4])


def _compartment(model, ref):
    base = model[ref]["DATUM_REFERENCE_COMPARTMENT"][4]
    return "-".join(_datum_name(model, b) for b in base) if isinstance(base, list) else _datum_name(model, base)


def datum_references(model, tolerance):
    """表 24 の文字列。データムがなければ 'none' である。"""
    parts = model[tolerance]
    if "GEOMETRIC_TOLERANCE_WITH_DATUM_REFERENCE" in parts:
        systems = parts["GEOMETRIC_TOLERANCE_WITH_DATUM_REFERENCE"][0]
    elif WITH_DATUM & parts.keys():
        systems = next(iter(parts.values()))[4]
    else:
        return "none"
    names = []
    for system in systems:
        system_parts = model[system]
        if "DATUM_SYSTEM" in system_parts:
            names += [_compartment(model, c) for c in system_parts["DATUM_SYSTEM"][4]]
        else:
            names.append(_datum_name(model, system_parts["DATUM_REFERENCE"][1]))
    return ",".join(names) or "none"


def _refs(value):
    if isinstance(value, part21.Ref):
        yield value
    elif isinstance(value, (list, tuple)):
        for v in value:
            yield from _refs(v)


def owner(model, ref, depth=6):
    """実体から参照をたどり、最初に着く PRODUCT_DEFINITION_SHAPE（部品の形状）の番号。着かなければ None。"""
    seen, frontier = {ref}, [ref]
    for _ in range(depth):
        nxt = []
        for r in frontier:
            for target in _refs(list(model.get(r, {}).values())):
                if target in seen or target not in model:
                    continue
                if "PRODUCT_DEFINITION_SHAPE" in model[target]:
                    return target
                seen.add(target)
                nxt.append(target)
        frontier = nxt
    return None


def pmi(path, params):
    """表 22 の数は、プロパティーを付けた部品ごとに比べる。

    PMI の実体は、参照をたどって最初に着く PRODUCT_DEFINITION_SHAPE の部品に数える。
    プロパティーを付けた部品が 1 個のときは、ファイルの全ての実体をその部品に数える。
    """
    model = part21.entities(path)
    props = part21.properties(model, "pmi validation property")
    sent = {}
    for target, items in props:
        for name, v in items.items():
            if name in COUNTS:
                sent.setdefault(target, {})[name] = int(v)
    refs = [(target, items["datum references"]) for target, items in props if "datum references" in items]
    if not sent and not refs:
        raise MissingData("STEP のファイルに PMI の検証用のプロパティーがない。")
    single = next(iter(sent)) if len(sent) == 1 else None
    out = []
    for target, counts in sent.items():
        for name, n_s in counts.items():
            n_r = sum(1 for number, parts in model.items()
                      if COUNTS[name](parts) and (single is not None or owner(model, number) == target))
            if n_r != n_s:
                where = name if single is not None else f"#{target} {name}"
                out.append(finding("pmi", path, f"{where}：送り手 {n_s}、数え直した値 {n_r}", where, name))
    for target, s in refs:
        r = datum_references(model, target)
        if r != s:
            out.append(finding("pmi", path, f"#{target} の datum references：送り手 '{s}'、読み直した値 '{r}'",
                               f"#{target}", "datum references"))
    return out


def gvp_assembly(path, params):
    model = part21.entities(path)
    props = [(target, items["number of children"])
             for target, items in part21.properties(model, "assembly validation property") if "number of children" in items]
    if not props:
        raise MissingData("STEP のファイルにアセンブリーの検証用のプロパティーがない。")
    out = []
    for target, n_s in props:
        n_r = sum(1 for parts in model.values() if (a := parts.get("NEXT_ASSEMBLY_USAGE_OCCURRENCE")) and a[3] == target)
        if n_r != int(n_s):
            out.append(finding("gvp-assembly", path, f"#{target} の number of children：送り手 {int(n_s)}、数え直した値 {n_r}",
                               f"#{target}", "number of children"))
    return out
