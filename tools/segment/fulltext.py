"""PDF から pdftotext で抜き出した全文の原文を、箇条の見出しでユニットに分ける。

NASA-STD-7009B、FDA のガイダンス、CAx-IF の推奨手順に使う。ドキュメントごとの違い（ページの頭と足の行、
前付けの見出し、箇条の番号の形）は、mechanical.py の FullTextDoc に書く。分け方は
tools/segment/README.md の「機械の規格」の節にある。
"""
import re
from dataclasses import dataclass, field
from pathlib import Path

from waiso_units import LBlock, Line, Region, clean, make_unit, md_escape, slug

# 箇条書きの記号に当たる私用領域の文字。どちらも「•」にそろえる。
PRIVATE_BULLETS = {"": "•", "": "•"}
# ゼロ幅の空白。HTML の写しの語の中にあり、語の区切りではない。
ZERO_WIDTH = re.compile("[​﻿]")
PAGE_NUMBER = re.compile(r"^(?:\d{1,3}|[ivxlc]+)$")
# 目次の点線と、その後のページ番号。点線は「....」と「. . . .」の 2 通りがある。
TOC_LEADER = re.compile(r"(?:\s*\.){3,}\s*(?:\d{1,3}|[ivxlc]+)?(?=\s|$)")
# 目次の項目の始まり。番号、付録、図と表の項目、一覧の見出しで始まる。
TOC_ENTRY_START = re.compile(
    r"^(?:\d+(?:\.\d+)*\.?\s|[A-Z](?:\.\d+)+\s|[IVX]+\.\s|[A-Z]\.\s|\(\d+\)\s"
    r"|(?:Subject Matter )?(?:Annex|ANNEX|Appendix|APPENDIX)\s|Figure\s|Table\s|LIST OF\s|List of\s)")
NUMBER_ONLY = re.compile(r"^(?:\d+(?:[.-]\d+)*|[IVX]+|[A-Z])$")
APPENDIX_HEAD = re.compile(r"^(?:Subject Matter )?(APPENDIX|Appendix|ANNEX|Annex)\s+([A-Z]|\d+|[IVX]+)\b")
DECIMAL_HEAD = re.compile(r"^((?:\d+|[A-Z])(?:\.\d+)*)\.?\s+(\S.*)$")
DECIMAL_SUB = re.compile(r"^((?:\d+|[A-Z])(?:\.\d+)+)\.?\s+(\S.*)$")
FDA_ROMAN = re.compile(r"^([IVX]+)\.\s+[A-Z]")
FDA_LETTER = re.compile(r"^([A-H])[.,]\s+[A-Z]")
FDA_PAREN = re.compile(r"^\((\d+)\)\s+\S")
SENTENCE_END = re.compile(r"[.:;?!]$")
# split_long が最後に使う切れ目。小見出しのない長い箇条は、段落の境目で分ける。
PARAGRAPH_LEVEL = 9


@dataclass
class FullTextDoc:
    """全文の原文 1 本の分け方。

    furniture はページの頭と足の繰り返しの行の正規表現で、行の全体に合う行を除く。
    front は前付けの (種類, ID, 始まりの行の正規表現) の列で、原文の順に並べる。最初の印の前は表紙にする。
    body_start は本文の最初の行（ドキュメントの表題など）で、空のときは first_heading と同じにする。
    first_heading は本文の最初の見出しの行、scheme は箇条の番号の形（decimal か fda）である。
    terms は、用語と定義の種類にするユニットの ID と、その下位の ID の頭である。
    missing_toc_headings は、pdftotext の抜き出しで目次から落ちた見出しで、{前の見出し: [落ちた見出し]} の形にする。
    prefixes は、本文の行の頭につながった柱の正規表現で、行の頭から除く。
    page_numbers は、ページの最後の行のページ番号を除くかである。
    """
    std_id: str
    path: str
    furniture: list
    front: list
    first_heading: str
    body_start: str = ""
    scheme: str = "decimal"
    terms: tuple = ()
    missing_toc_headings: dict = field(default_factory=dict)
    prefixes: list = field(default_factory=list)
    page_numbers: bool = True


