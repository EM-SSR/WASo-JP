"""WAISO の規格の無料の原文をユニットに分け、units.jsonl、ユニットごとの .md、batches.json を書く。

対象は src/WAISO-harness/data/standards.tsv の規格で、原文は sources の列のディレクトリー
（docs/sources/standards/ の下）から読む。ユニットの種類と ID は docs/waiso/translation.md に従う。
その後に、機械の規格（docs/sources/standards/mechanical/ の下）を mechanical.py で分け、
デザイン、ソフトウェア、ニューラルウェアの 3 分野の規格を profiles.py で分ける。
"""
import argparse
import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

import docs_mg_math
import md_ref_units
import profiles
from batch import make_batches
from common import report
from mechanical import segment_group
from waiso_units import (KINDS, ROOT, LBlock, Line, Region, block, clean, make_unit, md_escape,
                         md_words, read_lines, rel, slug, split_unit)

STANDARDS = ROOT / "src/WAISO-harness/data/standards.tsv"
SOURCES = ROOT / "docs/sources/standards"
OUT = ROOT / ".work/units/waiso"

MONTHS = ("January|February|March|April|May|June|July|August|September|October|"
          "November|December")


# 目次の点線と、その後のページ番号（「1-2」「Index-1」の形を含む）。点線が 1 個の行もある
# （「(Prepreg) . 22」「Name .17」）。
PAGE = r"(?:[A-Za-z]+-)?\d+(?:-\d+)?"
LEADER = re.compile(rf"(?:\s*(?:\.\s?){{2,}}\s*(?:{PAGE})?|\s+\.\s?{PAGE})\s*$")


# ---------------------------------------------------------------- 原文のファイル

def source_files(std):
    """sources の列のディレクトリーから、規格の無料の原文のファイルを探す。

    ファイル名に規格の番号（ISO 29845 なら 29845、IPC J-STD-001 なら j-std-001）を含むものを取る。
    IEC の見え消し版（-rlv-）の販売ページは、版の説明を除くと本体の販売ページと同じなので除く。
    JIS のプレビュー（jsa-）は訳さず、訳語の根拠に使うので除く。
    """
    num = re.sub(r"^(ISO/IEC/IEEE|ISO|IEC|IPC)\s+", "", std["id"]).lower()
    pat = re.compile(rf"-{re.escape(num)}[a-z]?-")
    d = SOURCES / std["sources"]
    out = sorted(p for p in d.iterdir()
                 if p.is_file() and pat.search(p.name) and not p.name.startswith("jsa-")
                 and "-rlv-" not in p.name and p.suffix in (".md", ".txt"))
    return out



# ---------------------------------------------------------------- ISO と ISO/IEC/IEEE

HEADING = re.compile(r"^(\d+(?:\.\d+)*)(?:\s{2,}(\S.*))?$")
# 試し読みのページの、本文の終わりを示す文。販売ページの定型の文「To view the full standard ...」も、本文に含めない
PLACEHOLDER = re.compile(r"\(the preview shows|\(heading only\)|^Only informative sections|^To view the full standard")


def iso_toc(std, path):
    """-contents.md の箇条書きを目次のユニットにする。取得の記録と、注などの地の文は除く。"""
    raw = path.read_text(encoding="utf-8").split("\n")
    lines, blocks = [], []
    region = Region("toc", path, [])
    for i, t in enumerate(raw, 1):
        m = re.match(r"^( *)- (.*)$", t)
        # ファイルの先頭の取得の記録（URL、取得日、取得元）は原文ではない。
        if not m or re.match(r"^(URL|取得日|取得元):", m.group(2)):
            continue
        ln = Line(i, clean(m.group(2)))
        region.lines.append(ln)
        lines.append(ln)
        depth = len(m.group(1)) // 2
        blocks.append(block("  " * depth + "- " + md_escape(ln.text), [ln], region.loc,
                            level=depth + 1))
    if not lines:
        return [], []
    return [region], [make_unit(std, "toc", "toc", None, region, lines, blocks)]


