"""エディター c が担当するルール R_c と、エディターに渡すルールの本文を作る。

R* = R_W' ⊔ R_N ⊔ R_F の割り当ては data/partition.tsv にある。
本文と解説のファイルは docs/md-ref/Official-Docs-JP/ルールID.md の表から引く。
"""
import csv
import re
from functools import lru_cache

from society import DATA, REPO, plugins

OFFICIAL = REPO / "docs" / "md-ref" / "Official-Docs-JP"
REVIEW_MD = REPO / "docs" / "translation" / "standard" / "review.md"

CENSORS = ("W'", "N", "F")
SPAN = {"W'": "語と、隣り合う語のつながり", "N": "文と段落", "F": "ドキュメントとファイルの構成"}

# 構成の規則 G（formalization.md の「ルールの分け方」）。F のエディターに渡す。
RULES_G = [
    ("G-1", "1 ファイルに一つの主題を書く。"),
    ("G-2", "14,000 字か見出し 40 個を超えるファイルは、全てを詰め込んだファイル（神ファイル）の候補として確かめる。"),
    ("G-3", "ディレクトリーの深さは 2 階層を基準にする。"),
]


@lru_cache
def partition():
    with open(DATA / "partition.tsv", encoding="utf-8") as f:
        return {r["rule"]: r["censor"] for r in csv.DictReader(f, delimiter="\t")}


@lru_cache
def rule_table():
    """ルール ID → (本体の文, 解説のファイル)。"""
    table = {}
    for line in (OFFICIAL / "ルールID.md").read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 4 and re.match(r"(基|Ⅰ|Ⅱ|Ⅲ)", cells[0]):
            table[cells[0]] = (cells[2].replace("<br>", "\n"), cells[3].strip("`"))
    return table


def rules_of(censor):
    return [r for r, c in partition().items() if c == censor]


@lru_cache
def values_section():
    """review.md の「ルール」の節。表記をそろえる値の表を含む。"""
    text = REVIEW_MD.read_text(encoding="utf-8")
    m = re.search(r"^## ルール\n(.*?)(?=^## )", text, re.DOTALL | re.MULTILINE)
    return m.group(1).strip() if m else ""


@lru_cache
def prohibited():
    path = DATA / "prohibited.tsv"
    if not path.exists():
        return []
    with open(path, encoding="utf-8") as f:
        return list(csv.DictReader(f, delimiter="\t"))


def rule_text(censor, with_commentary, paths=None):
    """エディターに渡すルールの本文。with_commentary が真なら解説のファイルも付ける。paths はレビューの対象である。"""
    parts = ["## 担当するルール\n\n" + "\n".join(rule_lines(censor)), usage_words(censor),
             plugins.censor_text(censor, paths), "## この作業で決めた値\n\n" + values_section()]
    if with_commentary:
        parts += commentaries(censor)
    return "\n\n".join(p for p in parts if p)


def rule_lines(censor):
    table = rule_table()
    lines = [f"- {r}：{table[r][0]}" for r in rules_of(censor)]
    return lines + ([f"- {gid}：{text}" for gid, text in RULES_G] if censor == "F" else [])


def usage_words(censor):
    """弱いルールのエディターに渡す、用法で判定する語。ほかのエディターと、語がないときは空の文字列。"""
    words = [f"- {p['word']}（{p['rule']}、{p['note']}）" for p in prohibited() if p.get("mode") == "usage"]
    return "## 用法で判定する語と書き方\n\n" + "\n".join(words) if censor == "W'" and words else ""


def commentaries(censor):
    table = rule_table()
    paths = [OFFICIAL / name for name in sorted({table[r][1] for r in rules_of(censor)})]
    return [f"## 解説：{p.name}\n\n" + p.read_text(encoding="utf-8") for p in paths if p.exists()]