@dataclass
class Section:
    """ユニットにする前の行の並び。pre は見出しの前の行、head は見出しの行、rest はその後の行。

    目次では、entries に toc_entries() で分けた項目を持ち、rest には点線とページ番号を除いた行を持つ。
    """
    uid: str
    kind: str
    head: list
    rest: list
    pre: list = field(default_factory=list)
    entries: list = field(default_factory=list)
    title: str = ""

    @property
    def lines(self):
        return self.pre + self.head + self.rest


def normalize(text):
    """全文の原文の 1 行を正規化する。clean() に加えて、私用領域の箇条の記号とゼロ幅の空白を直す。"""
    for k, v in PRIVATE_BULLETS.items():
        text = text.replace(k, v)
    return clean(ZERO_WIDTH.sub("", text))


def page_lines(path, furniture, prefixes=(), page_numbers=True, encoding="utf-8", column=0, edges=()):
    """改ページ文字でページに分け、柱とページ番号の行を除いた行を返す。

    encoding は原文のファイルの文字コードである。pdftotext が Windows-1252 で書いたファイルがある。

    furniture に合う行は、ページのどこにあっても除く。prefixes に合う行の頭は除く。
    edges に合う行は、furniture を除いた後のページの最初か最後にあるときだけ除く。節の名前とページ番号を
    並べた柱（「4.2 Definitions of terms  7」）は、本文の目次の項目と同じ形なので、ページの端の行に限って除く。
    page_numbers が真のとき、柱を除いた後のページの最後の行が数字かローマ数字だけなら除く。
    column が 0 でないときは、2 段組みの原文として読む。各ページの行を column の文字の位置で
    左の段と右の段に分け、左の段の行の後に右の段の行を並べる（split_columns）。
    """
    pats = [re.compile(p) for p in furniture]
    ends = [re.compile(p) for p in edges]
    heads = [re.compile(p + r"\s+") for p in prefixes]
    out = []
    for page in raw_pages(Path(path).read_text(encoding=encoding)):
        if column:
            # 段に分ける前に、ページの全幅にわたる柱（使用許諾の行など）を除く。分けた後では、柱の行の右の部分が
            # 右の段の行として残る。
            page = split_columns([(no, t) for no, t in page if not any(p.fullmatch(normalize(t)) for p in pats)],
                                 column)
        kept = []
        for no, part in page:
            t = normalize(part)
            for head in heads:
                t = head.sub("", t, count=1) if head.match(t) else t
            if t and not any(p.fullmatch(t) for p in pats):
                kept.append(Line(no, t))
        while kept and any(e.fullmatch(kept[0].text) for e in ends):
            kept = kept[1:]
        while kept and any(e.fullmatch(kept[-1].text) for e in ends):
            kept = kept[:-1]
        out += _strip_page(kept, page_numbers)
    return out


def raw_pages(text):
    """改ページ文字でページに分ける。戻り値は、ページごとの (行番号, 行の文字) の列である。

    改ページ文字は行の途中にもある。その行は、改ページ文字の前と後で別のページに入る。
    """
    pages, page = [], []
    for no, line in enumerate(text.split("\n"), 1):
        for k, part in enumerate(line.split("\f")):
            if k > 0:
                pages.append(page)
                page = []
            page.append((no, part))
    return pages + [page]


def split_columns(page, column):
    """2 段組みのページの行を、左の段の行と右の段の行に分ける。

    2 段組みでないページは、そのまま返す。2 段組みのページでは、行を column の位置で切る。column の直前の文字が空白でないとき（左の段の語が column を越えるとき）は、
    column より前の、最も近い 2 個以上の空白の位置で切る。戻り値は、左の段の行の後に右の段の行を
    並べた列である。行番号は、元の行の番号のままである。
    """
    long = [t for _, t in page if len(t.rstrip()) > column]
    gaps = [t for t in long if not t[column - 4:column].strip()]
    if not long or len(gaps) * 4 < len(long):
        # 1 段組みのページ（まえがき、目次など）。4 個以上の空白が column の前に続く行が、column より長い行の
        # 4 分の 1 に満たない。
        return page
    left, right = [], []
    for no, text in page:
        cut = column
        if len(text) > column and not text[column - 1].isspace():
            gaps = [m.end() for m in re.finditer(r"\s{2,}", text[:column])]
            cut = gaps[-1] if gaps else len(text)
        left.append((no, text[:cut]))
        right.append((no, text[cut:]))
    return left + right