def iso_preview(std, paths):
    """プレビューの本文から、まえがきの変更点、適用範囲、用語と定義の範囲を取り出す。"""
    regions, units = [], []
    for path in paths:
        lines = [ln for ln in read_lines(path) if ln.text]
        texts = [ln.text for ln in lines]

        # まえがきの変更点：「This ... edition cancels and replaces」の段落から、
        # 「Any feedback」の段落か Introduction の見出しの前まで。
        start = next((i for i, t in enumerate(texts)
                      if re.match(r"^This \w+ edition cancels and replaces", t)), None)
        if start is not None:
            end = next(i for i in range(start, len(texts))
                       if texts[i].startswith("Any feedback") or texts[i] == "Introduction"
                       or HEADING.match(texts[i]))
            reg = Region("foreword-changes", path, lines[start:end])
            regions.append(reg)
            units.append(paragraph_unit(std, "foreword-changes", "foreword-changes", None, reg,
                                        reg.lines))

        # 適用範囲：「1 Scope」から「2 Normative references」の前まで。
        start = next((i for i, t in enumerate(texts) if re.match(r"^1\s+Scope$", t)), None)
        if start is not None:
            end = next(i for i in range(start, len(texts))
                       if re.match(r"^2\s+Normative references", texts[i]))
            reg = Region("scope", path, lines[start:end])
            regions.append(reg)
            units += clause_units(std, reg, lambda c: "scope")

        # 用語と定義：箇条 3 の見出しから、番号だけが表示された最初の項の前まで。
        start = next((i for i, t in enumerate(texts) if re.match(r"^3\s+Terms", t)), None)
        if start is not None:
            end = next((i for i in range(start, len(texts)) if PLACEHOLDER.search(texts[i])),
                       len(texts))
            reg = Region("terms", path, lines[start:end])
            regions.append(reg)
            units += clause_units(std, reg, lambda c: "terms")
    return regions, units


def clause_units(std, reg, kind_of):
    """範囲を、箇条の番号の見出しの行で区切ってユニットにする。ID は箇条の番号。"""
    groups = []
    for ln in reg.lines:
        m = HEADING.match(ln.text)
        if m or not groups:
            groups.append((m.group(1) if m else None, []))
        groups[-1][1].append(ln)
    out = []
    for clause, lines in groups:
        out.append(paragraph_unit(std, clause, kind_of(clause), clause, reg, lines))
    return out


def paragraph_unit(std, uid, kind, clause, reg, lines):
    """1 行を 1 段落にする。番号の見出しの行は見出しにし、「- 」の行は箇条にする。"""
    blocks = []
    for ln in lines:
        m = HEADING.match(ln.text)
        if m:
            md = "### " + " ".join(x for x in m.groups() if x)
            plain_ln = Line(ln.no, " ".join(x for x in m.groups() if x))
            blocks.append(LBlock(md, plain_ln.text, reg.loc, 1, loc_lines=[ln.no]))
        elif re.match(r"^[-•]\s", ln.text):
            body = re.sub(r"^[-•]\s+", "", ln.text)
            blocks.append(LBlock("- " + md_escape(body), body, reg.loc, loc_lines=[ln.no]))
        else:
            blocks.append(block(md_escape(ln.text), [ln], reg.loc))
    return make_unit(std, uid, kind, clause, reg, lines, blocks)


# ---------------------------------------------------------------- IEC の販売ページ

def iec_abstract(std, path):
    """販売ページの概要：表題の次の行から「**BASE PUBLICATION**」の前まで。価格の行は除く。"""
    lines = read_lines(path)
    texts = [ln.text for ln in lines]
    h = next(i for i, t in enumerate(texts) if t.startswith("## IEC"))
    title = next(i for i in range(h + 1, len(texts)) if texts[i])
    end = next(i for i in range(title, len(texts)) if texts[i].startswith("**BASE PUBLICATION"))
    body = [ln for ln in lines[title + 1:end] if ln.text and "CHF" not in ln.text]
    reg = Region("catalog-abstract", path, body)
    return [reg], [paragraph_unit(std, "catalog-abstract", "catalog-abstract", None, reg, body)]


