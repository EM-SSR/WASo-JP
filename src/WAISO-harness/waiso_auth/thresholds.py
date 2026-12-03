"""成果物が書くしきい値の規則 Q^∅ の判定。式は docs/waiso-auth/formalization/review.md「成果物が書くしきい値」に従う。

規則のパラメーターに threshold: artifact を持つ規則では、しきい値 θ_q(δ) と結果 v_q(δ) を成果物の YAML のヘッダーが持つ。
検査は記録のファイルから v̂_q(δ) を計算するだけで、比べ方（compare、tolerance）と日付の条件はここで判定する。
"""
import datetime
import json
import operator
import re

import yaml

from waiso_auth.checks import MissingData

COMPARE = {"<=": operator.le, ">=": operator.ge}


def _instant(value):
    """(時刻, 時刻まで書いたか)。YAML は日付を date、日時を datetime で読む。引用符で囲むと文字列になる。"""
    if isinstance(value, datetime.datetime):
        t, timed = value, True
    elif isinstance(value, datetime.date):
        t, timed = datetime.datetime.combine(value, datetime.time()), False
    else:
        s = str(value).strip()
        t, timed = datetime.datetime.fromisoformat(s), len(s) > 10
    # 時差を持つ時刻は、手元の時刻に直して、時差を持たない時刻と比べられるようにする
    return (t.astimezone().replace(tzinfo=None) if t.tzinfo else t), timed


def before(written, evaluated):
    """しきい値を書いた時刻 written が、評価の時刻 evaluated より前か。

    同じ日で、どちらかが日付だけのときは、前後が決まらないので、前でない扱いにする。そのときは、時刻まで書く。
    """
    (w, w_timed), (e, e_timed) = _instant(written), _instant(evaluated)
    if w.date() == e.date() and not (w_timed and e_timed):
        return False
    return w < e


def applies(params):
    return params.get("threshold") == "artifact"


def header(file):
    """YAML のヘッダー。日付の欄は datetime.date になる。JSON のファイル（TPL など）では、最上位の値を返す。"""
    text = file.read_text(encoding="utf-8")
    if file.suffix.lower() == ".json":
        data = json.loads(text)
        return data if isinstance(data, dict) else {}
    m = re.match(r"^﻿?---\n(.*?)\n---", text, re.DOTALL)
    return (yaml.safe_load(m.group(1)) or {}) if m else {}


def entries(file, rule_id):
    """(thresholds.ID, results.ID, 記録のパスの列)。どれかが欠けると MissingData（lack_q(δ)）。"""
    head = header(file)
    theta = (head.get("thresholds") or {}).get(rule_id) or {}
    result = (head.get("results") or {}).get(rule_id) or {}
    # 記録のパスは、成果物のディレクトリーからの相対パスである
    records = [file.parent / p for p in result.get("records") or []]
    needed = (theta.get("value"), theta.get("written"), result.get("value"), result.get("evaluated"))
    if any(v is None for v in needed) or not records:
        raise MissingData(f"YAML のヘッダーに、{rule_id} の thresholds（value、written）か results（value、records、evaluated）がない。")
    if missing := [p.name for p in records if not p.is_file()]:
        raise MissingData(f"{rule_id} の記録のファイルがない：{'、'.join(missing)}")
    return theta, result, records


def judge(rule_id, file, params, check):
    """(違反か, 証拠の行)。check(file, params) は records から v̂ を計算し、value に v̂ を持つ行を 1 行返す。"""
    theta, result, records = entries(file, rule_id)
    rows = check(file, {**params, "records": records})
    if len(rows) != 1:
        raise MissingData(f"{rule_id} の検査は v̂ を 1 行で返す（{len(rows)} 行を返した）。")
    v_hat, v, bound = float(rows[0]["value"]), float(result["value"]), float(theta["value"])
    tolerance = float(params.get("tolerance", 0))
    late = not before(theta["written"], result["evaluated"])
    broken = abs(v - v_hat) > tolerance or not COMPARE[params["compare"]](v_hat, bound) or late
    message = (f"θ = {bound}（{theta['written']} に記入）、成果物の値 v = {v}、記録から計算した値 v̂ = {v_hat}、"
               f"許容幅 {tolerance}、評価の開始 {result['evaluated']}")
    return broken, dict(rows[0], value=str(v_hat), message=message)