def _strip_page(page, page_numbers):
    if page_numbers and page and PAGE_NUMBER.fullmatch(page[-1].text):
        return page[:-1]
    return page


def split_sections(doc, lines):
    """前付け（表紙、履歴、まえがき、目次）と本文の境目を、doc.front と doc.first_heading で探す。"""
    marks, pos = [], 0
    for kind, uid, pattern in doc.front:
        pos = _find(lines, pattern, pos)
        marks.append((pos, kind, uid))
    body = _find(lines, doc.body_start or doc.first_heading, pos + 1)
    sections = [Section("cover", "cover", [], lines[:marks[0][0]])]
    for (start, kind, uid), (end, _, _) in zip(marks, marks[1:] + [(body, None, None)]):
        sections.append(Section(uid, kind, lines[start:start + 1], lines[start + 1:end]))
    return sections, lines[body:]


def _find(lines, pattern, start):
    rx = re.compile(pattern)
    for i in range(start, len(lines)):
        if rx.fullmatch(lines[i].text):
            return i
    raise SystemExit(f"見出しが見つからない: {pattern}")


def toc_entries(lines):
    """目次の行を項目に分ける。点線とページ番号で区切り、折り返した表題は前の項目につなぐ。

    戻り値は (項目の文字, 行) の列と、点線とページ番号を除いた行の列である。
    """
    entries, kept, is_open = [], [], False
    for ln in lines:
        pieces = TOC_LEADER.split(ln.text)
        closed_last = len(pieces) > 1 and not pieces[-1].strip()
        pieces = [p.strip() for p in pieces if p.strip()]
        if not pieces:
            is_open = False
            continue
        kept.append(Line(ln.no, " ".join(pieces)))
        for k, piece in enumerate(pieces):
            if is_open and _continues(entries[-1][0], piece):
                entries[-1] = (entries[-1][0] + " " + piece, entries[-1][1])
            elif entries and NUMBER_ONLY.fullmatch(entries[-1][0]) and not NUMBER_ONLY.fullmatch(piece):
                entries[-1] = (entries[-1][0] + " " + piece, entries[-1][1])
            else:
                entries.append((piece, ln))
            is_open = k == len(pieces) - 1 and not closed_last
    return entries, kept


def _continues(prev, piece):
    """点線で閉じていない前の項目に、この文字が表題の折り返しとして続くか。"""
    if NUMBER_ONLY.fullmatch(piece) or TOC_ENTRY_START.match(piece):
        return False
    return piece[:1].islower() or len(prev) > 40


# ---------------------------------------------------------------- 本文の見出し

def toc_headings(doc, entries):
    """目次の項目のうち、本文の最初の見出しから、図と表の一覧の前までを、ユニットの見出しにする。"""
    texts = [t for t, _ in entries]
    first = re.compile(doc.first_heading)
    start = next(i for i, t in enumerate(texts) if first.fullmatch(t))
    out = []
    for t in texts[start:]:
        if re.match(r"^(?:LIST OF|List of|Figures$|Tables$|Document History$|Figure\s|Table\s)", t):
            break
        out.append(t)
        out += doc.missing_toc_headings.get(t, [])
    return out


def norm(text):
    """見出しを比べるための形。大文字と小文字、ダッシュと引用符の違い、空白の数を無視する。"""
    text = re.sub("[–—]", "-", text.lower())
    text = re.sub("[‘’“”]", "'", text)
    return " ".join(text.split())


def heading_match(body, i, heading):
    """body[i] から始まる行が見出しに合えば、見出しの行数（1 か 2）を返す。合わなければ 0。

    番号のある見出しは、同じ行に本文が続いてもよい（FDA の「A. Details SQA ensures」）。
    表題が次の行に折り返した見出しは、2 行をつないで比べる。
    """
    n, k = norm(body[i].text), norm(heading)
    numbered = _numbered(heading)
    if n == k or (numbered and n.startswith(k + " ")):
        return 1
    if i + 1 < len(body) and k.startswith(n + " "):
        n2 = n + " " + norm(body[i + 1].text)
        if n2 == k or (numbered and n2.startswith(k + " ")):
            return 2
    return 0


