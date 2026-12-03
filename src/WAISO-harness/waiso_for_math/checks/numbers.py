"""数値の検査 math-uncertainty、math-recompute（checks.md「math-uncertainty」「math-recompute」）。

一部の値を計算できないとき、検査は、計算できない kind の行を、判定の値 z を情報不足にして返す（design.md
「判定の値を持つ行」）。1 個の検査の行を、kinds で複数の規則に分けるからである。
"""
import json
from decimal import Decimal
from pathlib import Path

from waiso_auth import thresholds
from waiso_auth.checks import MissingData, finding
from waiso_for_math import digits, runner

MAX_DIGITS = 2
# 1 個の演算の κ_op（checks.md の表。10967-1 の A.6、10967-2 の A.1、10967-3 の附属書 A）
KAPPA = {"add": 0.5, "sub": 0.5, "mul": 0.5, "div": 0.5, "hypot": 1, "exp": 0.75, "log": 0.75, "ln": 0.75,
         "sin": 0.75, "cos": 0.75, "power": 1, "tan": 1, "sinh": 1, "tanh": 1, "complex-mul": 5, "complex-div": 13,
         "complex-exp": 7, "complex-power": 15, "complex-sin": 11, "complex-tan": 14}
FORMATS = ("binary32", "binary64")


def row(check, file, message, where, kind, value, z=None):
    out = dict(finding(check, file, message, where, kind), value=str(value))
    return dict(out, z=z) if z else out


def uncertainty_rows(file, r, estimate, max_digits=MAX_DIGITS):
    """1 行の評価の、digits、rounding、combined の行。estimate は û_c の文字列（相関があるときは None）。"""
    w = r.get("U") or r["uc"]
    out = [row("math-uncertainty", file, f"{name} = {r[name]} の有効数字が {digits.sig(r[name])} 桁で、{max_digits} 桁を超える",
               r["id"], "digits", f"{r[name]}、{digits.sig(r[name])}")
           for name in ("uc", "U") if r.get(name) and digits.sig(r[name]) > max_digits]
    if digits.pos(r["y"]) != digits.pos(w):
        out.append(row("math-uncertainty", file, f"推定値 {r['y']} の最後の位が、{w} の位と違う", r["id"], "rounding",
                       f"{digits.pos(r['y'])}、{digits.pos(w)}"))
    if estimate is None:
        out.append(row("math-uncertainty", file, "相関のある入力の合成標準不確かさは計算しない", r["id"], "combined",
                       r["uc"], z="情報不足"))
    elif abs(digits.decimal(r["uc"]) - Decimal(estimate)) > digits.half_unit(r["uc"]):
        out.append(row("math-uncertainty", file, f"u_c = {r['uc']} が、式 (10) の値 {Decimal(estimate):.6g} と合わない",
                       r["id"], "combined", f"{r['uc']}、{estimate}"))
    return out


def check_uncertainty(file, params):
    rows = thresholds.header(Path(file)).get("uncertainty")
    if not rows:
        raise MissingData("不確かさの評価の YAML に、欄 uncertainty がない。")
    plain = [r for r in rows if not r.get("correlated")]
    estimates = dict(zip((r["id"] for r in plain), runner.run("uncertainty", stdin=plain)))
    max_digits = int(params.get("max_digits", MAX_DIGITS))
    return [f for r in rows for f in uncertainty_rows(file, r, estimates.get(r["id"]), max_digits)]


def computations(path):
    data = json.loads(Path(path).read_text(encoding="utf-8"))
    if not isinstance(data, dict) or "computations" not in data:
        raise MissingData("数値計算の記録に、キー computations がない。")
    return data["computations"]


def known(c, kappa=KAPPA):
    """許容幅を決められる行：型が binary32 か binary64 で、演算が κ_op の表にある。"""
    return c.get("datatype") in FORMATS and c.get("op") in kappa


def unknown_rows(file, rows, kappa=KAPPA):
    return [row("math-recompute", file, f"型 {c.get('datatype')} か演算 {c.get('op')} の許容幅を決められない", c["id"],
                "mismatch-op", c.get("value", ""), z="情報不足") for c in rows if not known(c, kappa)]


def op_rows(file, rows, truths, kappa=KAPPA):
    out = []
    for c, t in zip(rows, truths, strict=True):
        bound = Decimal(str(kappa[c["op"]])) * Decimal(t["u"]) + digits.half_unit(c["value"])
        if abs(digits.decimal(c["value"]) - Decimal(t["f"])) > bound:
            out.append(row("math-recompute", file, f"書いた値 {c['value']} と真の値 {Decimal(t['f']):.17g} の差が、許容幅 "
                           f"{bound:.3g} を超える", c["id"], "mismatch-op", f"{c['value']}、{t['f']}、{bound}"))
    return out


def composite_error(rows, truths):
    """v̂ = max (max(0, |v_c − f_c| − ρ_c) / |f_c|)。f_c = 0 の行は、|v_c| ≤ ρ_c を求め、超えたら値を無限大にする。"""
    worst = Decimal(0)
    for c, t in zip(rows, truths):
        f, v, rho = Decimal(t["f"]), digits.decimal(c["value"]), digits.half_unit(c["value"])
        if f == 0:
            worst = max(worst, Decimal("Infinity") if abs(v) > rho else Decimal(0))
        else:
            worst = max(worst, max(Decimal(0), abs(v - f) - rho) / abs(f))
    return worst


def composite_rows(file, records):
    """記録の op のない行の v̂ を 1 行で返す（WT-17 の Q^∅）。"""
    rows = [c for p in records for c in computations(p) if not c.get("op")]
    if not rows:
        raise MissingData("記録に、op のない行がない。")
    value = composite_error(rows, runner.run("recompute", stdin=rows))
    return [row("math-recompute", file, f"相対誤差の最大値 {value:.3e}", str(file), "mismatch-composite", value)]


def check_recompute(file, params):
    """records を持つとき（WT-17 の Q^∅）は、記録の op のない行の v̂ を 1 行で返す。ほかは 1 個の演算の行を判定する。"""
    if params.get("records"):
        return composite_rows(file, params["records"])
    rows = [c for c in computations(file) if c.get("op")]
    # 規則のパラメーターの kappa は、規則が受け持つ演算と κ_op である（WT-14 は四則、WT-15 は初等関数、WT-16 は複素数）。
    # kappa のない規則は、全ての演算を受け持ち、表 KAPPA にない演算を情報不足にする
    kappa = params.get("kappa")
    if kappa:
        rows = [c for c in rows if c["op"] in kappa]
    kappa = kappa or KAPPA
    ready = [c for c in rows if known(c, kappa)]
    # 許容幅を決められない行は、外部のスクリプトに渡さない（スクリプトは型の精度を知らない）
    return unknown_rows(file, rows, kappa) + (op_rows(file, ready, runner.run("recompute", stdin=ready), kappa) if ready else [])
