"""ISO/IEC/IEEE 24765 の用語の一覧を、購入した本文から作る。

md_ref_units.py が、24765 の原文のユニットを書くときに呼ぶ。一覧は、24765 の箇条 3 の全ての項目について、
項目の番号と用語を、原文の順に並べた表である。用語は、項目の番号の行の次の行から、最初の定義の行
（「1. 」で始まる行）の前までの行である。同じ概念の用語が複数あるときは、行ごとに「; 」でつなぐ。
表の最後の列は、項目のユニットのファイルである。ユニットは、WAISO の規則と検査が根拠にする項目だけにある。
"""
import re
from pathlib import Path

from text_spans import encoding_of
from fulltext import page_lines
from waiso_units import ROOT

NUMBER = re.compile(r"3\.\d+")
# 最初の定義の行。「1. 」のほかに、「1.」の後の空白が落ちた行と、「1 」の行がある。最初の定義の番号が 2 の項目もある。
DEFINITION = re.compile(r"[1-9](?:\.\s*|\s+)[^\d\s]")
FILE_NAME = "term-list.md"


def entries(doc):
    """24765 の本文の TextDoc から、(番号, 用語, 行番号) の列を取り出す。箇条 3 の前と、附属書 A の後の行は読まない。"""
    path = Path(ROOT, doc.path)
    lines = page_lines(path, doc.furniture, doc.prefixes, True, encoding_of(path), doc.column, doc.edges)
    start = next(i for i, ln in enumerate(lines) if ln.text == "3 Terms, definitions, and abbreviated terms")
    end = next(i for i in range(start, len(lines)) if lines[i].text == "Annex A")
    out, cur = [], None
    for ln in lines[start:end]:
        if NUMBER.fullmatch(ln.text):
            cur = [ln.text, [], ln.no]
            out.append(cur)
        elif cur is not None and cur[1] is not None:
            if DEFINITION.match(ln.text) or ln.text.startswith(("Note ", "cf.", "EXAMPLE")):
                cur[1] = "; ".join(cur[1])
                cur = None
            else:
                cur[1].append(ln.text)
    for e in out:
        if isinstance(e[1], list):
            e[1] = "; ".join(e[1])
    return [tuple(e) for e in out]


def write(std_dir, doc, unit_files):
    """一覧のファイルを書く。unit_files は {項目の番号: ユニットのファイルの、規格のディレクトリーからのパス}。"""
    rows = ["| 番号 | 用語 | 原文の行 | ユニット |", "|---|---|---:|---|"]
    found = entries(doc)
    for number, term, no in found:
        unit = unit_files.get(number, "")
        link = f"[{unit}]({unit})" if unit else ""
        cell = term.replace("|", "&#124;").replace("<", "&lt;")
        rows.append(f"| {number} | {cell} | {no} | {link} |")
    text = "\n".join([
        "# ISO/IEC/IEEE 24765:2017 の用語の一覧",
        "",
        "ISO/IEC/IEEE 24765:2017（Systems and software engineering — Vocabulary）の箇条 3 の全ての項目について、"
        "項目の番号と用語を、原文の順に並べた。原文は、決定 52 で入手した PDF から pdftotext で取り出したテキスト"
        "（.work/waiso-auth/purchased/text/ISO_IEC_IEEE_24765_2017(en).txt）である。このファイルは、"
        "tools/segment/vocabulary_list.py が書く。",
        "",
        "同じ概念の用語が複数あるときは、「; 」でつないだ。「ユニット」の列は、項目の原文のユニットのファイルである。"
        "ユニットは、WAISO の規則と検査が根拠にする項目だけにある。試し読みの原文から作ったユニットは、"
        ".work/units/waiso/iso-iec-ieee-24765/ にある。",
        "",
        f"項目の数は {len(found):,} 個である。",
        "",
        *rows,
        "",
    ])
    (std_dir / FILE_NAME).write_text(text, encoding="utf-8")
    return len(found)