def _numbered(heading):
    return bool(APPENDIX_HEAD.match(heading) or DECIMAL_HEAD.match(heading)
                or FDA_ROMAN.match(heading) or FDA_PAREN.match(heading))


def find_headings(body, headings):
    """目次の順に、本文の中の見出しの行を探す。目次の項目が本文に見つからないときは、3 項目まで
    飛ばして次を探す。戻り値は (行の位置, 見出し, 見出しの行数) の列と、見つからなかった見出しである。"""
    found, pos, i = [], 0, 0
    while i < len(body) and pos < len(headings):
        hit = None
        for q in range(pos, min(pos + 4, len(headings))):
            n = heading_match(body, i, headings[q])
            if n:
                hit = (q, n)
                break
        if hit:
            found.append((i, headings[hit[0]], hit[1]))
            pos = hit[0] + 1
            i += hit[1]
        else:
            i += 1
    seen = {h for _, h, _ in found}
    return found, [h for h in headings if h not in seen]


def heading_id(text, scheme, ctx):
    """見出しからユニットの ID を作る。番号のない見出しは、表題を英小文字とハイフンにする。

    FDA の形では、A. と (1) の ID に、上の箇条の番号を付ける（VI.A、VI.A.1）。ctx は上の箇条の番号を持つ。
    """
    m = APPENDIX_HEAD.match(text)
    if m:
        return f"{m.group(1).lower()}-{m.group(2).lower()}"
    if scheme == "fda":
        if FDA_ROMAN.match(text):
            ctx["roman"], ctx["letter"] = FDA_ROMAN.match(text).group(1), None
            return ctx["roman"]
        m = re.match(r"^([A-Z])\.\s", text)
        if m:
            ctx["letter"] = m.group(1)
            return f"{ctx['roman']}.{ctx['letter']}"
        m = FDA_PAREN.match(text)
        if m:
            return f"{ctx['roman']}.{ctx['letter']}.{m.group(1)}"
    elif DECIMAL_HEAD.match(text):
        return DECIMAL_HEAD.match(text).group(1)
    return slug(text)


def body_sections(doc, body, headings):
    """本文を、目次の見出しの行で区切る。最初の見出しの前の行（ドキュメントの表題など）は、最初のユニットに入れる。"""
    found, missing = find_headings(body, headings)
    if not found:
        return [Section("body", "body", [], body)], missing
    sections, ctx = [], {}
    ends = [i for i, _, _ in found[1:]] + [len(body)]
    for (i, text, n), end in zip(found, ends):
        uid = heading_id(text, doc.scheme, ctx)
        kind = "terms" if any(uid == r or uid.startswith(r + ".") for r in doc.terms) else "body"
        sections.append(Section(uid, kind, body[i:i + n], body[i + n:end], title=text))
    sections[0].pre = body[:found[0][0]]
    return sections, missing


# ---------------------------------------------------------------- ブロック

def sub_level(text, label, scheme):
    """箇条の中の小見出しか番号付きの段落なら、その深さを返す。split_long はこの深さで切る。"""
    if scheme == "fda":
        for level, rx in ((2, FDA_ROMAN), (3, FDA_LETTER), (4, FDA_PAREN)):
            if rx.match(text):
                return level
        return 0
    m = DECIMAL_SUB.match(text)
    if m and label and m.group(1).startswith(label + "."):
        return m.group(1).count(".") + 1
    return 0


def heading_like(text):
    """小見出しとして markdown の見出しにする行か。短く、文の終わりの記号で終わらない行に限る。"""
    m = DECIMAL_SUB.match(text)
    return bool(m and len(text) <= 100 and not SENTENCE_END.search(text) and m.group(2)[:1].isupper())


