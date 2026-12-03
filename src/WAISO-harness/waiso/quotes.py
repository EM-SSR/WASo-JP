"""規則の表の「規則」の列が、規格の原文の文をそのまま引用しているかを判定する。

水準が本文か無料の規則 q では、規則の文 t(q) を空白で正規化した文字列が、規格 s(q) の原文のユニットの
いずれかの正規化した文字列に部分文字列として含まれることを求める。

    quoted(q) ⇔ ℓ(q) = 知識 ∨ ∃u ∈ U(s(q)) : norm(t(q)) ⊑ norm(text(u))

原文のユニットは、.work/units/waiso/units.jsonl（切り分けの結果）と、docs/md-ref/WAISO-JP/ の下の
購入した本文のユニット（{群}/{規格}/{ID}.en.md）である。水準が知識の規則は、原文を入手していないので判定しない。

水準が本文か無料の規則の文は、規定の表現（docs/md-ref/WAISO-JP/forms.md の要求、推奨、許容、可能の形）を含む。
目次の見出しだけの文は要求の文でないので、その規則の水準は知識にする（ユーザーの決定、2026-11-30）。
"""
import json
import re
from functools import cache
from pathlib import Path

from waiso import REPO, rules

UNITS = REPO / ".work" / "units" / "waiso" / "units.jsonl"
MD_REF = REPO / "docs" / "md-ref" / "WAISO-JP"
QUOTE_MARKS = "「」『』“”\"'"
TRANSLATION = "<br>訳："
# 規定の表現（forms.md の版 2 と版 3 の案の形）。大文字の形は、RFC 2119 を引く資料の形である
# ISO/IEC 専門業務用指針 第 2 部の表 3 の「has to」と表 4 の「ought to」、能動態の「require」「recommend」を含む
PROVISION = re.compile(r"\b(shall|should|may|must|can|cannot|need not|needs? to|is required|are required|required"
                       r"|has to|have to|ought to|requires?|recommends?"
                       r"|recommended|is recommended|optional|mandatory|is encouraged|is preferred|is acceptable"
                       r"|is permitted|are permitted|is allowed|are allowed|it is necessary|is not necessary|does not need"
                       r"|is expected to|are expected to|is to be|are to be|will|might|it is possible|is capable of)\b",
                       re.IGNORECASE)


def norm(text):
    return re.sub(r"\s+", " ", text).strip()


def slug(standard):
    """規格の ID を、md-ref のディレクトリーの名前（英小文字とハイフン）にする。"""
    return re.sub(r"[^a-z0-9]+", "-", standard.lower()).strip("-")


def stamp():
    """原文のファイルの更新時刻の組。切り分けを再実行すると変わるので、unit_texts の保持を無効にする鍵にする。"""
    files = [UNITS, *MD_REF.glob("*/*/*.en.md")] if UNITS.is_file() else list(MD_REF.glob("*/*/*.en.md"))
    return tuple(sorted((str(p), p.stat().st_mtime_ns) for p in files))


def unit_texts():
    """(規格の ID → 原文の列, md-ref のディレクトリーの名前 → 原文の列)。原文のファイルが変わると読み込み直す。"""
    return read_units(stamp())


unit_texts.cache_clear = lambda: read_units.cache_clear()


@cache
def read_units(_stamp):
    units = {}
    if UNITS.is_file():
        for line in UNITS.read_text(encoding="utf-8").splitlines():
            u = json.loads(line)
            units.setdefault(u["standard"], []).append(norm(u.get("text") or ""))
    by_slug = {}
    for path in MD_REF.glob("*/*/*.en.md"):
        by_slug.setdefault(path.parent.name, []).append(norm(path.read_text(encoding="utf-8")))
    return units, by_slug


def texts_of(standard):
    units, by_slug = unit_texts()
    return units.get(standard, []) + by_slug.get(slug(standard), [])


def misquoted(row):
    """引用でない規則なら、理由の文を返す。引用か、判定しない規則なら None。"""
    if row.get("水準") == "知識":
        return None
    # 訳文を添えた規則は、「<br>訳：」の前の原文の文で判定する
    text = norm(row.get("規則", "").split(TRANSLATION)[0].strip(QUOTE_MARKS + " "))
    sources = texts_of(row.get("規格", ""))
    if not sources:
        return f"{row['ID']}：規格 {row.get('規格')} の原文のユニットがない。水準を知識にするか、原文を切り分ける。"
    if not text or not any(text in s for s in sources):
        return (f"{row['ID']}：規則の文が、規格 {row.get('規格')} の原文の文と一致しない。"
                "規則の列には、根拠の箇条の原文の文をそのまま書く。言い換えと要約をしない。")
    if not PROVISION.search(text):
        return (f"{row['ID']}：規則の文が、規定の表現（shall、should、may など）を含まない。目次の見出しなど、"
                "要求の文でない文の規則は、水準を知識にする。")
    return None


def findings(path):
    """規則の表のファイルの、引用でない規則の理由の列。表のファイルでなければ空。"""
    path = Path(path)
    if rules.RULES_DIR.resolve() not in path.resolve().parents or path.name == "README.md":
        return []
    return [m for row in rules.parse(path) if (m := misquoted(row))]
