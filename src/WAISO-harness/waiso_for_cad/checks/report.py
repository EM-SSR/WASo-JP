"""解析の報告書（qmd）の検査 report-*。式は docs/waiso-auth/cad/formalization.md「解析の報告書」に従う。

報告書の数値は、YAML のヘッダーの欄に持つ。欄の形は waiso_for_cad/checks/README.md にある。
YAML は BaseLoader で読み、値を文字列のまま持つ。rd(x, x') が、報告書に書いた小数の桁を使うからである。
"""
import math
import re
from pathlib import Path

import yaml

from waiso_auth.checks import MissingData, finding

# cae-standards「FDA 2016 と NASA-STD-7009B の記録の項目」の 16 項目。キーは報告書の records の欄の名前である。
RECORDS = ("qoi", "geometry", "assumptions", "equations", "materials", "boundary_conditions", "units", "mesh",
           "solver", "messages", "code_verification", "validation", "uncertainty", "sensitivity", "limitations",
           "review")


def header(path):
    m = re.match(r"^\ufeff?---\n(.*?)\n---", Path(path).read_text(encoding="utf-8"), re.DOTALL)
    if not m:
        raise MissingData("YAML のヘッダーがない。")
    return yaml.load(m.group(1), Loader=yaml.BaseLoader) or {}


def section(path, name):
    head = header(path)
    if name not in head:
        raise MissingData(f"報告書に {name} の欄がない。")
    return head[name]


def round_like(x, reported):
    """計算した値 x を、報告書の値の文字列 reported と同じ小数の桁で丸める。"""
    digits = len(reported.split(".")[1]) if "." in reported else 0
    return round(x, digits)


def differs(x, reported):
    return round_like(x, reported) != float(reported)


def record(path, params):
    records = section(path, "records")
    return [finding("report-record", path, f"記録の項目 {k} の欄がない。", k, "missing")
            for k in params.get("items", RECORDS) if not str(records.get(k, "")).strip()]


def gci_values(r21, r32, phi1, phi2, phi3):
    """Celik ら（2008）の 3 個の格子の式。p は固定点の反復で解く。ε が 0 のとき、式は値を持たない。"""
    e21, e32 = phi2 - phi1, phi3 - phi2
    if e21 == 0 or e32 == 0:
        raise MissingData("ε21 か ε32 が 0 なので、GCI の式は値を持たない。")
    s = math.copysign(1, e32 / e21)
    p = abs(math.log(abs(e32 / e21))) / math.log(r21)
    for _ in range(200):
        q = math.log((r21 ** p - s) / (r32 ** p - s))
        p_next = abs(math.log(abs(e32 / e21)) + q) / math.log(r21)
        if abs(p_next - p) < 1e-12:
            break
        p = p_next
    ea = abs((phi1 - phi2) / phi1)
    return {"p": p, "phi_ext": (r21 ** p * phi1 - phi2) / (r21 ** p - 1), "ea": ea, "gci": 1.25 * ea / (r21 ** p - 1)}


def gci(path, params):
    g = section(path, "gci")
    phi = [float(v) for v in g["phi"]]
    got = gci_values(float(g["r21"]), float(g["r32"]), *phi)
    out = [finding("report-gci", path, f"{k} を計算し直すと {got[k]:.6g} で、報告書の値 {g[k]} と違う。", k, "recompute")
           for k in ("p", "gci") if k in g and differs(got[k], g[k])]
    if min(float(g["r21"]), float(g["r32"])) <= params.get("min_ratio", 1.3):
        out.append(finding("report-gci", path, "格子の細分の比が 1.3 以下である。", "r21、r32", "ratio"))
    r0, rend = (float(v) for v in g["residuals"])
    if math.log10(r0 / rend) < params.get("min_residual_drop", 3):
        out.append(finding("report-gci", path, "残差が 3 桁下がっていない。", "residuals", "residual"))
    return out


def vv20(path, params):
    """V&V 20 の比較の誤差と妥当性確認の不確かさ（NIST IR 8298 の式）。"""
    v = section(path, "vv20")
    f = {k: float(v[k]) for k in ("S", "D", "gci", "k_h", "u_it", "u_ro", "u_input", "u_D", "k_cov")}
    u_num = f["gci"] / f["k_h"] + f["u_it"] + f["u_ro"]
    u_val = math.sqrt(u_num ** 2 + f["u_input"] ** 2 + f["u_D"] ** 2)
    e = f["S"] - f["D"]
    got = {"E": e, "u_val": u_val, "delta_model_lo": e - f["k_cov"] * u_val, "delta_model_hi": e + f["k_cov"] * u_val}
    reported = {"E": v["E"], "u_val": v["u_val"], "delta_model_lo": v["delta_model"][0], "delta_model_hi": v["delta_model"][1]}
    out = [finding("report-vv20", path, f"{k} を計算し直すと {got[k]:.6g} で、報告書の値 {reported[k]} と違う。", k, "recompute")
           for k in got if differs(got[k], reported[k])]
    if not 2 <= f["k_cov"] <= 3:
        out.append(finding("report-vv20", path, f"包含係数 k_cov = {v['k_cov']} が [2, 3] の外にある。", "k_cov", "coverage"))
    return out


def input_range(path, params):
    return [finding("report-range", path, f"入力 {i['name']} = {i['value']} が範囲 {i['range']} の外にあり、警告の欄がない。",
                    i["name"], "range")
            for i in section(path, "inputs")
            if not float(i["range"][0]) <= float(i["value"]) <= float(i["range"][1]) and not i.get("warning")]


def units(path, params):
    head = header(path)
    rows = [*head.get("inputs", []), *head.get("quantities", [])]
    return [finding("report-units", path, f"数値の欄 {r.get('name', '?')} に単位の欄がない。", r.get("name"), "unit")
            for r in rows if not str(r.get("unit", "")).strip()]