# ---------------------------------------------------------------- IEC の試し読みの PDF

# ページの柱（「IEC 81346-2:2019 © IEC 2019」）とページの番号（「– 5 –」）の行
IEC_FURNITURE = re.compile(r"© IEC \d{4}|^[–-] \d+ [–-]$")


def iec_introduction(std, path):
    """試し読みの英語の部の序文：「INTRODUCTION」だけの行から、箇条 1 の見出しの前まで。

    目次の「INTRODUCTION ....」の行は、点線の後にページの番号が続くので、序文の始まりにならない。
    フランス語の部の序文は、英語の部の後にあるので取らない。序文のない試し読みでは、ユニットを作らない。
    """
    lines = read_lines(path)
    texts = [ln.text.strip() for ln in lines]
    start = next((i for i, t in enumerate(texts) if t == "INTRODUCTION"), None)
    if start is None:
        return [], []
    end = next(i for i in range(start + 1, len(texts)) if re.match(r"^1(\s+Scope)?$", texts[i]))
    body = [ln for ln in lines[start + 1:end] if ln.text.strip() and not IEC_FURNITURE.search(ln.text)]
    reg = Region("introduction", path, body)
    return [reg], [paragraph_unit(std, "introduction", "introduction", None, reg, body)]


# ---------------------------------------------------------------- IPC の目次の PDF

ROMAN = re.compile(r"^[ivxl]+$")
DATE = re.compile(rf"^(?:(?:{MONTHS})\s+\d{{4}}|\d{{4}}\s*-\s*(?:{MONTHS}))$")
CODE = re.compile(r"^IPC(?:[- ](?:A-|J-STD-)?\d{3,4}[A-Z]?(?:-\d{4})?)$")
# 目次の項目の始まり。番号は、番号だけの行か、番号の後にタブか空白 2 個が続く行に限る
# （「3 oz. External Conductors」のように、表題の折り返しが数字で始まる行がある）。
TOC_NUMBER = re.compile(r"^\s*(?:\d+(?:\.\d+)*\.?|[A-Z](?:\.\d+)+)(?:\s*$|\s*\t|\s{2,}| )")
TOC_LABEL = re.compile(r"^(?:Figure|Table)\s*[A-Z]?[\d.]*-?\d+[A-Z]?(?=\s|$)")


def ipc_furniture(text, std, page_numbers):
    """柱とページ番号（版の記号、年月、ページ番号、著作権の行、規格の表題）か。"""
    if not text or text in ("Table of Contents", "This Page Intentionally Left Blank") \
            or text.startswith("Copyright "):
        return True
    if DATE.match(text) or CODE.match(text) or ROMAN.match(text):
        return True
    if page_numbers and re.match(r"^\d+(-\d+)?$", text):
        return True
    t = re.sub(r"^IPC[- ]\S+\s+", "", text)
    return t == std["title"] or (t != text and std["title"].startswith(t))


def ipc_pages(path):
    """改ページ文字でページに分け、行番号を付ける。"""
    pages, cur = [], []
    for i, raw in enumerate(path.read_text(encoding="utf-8").split("\n"), 1):
        parts = raw.split("\f")
        for k, part in enumerate(parts):
            if k > 0:
                pages.append(cur)
                cur = []
            cur.append((i, part))
    pages.append(cur)
    return pages


