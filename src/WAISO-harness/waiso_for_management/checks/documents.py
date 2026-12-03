"""ドキュメントの検査 mg-risk-index、mg-items、mg-gate（checks.md「検査」）。

mg-items の項目は、規則のパラメーターに書く（WR-20〜WR-35）。yaml は YAML の欄の列、names はキー → 見出しの名前の列である。
PRG では、milestones の報告ごとの計画日の傾き β の符号と、書いた trend（遅延か前倒し）を比べる。
"""
import datetime
from pathlib import Path

from waiso_auth import thresholds
from waiso_auth.checks import MissingData
from waiso_for_docs import items
from waiso_for_management import TYPES
from waiso_for_management.checks.network import row

REFUSED = {"E4", "E5", "D5"}
# ISO/IEC/IEEE 24748-1 の表 1 の 5 個の決定の選択肢。強いルールの禁止の語を含まない分野の標準の用語で書く
DECISIONS = {"次の段階を開始する", "この段階を続ける", "ほかの段階に移るか再実施する", "作業を停止して待つ", "完了する"}
PROGRESS = "日程の進捗の報告"


def check_risk_index(file, params):
    risks = thresholds.header(Path(file)).get("risks")
    if risks is None:
        raise MissingData("リスク評価の報告の YAML に、欄 risks がない。")
    refused = set(params.get("unacceptable") or REFUSED)
    return [row("mg-risk-index", file, f"受け入れたリスク {r['id']} の指標 {index} は、受け入れない指標である", str(r["id"]),
                "risk", index)
            for r in risks if r.get("accepted") and (index := f"{r['likelihood']}{r['severity']}") in refused]


def table(params):
    entries = [items.item(k, "yaml") for k in params.get("yaml") or []]
    return entries + [items.item(k, "heading", names) for k, names in (params.get("names") or {}).items()]


def days(value):
    return (value if isinstance(value, datetime.date) else datetime.date.fromisoformat(str(value))).toordinal()


def slope(points):
    """最小二乗の傾き β：x は報告日、y は計画日（どちらも日の通し番号）。"""
    xs, ys = [days(x) for x, _ in points], [days(y) for _, y in points]
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    sxx = sum((x - mx) ** 2 for x in xs)
    return sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sxx if sxx else 0.0


def trends(file):
    out = []
    for m in thresholds.header(Path(file)).get("milestones") or []:
        reports = m.get("reports") or []
        if len(reports) < 2:
            continue
        beta = slope(reports)
        expected = "遅延" if beta > 0 else "前倒し" if beta < 0 else None
        if expected and m.get("trend") != expected:
            out.append(row("mg-items", file, f"マイルストーン {m['id']} の傾き β = {beta:.3f} は {expected} を表すが、"
                           f"trend は「{m.get('trend')}」である", str(m["id"]), "trend", f"{beta:.6f}"))
    return out


def check_items(file, params):
    out = [dict(row("mg-items", file, f"項目「{'、'.join(e['names'])}」がない", str(file), kind), value=e["key"])
           for e, kind in items.miss(file, {}, table(params), TYPES)]
    # 傾きの指摘は、欄 milestones を項目に持つ規則（WR-29）だけが受け持つ。ほかの規則の所見に、同じ指摘を重ねない
    if items.doc_type(file, TYPES) == PROGRESS and "milestones" in (params.get("yaml") or []):
        out += trends(file)
    return out


def check_gate(file, params):
    head = thresholds.header(Path(file))
    out = [row("mg-gate", file, f"重大な RID {r['id']} が閉じていない", str(r["id"]), "open-rid", r["id"])
           for r in head.get("rids") or [] if r.get("severity") == "重大" and r.get("state") != "閉"]
    if head.get("decision") not in DECISIONS:
        out.append(row("mg-gate", file, f"決定「{head.get('decision')}」が、5 個の選択肢のどれでもない", str(file),
                       "no-decision"))
    return out
