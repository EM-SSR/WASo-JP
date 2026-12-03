"""Docs、MG、Math の規格の原文のユニットから、規定の表現の形を集めて数える。

計画（docs/waiso-auth/profiles/bootstrap-docs-management-math.md）のフェーズ 1 の 2 体目の作業で、
対応表 V（docs/md-ref/WAISO-JP/forms.md）に形を追加するために使う。standards.py を実行した後に、
リポジトリーのルートで次を実行する。

    python tools/segment/modal_forms.py

読むユニットは、.work/units/waiso/units.jsonl の行のうち、次のどちらかに当たる行である。

- 規格の standards.tsv の group の値が、docs-、mg-、math- で始まる
- 原文が、決定 52 で購入した本文（.work/waiso-auth/purchased/text/）である。ISO/IEC/IEEE 24765 の
  ユニットは、group が sw-vocabulary なので、こちらで選ぶ

形は、FORMS の順に探す。前の形に当たった箇所は、後の形で探さない。例えば、shall not に当たった箇所は、
shall として数えない。Directives Part 2 の 7.1 は、表 3〜表 7 に単数の形だけを示す。そのため、複数の形
（are to など）と現在完了の形（have to）は、単数の形の行に数える。

一部の形は、規格が自分の文で語の意味を定めたときだけ、別の行に数える。例えば、RFC 2119 を引く資料の
must は、外部の制約の must でなく、要求の must として数える。この形の scope は、規格のどれかのユニットが
当たる正規表現である。

結果は、形ごとの出現の数、ユニットの数、ユニットの ID を、標準出力の表と JSON のファイルに書く。
表の「V」の列は、その形の行が、forms.md の対応表と版の案（docs/md-ref/WAISO-JP/forms/version-*.md の
「追加する行」の表）のどこにあるかを表す。値は、対応表にあれば「ある」、案にだけあれば「案」、どちらにも
なければ「ない」である。
"""
import argparse
import csv
import json
import re
from collections import OrderedDict
from dataclasses import dataclass, field

from waiso_units import ROOT

UNITS = ROOT / ".work/units/waiso/units.jsonl"
STANDARDS = ROOT / "src/WAISO-harness/data/standards.tsv"
FORMS_MD = ROOT / "docs/md-ref/WAISO-JP/forms.md"
DRAFTS = ROOT / "docs/md-ref/WAISO-JP/forms"
OUT = ROOT / ".work/units/waiso/modal-forms.json"
GROUPS = ("docs-", "mg-", "math-")
PURCHASED = ".work/waiso-auth/purchased/text/"
V_SECTION = "## 対応表"
DRAFT_SECTION = "## 追加する行"

VERB_BE = r"(?:is|are|be)"
# 語の意味を規格が自分で定めたことを示す文。
RFC_2119 = r"RFC\s*2119"
NASA_WILL = r"\"will\" denotes expected outcome"
NASA_CAN = r"\"may\" or \"can\" denote discretionary privilege or permission"


@dataclass
class Form:
    """規定の表現の形。

    name は表示の名前である。rows は、この形を訳す forms.md の行の「英語の形」の列の値で、
    省くと name と同じになる。scope を書いた形は、scope に当たるユニットを持つ規格だけで探す。
    """
    name: str
    kind: str
    pattern: str
    case: bool = False
    scope: str = ""
    rows: tuple = ()
    units: "OrderedDict[str, int]" = field(default_factory=OrderedDict)

    def regex(self):
        if self.case:
            return re.compile(self.pattern)
        return re.compile(self.pattern, re.IGNORECASE)

    def row_names(self):
        if self.rows:
            return self.rows
        return (self.name,)


# 原文に出るが、forms.md に行を追加しなかった形の種類。理由は forms.md の「変更の履歴」にある。
NOT_ADDED = "行を追加しない"
RFC_ROW = "（RFC 2119 を引く資料）"
NASA_ROW = "（NASA の NPR と NID）"