def toc_pieces(raw):
    """目次の 1 行を、点線とページ番号の後で区切る。PDF の抜き出しで 2 項目が 1 行に
    なった行（「Checklist..156 Figures」）を分けるため。

    戻り値は (文字, 点線とページ番号で終わるか) の列。
    """
    raw = re.sub(r"\x08?\ufffd+", " ....", raw)
    parts = re.split(rf"((?:\.\s?){{2,}}\s*{PAGE})\s+(?=[A-Z0-9])", raw)
    out = []
    for k in range(0, len(parts), 2):
        piece = parts[k] + (parts[k + 1] if k + 1 < len(parts) else "")
        closed = bool(LEADER.search(clean(piece)))
        out.append((piece, closed))
    return out


def ipc_toc(std, path, pages):
    """表紙と本文のページを除いたページを目次にする。1 項目を、項目の始まりの行から、点線と
    ページ番号で終わる行までとする。点線とページ番号は除く。"""
    region = Region("toc", path, [])
    entries = []
    is_open = False
    for page in pages[1:-1]:
        for no, whole in page:
            for raw, closed in toc_pieces(whole):
                text = clean(LEADER.sub("", clean(raw)))
                if ipc_furniture(text, std, page_numbers=False):
                    # 点線とページ番号だけの行（「APPENDIX A」の次の行）は、項目を閉じる。
                    if closed and not text:
                        is_open = False
                    continue
                ln = Line(no, text)
                region.lines.append(ln)
                starts = TOC_NUMBER.match(raw) or TOC_LABEL.match(text)
                if not is_open or starts:
                    entries.append([ln])
                else:
                    entries[-1].append(ln)
                is_open = not closed
    blocks = []
    for e in entries:
        text = " ".join(ln.text for ln in e)
        m = re.match(r"^(\d+(?:\.\d+)*)", text)
        if m:
            level = len(m.group(1).removesuffix(".0").split("."))
        elif re.match(r"^(Figure|Table)\s", text):
            level = 2
        else:
            # 「Figures」「Tables」「Appendix A」の行。
            level = 1
        blocks.append(block("- " + md_escape(text), e, region.loc, level))
    if not entries:
        return [], []
    return [region], [make_unit(std, "toc", "toc", None, region, region.lines, blocks)]


BODY_HEAD = re.compile(r"^(\d+(?:\.\d+)*)\s*(?:\s(\S.*))?$")


def clause_key(num):
    return tuple(int(x) for x in num.removesuffix(".0").split("."))


def ipc_body(std, path, pages):
    """本文の最初のページから、箇条 1 を取り出す。箇条 2 の見出しで止める。

    箇条の見出しは、番号で始まる行のうち、次の三つを満たすものとする。
    - 番号の後が大文字で始まる見出しか、番号だけの行の次の行が大文字で始まる。
    - 前の行が文の終わり（. : ) など）か見出しの行であるか、表題の後に 2 個の空白を置いて
      本文が続く（本文の中の参照「see 1.3 Classification.」を除く）。
    - 番号が、前の見出しの番号より大きい（同じ番号の行は、前の見出しの続きとする）。
    """
    page = [(no, clean(raw)) for no, raw in pages[-1]]
    start = next(i for i, (no, t) in enumerate(page)
                 if re.match(r"^1(\.0)?\s*(SCOPE|GENERAL|General)?\s*$", t)
                 and (re.search(r"SCOPE|GENERAL|General", t)
                      or re.match(r"^SCOPE", page[i + 1][1])))
    body = [Line(no, t) for no, t in page[start:] if t]
    # 末尾の柱（ページ番号、版の記号、年月、著作権の行）を除く。
    while body and ipc_furniture(body[-1].text, std, page_numbers=True):
        body.pop()

    groups, prev_key, prev_text, prev_head = [], None, "", False
    for idx, ln in enumerate(body):
        m = BODY_HEAD.match(ln.text)
        head = False
        if m:
            nxt = body[idx + 1].text if idx + 1 < len(body) else ""
            titled = (m.group(2) and re.match(r"[A-Z‘“]", m.group(2))) or \
                     (not m.group(2) and re.match(r"[A-Z]", nxt))
            # 表題の後に 2 個の空白を置いて本文が続く行（「1.2 Purpose  This standard」）は、
            # 前の行が表のセルでも見出しとする。
            ends = prev_head or not prev_text or re.search(r"[.:;)”’\"]$", prev_text)                 or "  " in (m.group(2) or "")
            key = clause_key(m.group(1))
            if titled and ends and len(key) <= 6 and all(k < 100 for k in key):
                if key[0] >= 2:
                    break
                if prev_key is None or key > prev_key:
                    groups.append((".".join(map(str, key)), []))
                    prev_key = key
                head = True
        if not groups:
            groups.append(("1", []))
        groups[-1][1].append(ln)
        prev_text = ln.text
        prev_head = bool(head and "  " not in (m.group(2) or ""))

    # 「Definition of Terms」「Terms and Definitions」の箇条とその下位は、用語と定義にする。
    term_roots = [c for c, g in groups
                  if re.search(r"Definition of Terms|Terms and Definitions",
                               " ".join(ln.text for ln in g[:2]))]
    regions = {"scope": Region("scope", path, []), "terms": Region("terms", path, [])}
    units = []
    for clause, lines in groups:
        kind = "terms" if any(clause == r or clause.startswith(r + ".") for r in term_roots) \
            else "scope"
        regions[kind].lines += lines
        units.append(body_unit(std, clause, kind, regions[kind], lines))
    return [r for r in regions.values() if r.lines], units


