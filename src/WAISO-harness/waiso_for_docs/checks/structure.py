"""構造の検査 docs-items、docs-numbering、docs-placeholder（docs/waiso-auth/documentation/checks.md）。"""
import re

from waiso_auth.checks import finding
from waiso_for_docs import blocks, items, prose

MAX_DEPTH = 5
PLACEHOLDER = re.compile(r"\bTB([DR])\b")


def check_items(file, params):
    out = []
    for entry, kind in items.miss(file, params):
        where = "YAML の欄" if entry["where"] == "yaml" else "番号付きの列" if entry["where"] == "list" else "節"
        names = "、".join(entry["names"])
        message = f"{where}「{names}」に内容がない" if kind == "empty-section" else f"{where}「{names}」がない"
        out.append(dict(finding("docs-items", file, message, str(file), kind), value=entry["key"]))
    return out


def base_level(heads):
    """ℓ_0(δ)：本文に「#」の見出しがあれば 2（その見出しは題名）、なければ 1。"""
    return 2 if any(h["level"] == 1 for h in heads) else 1


def check_numbering(file, params):
    heads = blocks.headings(file)
    level0, max_depth = base_level(heads), int(params.get("max_depth", MAX_DEPTH))
    out = []
    for h in heads:
        if h["level"] < level0:
            continue
        depth = h["level"] - level0 + 1
        where = f"{file}:{h['line']}"
        if depth > max_depth:
            out.append(dict(finding("docs-numbering", file, f"見出し「{h['text']}」の段が {depth} で、{max_depth} を超える",
                                    where, "depth"), value=str(depth)))
        if len(h["children"]) == 1:
            out.append(dict(finding("docs-numbering", file, f"見出し「{h['text']}」の細分箇条が 1 個だけである",
                                    where, "single-child"), value="1"))
        if h["children"] and h["hang"]:
            out.append(dict(finding("docs-numbering", file, f"見出し「{h['text']}」と最初の細分箇条の間に、"
                                    f"{h['hang']} 個のブロックがある", where, "hanging"), value=str(h["hang"])))
    return out


# 未決の印の文字 → kind。TBD は to be determined、TBR は to be reviewed である（ISO/IEC/IEEE 24765 の 3.4168、3.4169）
PLACEHOLDER_KIND = {"D": "tbd", "R": "tbr"}


def check_placeholder(file, params):
    return [dict(finding("docs-placeholder", file, f"未決の印 {m.group(0)} がある", f"{file}:{b['line']}",
                         PLACEHOLDER_KIND[m.group(1)]), value=m.group(0))
            for b in prose.prose(file) for m in PLACEHOLDER.finditer(b["text"])]