# 探す順に並べる。長い形、否定の形、scope を書いた形を先に置く。
FORMS = [
    # 要求
    Form("shall not", "要求", r"\bshall\s+not\b"),
    Form("shall", "要求", r"\bshall\b"),
    Form("is required to be not", "要求", rf"\b{VERB_BE}\s+required\s+to\s+be\s+not\b"),
    Form("is required that … be not", "要求", r"\bis\s+required\s+that\b[^.]{0,80}?\bbe\s+not\b"),
    Form("it is required that", "要求", r"\bit\s+is\s+required\s+that\b"),
    Form("is required to", "要求", rf"\b{VERB_BE}\s+required\s+to\b"),
    Form("is not to be", "要求", rf"\b{VERB_BE}\s+not\s+to\s+be\b"),
    Form("is to", "要求", r"\b(?:is|are)\s+to\b"),
    Form("has to", "要求", r"\b(?:has|have)\s+to\b"),
    Form("only … is permitted", "要求", rf"\bonly\b[^.]{{0,80}}?\b{VERB_BE}\s+permitted\b"),
    Form("it is not necessary", "許容", r"\bit\s+is\s+not\s+necessary\b"),
    Form("it is necessary", "要求", r"\bit\s+is\s+necessary\b"),
    Form("is not allowed [permitted] [acceptable] [permissible]", "要求",
         rf"\b{VERB_BE}\s+not\s+(?:allowed|permitted|acceptable|permissible)\b"),
    Form("do not", "要求", r"(?:^|[.:;!?]\s+|\n\s*(?:[-–•*]\s*)?)Do\s+not\b", case=True),
    Form("must not", "要求", r"\bmust\s+not\b"),
    Form("must" + RFC_ROW, "要求", r"\bmust\b", scope=RFC_2119),
    Form("must", "外部の制約", r"\bmust\b"),
    Form("REQUIRED" + RFC_ROW, "要求", r"\bREQUIRED\b", case=True, scope=RFC_2119),
    Form("is mandatory", "要求", rf"\b{VERB_BE}\s+mandatory\b"),
    Form("is prohibited", NOT_ADDED, rf"\b{VERB_BE}\s+(?:prohibited|forbidden)\b"),
    Form("does not need to", "許容", r"\b(?:(?:does|do)\s+not|(?:doesn|don)['’]t)\s+need\s+to\b"),
    Form("need not", "許容", r"\bneeds?\s+not\b"),
    Form("needs to", NOT_ADDED, r"(?<!\bthe )(?<!\ba )(?<!\bno )(?<!\bany )\bneeds?\s+to\b"),
    Form("is expected to", NOT_ADDED, rf"\b{VERB_BE}\s+expected\s+to\b"),
    Form("will" + NASA_ROW, "規定でない文（期待される結果）", r"\bwill\b", scope=NASA_WILL),
    Form("will not", NOT_ADDED, r"\bwill\s+not\b"),
    Form("will", NOT_ADDED, r"\bwill\b"),
    # 推奨
    Form("should not", "推奨", r"\bshould\s+not\b"),
    Form("should", "推奨", r"\bshould\b"),
    Form("NOT RECOMMENDED" + RFC_ROW, "推奨", r"\bNOT\s+RECOMMENDED\b", case=True, scope=RFC_2119),
    Form("RECOMMENDED" + RFC_ROW, "推奨", r"\bRECOMMEND(?:ED)?\b", case=True, scope=RFC_2119),
    Form("it is not recommended that", "推奨", r"\bit\s+is\s+not\s+recommended\s+that\b"),
    Form("it is recommended that", "推奨", r"\bit\s+is\s+recommended\s+that\b"),
    Form("is not recommended", "推奨", rf"\b{VERB_BE}\s+not\s+recommended\b"),
    Form("is recommended", "推奨", rf"\b{VERB_BE}\s+(?:strongly\s+)?recommended\b"),
    Form("ought not to", "推奨", r"\bought\s+not\s+to\b"),
    Form("ought to", "推奨", r"\bought\s+to\b"),
    Form("is encouraged", "推奨", rf"\b{VERB_BE}\s+(?:strongly\s+)?encouraged\b"),
    Form("is advisable", NOT_ADDED, rf"\b{VERB_BE}\s+(?:advisable|advised)\b"),
    Form("is preferred", "推奨", rf"\b{VERB_BE}\s+preferred\b"),
    # 許容
    Form("may not", "要求、可能", r"\bmay\s+not\b", rows=("may not（禁止）", "may not（起こり得ること）")),
    Form("may", "許容", r"\bmay\b"),
    Form("OPTIONAL" + RFC_ROW, "許容", r"\bOPTIONAL\b", case=True, scope=RFC_2119),
    Form("it is not required that", "許容", r"\bit\s+is\s+not\s+required\s+that\b"),
    Form("is not required", "許容", rf"\b{VERB_BE}\s+not\s+required\b"),
    Form("no … is required", "許容", rf"\bno\b[^.]{{0,60}}?\b{VERB_BE}\s+required\b"),
    Form("is permitted", "許容", rf"\b{VERB_BE}\s+permitted\b"),
    Form("is allowed", "許容", rf"\b{VERB_BE}\s+allowed\b"),
    Form("is permissible", "許容", rf"\b{VERB_BE}\s+permissible\b"),
    Form("is optional", NOT_ADDED, rf"\b{VERB_BE}\s+optional\b"),
    Form("is acceptable", "許容", rf"\b{VERB_BE}\s+acceptable\b"),
    # 可能
    Form("cannot", "可能", r"\bcan\s*not\b"),
    Form("can" + NASA_ROW, "許容", r"\bcan\b", scope=NASA_CAN),
    Form("can", "可能", r"\bcan\b"),
    Form("be unable to", "可能", rf"\b{VERB_BE}\s+unable\s+to\b"),
    Form("be able to", "可能", rf"\b{VERB_BE}\s+able\s+to\b"),
    Form("there is no possibility of", "可能", r"\bthere\s+is\s+no\s+possibility\s+of\b"),
    Form("there is a possibility of", "可能", r"\bthere\s+is\s+a\s+possibility\s+of\b"),
    Form("it is not possible to", "可能", r"\bit\s+is\s+not\s+possible\s+to\b"),
    Form("it is possible to", "可能", r"\bit\s+is\s+possible\s+to\b"),
    Form("it is possible that", "可能", r"\bit\s+is\s+possible\s+that\b"),
    Form("is possible", NOT_ADDED, rf"\b{VERB_BE}\s+(?:not\s+)?possible\b"),
    Form("is capable of", "可能", rf"\b{VERB_BE}\s+(?:in)?capable\s+of\b"),
    Form("might", "可能", r"\bmight\b"),
    Form("could", NOT_ADDED, r"\bcould\b"),
]


