"""原文と訳文の markdown で、段落、箇条、例文などの数を比べる。

docs/translation/standard/formalization.md の検査項目「形が同じ」を実行する。
数え方は tools/check/README.md の「structure.py」に書いた。
"""
import argparse
import json
import re
import sys
from pathlib import Path

KEYS = [
    ("paragraphs", "段落"),
    ("items", "箇条"),
    ("examples", "例文"),
    ("headings", "見出し"),
    ("table_rows", "表の行"),
]

HEADING = re.compile(r"^#{1,6}\s")
LIST_ITEM = re.compile(r"^(\s*)([-*+]|\d+[.)])\s+(.*)$")
TABLE_ROW = re.compile(r"^\s*\|")
TABLE_RULE = re.compile(r"^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)*\|?\s*$")
FENCE = re.compile(r"^\s*(```|~~~)")

# Use と Avoid のラベルの行。原文は「**Use:**」「**Avoid:**」、訳文は「**使う例：**」「**避ける例：**」の形。
# 行全体が太字で、コロンで終わる 20 字以内の行とする。コロンは太字の外に置いてもよい。
# 「This includes:」「For example:」のように太字のない行の後の箇条は、箇条にだけ数える。
LABEL_ONLY = re.compile(
    r"^(\*\*|__)[^。．.!?！？:：*_]{1,20}(?:[:：](\*\*|__)|(\*\*|__)[:：])$")


def parse_blocks(text):
    """markdown を (種類, 行のリスト) のブロック列に分ける。

    種類は heading、list、table、para の4つ。コードブロックは数えないので捨てる。
    箇条の続きの行（字下げした行）は、その箇条のブロックに入れる。
    先頭の YAML のヘッダー（qmd の --- で囲んだ部分）は本文でないので数えない。
    """
    text = re.sub(r"\A---\r?\n.*?\r?\n---\r?\n", "", text, flags=re.S)
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    blocks, cur, kind, in_code = [], [], None, False

    def flush():
        nonlocal cur, kind
        if cur:
            blocks.append((kind, cur))
        cur, kind = [], None

    for raw in text.splitlines():
        if FENCE.match(raw):
            flush()
            in_code = not in_code
            continue
        if in_code:
            continue
        line = re.sub(r"^\s*(>\s?)+", "", raw) if raw.lstrip().startswith(">") else raw
        if not line.strip():
            flush()
            continue
        if HEADING.match(line):
            flush()
            blocks.append(("heading", [line]))
            continue
        if LIST_ITEM.match(line):
            new_kind = "list"
        elif TABLE_ROW.match(line):
            new_kind = "table"
        elif kind == "list" and line.startswith((" ", "\t")):
            new_kind = "list"          # 箇条の続きの行
        else:
            new_kind = "para"
        if kind is not None and new_kind != kind:
            flush()
        kind = new_kind
        cur.append(line)
    flush()
    return merge_lists(blocks)


def merge_lists(blocks):
    """空行で区切られた箇条のブロックを、箇条の続きとしてつなぐ。

    空行の後の字下げした段落は、直前の箇条の中の段落として list に入れる。
    """
    out = []
    for kind, lines in blocks:
        if out and out[-1][0] == "list" and (
                kind == "list" or (kind == "para" and lines[0].startswith((" ", "\t")))):
            out[-1] = ("list", out[-1][1] + lines)
        else:
            out.append((kind, lines))
    return out


def top_level_items(lines):
    """箇条のブロックから、最も浅い字下げの項目だけを返す。"""
    items = [(len(m.group(1).expandtabs(4)), m.group(3))
             for m in map(LIST_ITEM.match, lines) if m]
    if not items:
        return []
    depth = min(d for d, _ in items)
    return [t for d, t in items if d == depth]


def count(text):
    blocks = parse_blocks(text)
    n = {key: 0 for key, _ in KEYS}
    for i, (kind, lines) in enumerate(blocks):
        if kind == "heading":
            n["headings"] += 1
        elif kind == "para":
            n["paragraphs"] += 1
            n["examples"] += count_label_paragraph(lines, blocks[i + 1:i + 2])
        elif kind == "list":
            n["items"] += sum(1 for line in lines if LIST_ITEM.match(line))
        elif kind == "table":
            n["table_rows"] += count_table_rows(lines)
    return n


def count_label_paragraph(lines, following):
    """Use か Avoid のラベルの段落が導く例文の数を返す。

    ラベルだけの1行の段落の次が箇条なら、その最上位の項目を例文として数える。
    項目の中の字下げした段落と入れ子の箇条は、その項目の一部とする。
    次が段落なら、例文は1つとする。「Designs that ... For example:」の段落の後に箇条が続く形
    （design-forms-to-prevent-mistakes など）で、その箇条は段落が導く例の一部になる。
    """
    if len(lines) != 1 or not LABEL_ONLY.match(lines[0].strip()) or not following:
        return 0
    kind, body = following[0]
    if kind == "list":
        return len(top_level_items(body))
    return 1 if kind == "para" else 0


def count_table_rows(lines):
    """表の本体の行数を返す。見出しの行と区切りの行は除く。"""
    if len(lines) >= 2 and TABLE_RULE.match(lines[1]):
        return len(lines) - 2
    return len(lines)


def main():
    parser = argparse.ArgumentParser(description="原文と訳文の段落、箇条、例文の数を比べる")
    parser.add_argument("source", type=Path, help="原文のユニット（markdown）")
    parser.add_argument("target", type=Path, help="訳文のユニット（markdown）")
    parser.add_argument("--json", action="store_true", help="結果を JSON で出す")
    args = parser.parse_args()

    src = count(args.source.read_text(encoding="utf-8"))
    tgt = count(args.target.read_text(encoding="utf-8"))
    diffs = [key for key, _ in KEYS if src[key] != tgt[key]]

    sys.stdout.reconfigure(encoding="utf-8")
    if args.json:
        json.dump({"source": src, "target": tgt, "mismatched": diffs},
                  sys.stdout, ensure_ascii=False, indent=2)
        print()
    else:
        # ラベルは全角3字の幅にそろえる
        print(f"{'　' * 3}{'原文':>4}{'訳文':>4}")
        for key, label in KEYS:
            mark = "  ← 不一致 [基-2-(1)-ウ]" if key in diffs else ""
            print(f"{label:　<3}{src[key]:>6}{tgt[key]:>6}{mark}")
        print("一致" if not diffs else f"不一致 {len(diffs)} 項目")
    return 1 if diffs else 0


if __name__ == "__main__":
    sys.exit(main())