def body_unit(std, clause, kind, reg, lines):
    """PDF の行を、段落と箇条にまとめる。行は折り返しのまま残す。"""
    blocks, cur = [], []

    def flush():
        if cur:
            blocks.append(block("\n".join(md_escape(ln.text) for ln in cur), list(cur),
                                reg.loc))
            cur.clear()

    rest = list(lines)
    if rest and BODY_HEAD.match(rest[0].text):
        # 見出し。番号だけの行（IPC-2611 などの形）は、次の行の表題とつなぐ。
        head = [rest.pop(0)]
        if re.match(r"^\d+(?:\.\d+)*$", head[0].text) and rest:
            head.append(rest.pop(0))
        text = " ".join(ln.text for ln in head)
        m = re.match(r"^(\d+(?:\.\d+)*)\s*(.*?)(?:\s{2,}(.*))?$", text)
        md = " ".join(x for x in m.groups()[:2] if x)
        if m.group(3):
            md += "\n\n" + md_escape(m.group(3))
        blocks.append(LBlock("### " + md, text, reg.loc, 1, loc_lines=[ln.no for ln in head]))
    for ln in rest:
        if re.match(r"^•\s*", ln.text):
            flush()
            body = re.sub(r"^•\s*", "", ln.text)
            blocks.append(LBlock("- " + md_escape(body), body, reg.loc, loc_lines=[ln.no]))
            continue
        cur.append(ln)
        if re.search(r"[.:]$", ln.text) and len(ln.text) < 100:
            flush()
    flush()
    return make_unit(std, clause, kind, clause, reg, lines, blocks)


# ---------------------------------------------------------------- 全体

def segment(std):
    files = source_files(std)
    regions, units = [], []
    pub = std["publisher"]
    if pub.startswith("ISO"):
        toc = [p for p in files if p.name.endswith("-contents.md")]
        previews = [p for p in files if re.search(r"-preview(-\d+)?\.md$", p.name)]
        for p in toc:
            r, u = iso_toc(std, p)
            regions += r
            units += u
        r, u = iso_preview(std, previews)
        regions += r
        units += u
    elif pub == "IEC":
        for p in files:
            if p.name.endswith("-webstore.md"):
                r, u = iec_abstract(std, p)
            elif p.name.endswith("-preview.txt"):
                r, u = iec_introduction(std, p)
            else:
                continue
            regions += r
            units += u
    elif pub == "IPC":
        for p in files:
            if p.name.endswith("-toc.txt"):
                pages = ipc_pages(p)
                r, u = ipc_toc(std, p, pages)
                regions += r
                units += u
                r, u = ipc_body(std, p, pages)
                regions += r
                units += u
    # 目次の後に、まえがき、適用範囲、用語の順に並べる。
    order = list(KINDS)
    units.sort(key=lambda u: (order.index(u.type), u.source, u.first))
    out = []
    for u in units:
        out += split_unit(u)
    return regions, out