@dataclass
class SourceUnit:
    standard: str
    uid: str
    text: str

    def label(self):
        return f"{self.standard} {self.uid}"


def selected_standards():
    """group が 3 分野の規格の ID の集合。"""
    with open(STANDARDS, encoding="utf-8", newline="") as f:
        rows = csv.DictReader(f, delimiter="\t")
        return {r["id"] for r in rows if r["group"].startswith(GROUPS)}


def read_units():
    """読むユニットの列。"""
    standards = selected_standards()
    units = []
    with open(UNITS, encoding="utf-8") as f:
        for line in f:
            u = json.loads(line)
            chosen = u["standard"] in standards or u["source"].startswith(PURCHASED)
            if chosen:
                units.append(SourceUnit(u["standard"], u["id"], u["text"]))
    return units


def scoped_standards(units):
    """scope ごとに、その正規表現に当たるユニットを持つ規格の集合。"""
    scopes = {form.scope for form in FORMS if form.scope}
    found = {scope: set() for scope in scopes}
    for unit in units:
        text = re.sub(r"\s+", " ", unit.text)
        for scope in scopes:
            if re.search(scope, text):
                found[scope].add(unit.standard)
    return found


def table_forms(path, section):
    """path の section の節の表で、「英語の形」の列（2 列目）の値の集合。"""
    text = path.read_text(encoding="utf-8")
    if section not in text:
        return set()
    table = text.split(section, 1)[1].split("\n## ", 1)[0]
    names = set()
    for line in table.splitlines():
        if not line.startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) >= 2:
            names.add(cells[1])
    return names


def v_forms():
    """forms.md の対応表と、版の案の「追加する行」の表の、英語の形の集合の組。"""
    fixed = table_forms(FORMS_MD, V_SECTION)
    draft = set()
    for path in sorted(DRAFTS.glob("version-*.md")):
        draft |= table_forms(path, DRAFT_SECTION)
    return fixed, draft


def place(form, v):
    """形の行の置き場所。「ある」「案」「ない」のどれか。"""
    fixed, draft = v
    names = form.row_names()
    if all(name in fixed for name in names):
        return "ある"
    if all(name in fixed | draft for name in names):
        return "案"
    return "ない"


def mask(text, match):
    """当たった箇所を空白にして、後の形で数えないようにする。改行は残す。"""
    start, end = match.span()
    blank = re.sub(r"[^\n]", " ", text[start:end])
    return text[:start] + blank + text[end:]


def applies(form, unit, scoped):
    if not form.scope:
        return True
    return unit.standard in scoped[form.scope]


def count_unit(unit, compiled, scoped):
    text = unit.text
    for form, regex in compiled:
        if not applies(form, unit, scoped):
            continue
        for match in list(regex.finditer(text)):
            form.units[unit.label()] = form.units.get(unit.label(), 0) + 1
            text = mask(text, match)


def count(units):
    compiled = [(form, form.regex()) for form in FORMS]
    scoped = scoped_standards(units)
    for unit in units:
        count_unit(unit, compiled, scoped)


def results(v):
    rows = []
    for form in FORMS:
        rows.append({
            "form": form.name,
            "kind": form.kind,
            "rows": list(form.row_names()),
            "v": place(form, v),
            "occurrences": sum(form.units.values()),
            "units": dict(form.units),
        })
    return rows


def print_table(rows, n_units):
    print(f"読んだユニット: {n_units} 個")
    print("| 形 | 種類 | V | 出現の数 | ユニットの数 |")
    print("|---|---|---|---:|---:|")
    for r in rows:
        print(f"| {r['form']} | {r['kind']} | {r['v']} | {r['occurrences']} | {len(r['units'])} |")


def main():
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--out", default=str(OUT), help="結果の JSON のパス")
    args = parser.parse_args()
    units = read_units()
    count(units)
    rows = results(v_forms())
    print_table(rows, len(units))
    with open(args.out, "w", encoding="utf-8") as f:
        json.dump({"units": len(units), "forms": rows}, f, ensure_ascii=False, indent=1)


if __name__ == "__main__":
    main()