def group_lines(lines, label, scheme):
    """行を段落と箇条にまとめる。小文字で始まる行は、文の終わりで終わらない前の段落の続きにする。

    戻り値は (形, 深さ, 行の列) の列で、形は para、bullet、sub（小見出し）のどれかである。
    """
    groups = []
    for ln in lines:
        t = ln.text
        level = sub_level(t, label, scheme)
        if t.startswith("•"):
            groups.append(["bullet", PARAGRAPH_LEVEL, [ln]])
        elif level:
            groups.append(["sub" if heading_like(t) else "para", level, [ln]])
        elif groups and groups[-1][0] != "sub" and t[:1].islower() \
                and not SENTENCE_END.search(groups[-1][2][-1].text):
            groups[-1][2].append(ln)
        else:
            groups.append(["para", PARAGRAPH_LEVEL, [ln]])
    return groups


def head_block(head, loc, title=""):
    """見出しの行を markdown の見出しにする。見出しの後に同じ行で本文が続くときは、本文を段落にする。

    title は目次の見出しで、見出しの語数を決める。空のときは、行の全体を見出しにする。
    """
    text = " ".join(ln.text for ln in head)
    tokens = text.split()
    n = len(title.split()) if title else len(tokens)
    md = "### " + " ".join(tokens[:n])
    if tokens[n:]:
        md += "\n\n" + md_escape(" ".join(tokens[n:]))
    return LBlock(md, text, loc, 1, loc_lines=[ln.no for ln in head])


def section_blocks(sec, loc, scheme):
    label = sec.uid if scheme == "decimal" else ""
    m = APPENDIX_HEAD.match(sec.head[0].text) if sec.head else None
    if m:
        label = m.group(2)
    blocks = [to_block(g, loc) for g in group_lines(sec.pre, label, scheme)]
    if sec.head:
        blocks.append(head_block(sec.head, loc, sec.title))
    blocks += [to_block(g, loc) for g in group_lines(sec.rest, label, scheme)]
    return blocks


def to_block(group, loc):
    shape, level, lines = group
    nos = [ln.no for ln in lines]
    if shape == "bullet":
        body = re.sub(r"^•\s*", "", " ".join(ln.text for ln in lines))
        return LBlock("- " + md_escape(body), body, loc, level, loc_lines=nos)
    plain = " ".join(ln.text for ln in lines)
    if shape == "sub":
        return LBlock("#### " + plain, plain, loc, level, loc_lines=nos)
    md = "\n".join(md_escape(ln.text) for ln in lines)
    return LBlock(md, plain, loc, level, loc_lines=nos)


def toc_blocks(sec, loc):
    """目次を 1 項目 1 行の箇条にする。最上位の項目（番号が 1 段の箇条、付録、一覧）は深さ 1 にする。"""
    blocks = [head_block(sec.head, loc)]
    for text, ln in sec.entries:
        top = re.match(r"^(?:\d+\.?\s|[IVX]+\.\s|(?:Subject Matter )?(?:Annex|ANNEX|Appendix|APPENDIX)\s"
                       r"|LIST OF|List of|Figures$|Tables$)", text) or not TOC_ENTRY_START.match(text)
        blocks.append(LBlock("- " + md_escape(text), text, loc, 1 if top else 2, loc_lines=[ln.no]))
    return blocks


# ---------------------------------------------------------------- 全体

def segment_fulltext(doc, sources):
    """全文の原文 1 本を分ける。戻り値は (範囲の列, ユニットの列, 本文に見つからなかった目次の見出し)。"""
    path = Path(sources, doc.path)
    lines = page_lines(path, doc.furniture, doc.prefixes, doc.page_numbers)
    front, body = split_sections(doc, lines)
    toc = next(s for s in front if s.kind == "toc")
    toc.entries, toc.rest = toc_entries(toc.rest)
    sections, missing = body_sections(doc, body, toc_headings(doc, toc.entries))
    std = {"id": doc.std_id}
    regions, units = {}, []
    for sec in front + sections:
        if not sec.lines:
            continue
        reg = regions.setdefault(sec.kind, Region(sec.kind, path, []))
        reg.lines += sec.lines
        blocks = toc_blocks(sec, reg.loc) if sec.kind == "toc" else section_blocks(sec, reg.loc, doc.scheme)
        clause = sec.uid if sec.kind in ("body", "terms") else None
        units.append(make_unit(std, sec.uid, sec.kind, clause, reg, sec.lines, blocks))
    return list(regions.values()), units, missing