def check_markdown(units):
    bad = 0
    for u in units:
        for b in u.blocks:
            if md_words(b.md) != b.words:
                bad += 1
                print(f"  md と原文の語数の差: {u.standard} {u.id}（md {md_words(b.md)}、"
                      f"原文 {b.words}）{b.plain[:60]}")
    print(f"markdown の語数: 差のあるブロック {bad} 件")
    return bad == 0


def write(units, out_dir):
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    # 前の実行の .md を消す。ユニットの ID が変わったときに、古いファイルが残らないようにする。
    for old in out_dir.rglob("*.md"):
        old.unlink()
    for d in sorted(out_dir.rglob("*"), key=lambda x: -len(x.parts)):
        if d.is_dir() and not any(d.iterdir()):
            d.rmdir()
    paths = [unit_path(out_dir, u) for u in units]
    dup = [p for p, n in Counter(paths).items() if n > 1]
    if dup:
        raise SystemExit(f"同じパスに複数のユニットがある: {dup[:5]}")
    # 購入した本文のユニットの .md は、md_ref_units.py が docs/md-ref/WAISO-JP/ の下に書く。
    # units.jsonl には、ほかのユニットと同じく 1 行を書く。
    files = [(u, p) for u, p in zip(units, paths) if not purchased(u)]
    with open(out_dir / "units.jsonl", "w", encoding="utf-8") as f:
        for u in units:
            rec = {"id": u.id, "standard": u.standard, "clause": u.clause, "kind": u.type,
                   "words": u.words, "source": f"{u.source}:{u.first}-{u.last}",
                   "text": u.text}
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    for u, p in files:
        p.parent.mkdir(parents=True, exist_ok=True)
        head = (f"<!-- id: {u.id} | standard: {u.standard} | kind: {u.type} | words: {u.words}"
                f" | source: {u.source} 行 {u.first}–{u.last} -->\n\n")
        p.write_text(head + u.text + "\n", encoding="utf-8")


def purchased(u):
    """購入した本文（.work/waiso-auth/purchased/text/）から作ったユニットか。"""
    return u.source.startswith(docs_mg_math.texts.PURCHASED_TEXT + "/")


def unit_path(out_dir, u):
    """{規格}/{ID の「#」を「-」にした名前}.md。訳文のディレクトリーを 2 階層に収める。"""
    return Path(out_dir, slug(u.standard), u.id.replace("#", "-") + ".md")


def unit_key(u):
    return f"{slug(u.standard)}/{u.id}"


def batches_of(units, limit):
    """同じ規格と同じ種類のユニットで、limit 語以内のバッチを組む。用語は規格ごとに 1 バッチにする。

    用語と定義の語数の和が limit を超える規格だけは、用語と定義を原文の順に複数のバッチに分ける。
    購入した本文のユニットは、同じ規格の試し読みのユニットと別のバッチにする。ISO/IEC/IEEE 24765 の
    試し読みのユニットのバッチの、ユニットと語数を変えないためである。
    """
    recs = [{"id": unit_key(u), "type": f"{u.standard}\t{u.type}" + ("\tpurchased" if purchased(u) else ""),
             "words": u.words} for u in units]
    out = []
    for b in make_batches(recs, limit):
        std, kind = b["type"].split("\t")[:2]
        out.append({"id": b["id"], "standard": std, "kind": kind, "words": b["words"],
                    "units": b["units"]})
    terms, words = Counter(), Counter()
    for b in out:
        if b["kind"] == "terms":
            terms[b["standard"]] += 1
            words[b["standard"]] += b["words"]
    over = [s for s, n in terms.items() if n > 1 and words[s] <= limit]
    if over:
        raise SystemExit(f"用語のユニットが 1 バッチに収まらない規格がある: {over}")
    for s, n in terms.items():
        if n > 1:
            print(f"  用語と定義が {limit:,} 語を超えるので、{n} バッチに分けた規格: {s}（{words[s]:,} 語）")
    return out


def collect(domains):
    """standards.tsv の規格、機械の規格（mechanical.py）、3 分野の規格（profiles.py）を全て分ける。

    3 分野の規格は、domains で選んだ分野だけを分ける。
    戻り値は、全てのユニット、範囲ごとの原文の語数、規格ごとの (規格の ID, 原文のファイルの数, ユニット)。
    機械の規格で、目次にあるのに本文に見つからなかった見出しは、ここで表示する。
    """
    with open(STANDARDS, encoding="utf-8", newline="") as f:
        stds = list(csv.DictReader(f, delimiter="\t"))
    # 機械の規格と 3 分野の規格の行は mechanical.py と profiles.py が、Docs、MG、Math の規格の行は
    # docs_mg_math.py が分ける。
    others = ("mechanical",) + profiles.DOMAINS
    groups = [(std["id"],) + segment(std) for std in stds
              if std["sources"].split("/")[0] not in others and not std["group"].startswith(docs_mg_math.GROUPS)]
    later = segment_group() + profiles.segment_group(domains) + docs_mg_math.segment_group()
    for sid, regions, units, missing in later:
        groups.append((sid, regions, [piece for u in units for piece in split_unit(u)]))
        for heading in missing:
            print(f"  本文に見つからない目次の見出し: {sid} {heading}")
    all_units, source_words, rows = [], Counter(), []
    for sid, regions, units in groups:
        for r in regions:
            source_words[r.loc] += r.words
        all_units += units
        rows.append((sid, len({r.file for r in regions}), units))
    return all_units, source_words, rows


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--out", default=str(OUT), help="出力先のディレクトリー")
    ap.add_argument("--max-words", type=int, default=4000, help="1 バッチの語数の上限")
    ap.add_argument("--profiles", nargs="*", default=list(profiles.DOMAINS),
                    help="分ける 3 分野の規格の分野（design、software、neuralware）。既定は 3 分野の全て")
    args = ap.parse_args()

    all_units, source_words, rows = collect(args.profiles)

    print("規格ごとのユニット")
    for sid, nfiles, units in rows:
        by = Counter()
        for u in units:
            by[u.type] += 1
        detail = "、".join(f"{KINDS[k]} {n}" for k, n in by.items())
        print(f"  {sid}: 原文 {nfiles} ファイル、{len(units)} ユニット、"
              f"{sum(u.words for u in units):,} 語（{detail or 'なし'}）")
    ok = report(all_units, source_words, "範囲")
    ok = check_markdown(all_units) and ok

    write(all_units, args.out)
    with open(STANDARDS, encoding="utf-8", newline="") as f:
        by_id = {s["id"]: s for s in csv.DictReader(f, delimiter="\t")}
    written = md_ref_units.write_all([u for u in all_units if purchased(u)], by_id)
    for sid, n in written.items():
        print(f"  購入した本文のユニット: {sid} {n} 個（docs/md-ref/WAISO-JP/{by_id[sid]['group']}/{slug(sid)}/）")
    batches = batches_of(all_units, args.max_words)
    out = Path(args.out) / "batches.json"
    out.write_text(json.dumps(batches, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"バッチ数: {len(batches)}")
    for k, name in KINDS.items():
        bs = [b for b in batches if b["kind"] == k]
        if bs:
            print(f"  {name}: {len(bs)} バッチ、{sum(b['words'] for b in bs):,} 語"
                  f"（最大 {max(b['words'] for b in bs):,} 語）")
    print(f"出力: {rel(args.out) if Path(args.out).resolve().is_relative_to(ROOT) else args.out}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
