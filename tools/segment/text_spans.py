"""PDF から pdftotext で抜き出した全文の原文から、決めた範囲だけを取り出してユニットにする。

Docs、MG、Math の規格の全文（ECSS、NASA、GAO、JCGM、OpenMath、ISO/IEC 専門業務用指針 第 2 部と、
購入した規格の本文）に使う。範囲は、目次、適用範囲、用語と定義と、検査と規則が根拠にする節である
（docs/waiso/translation.md「Docs、MG、Math の規格の訳す範囲」）。範囲は、ドキュメントごとに
docs_mg_math_texts.py の TextDoc に、始まりの行と終わりの行の正規表現で書く。
"""
import re
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

from fulltext import group_lines, head_block, page_lines, to_block, toc_entries
from waiso_units import LBlock, Line, Region, make_unit, md_escape

DASH_ITEM = re.compile(r"^-\s")
# 前後が空白の「\」。markdown の語数（waiso_units.md_words）は「\」を除いて数えるので、文字参照にする。
LONE_BACKSLASH = re.compile(r"(?<!\S)\\+(?!\S)")


@dataclass
class Span:
    """原文から取り出す 1 個の範囲。

    start と end は、範囲の始まりの行と、範囲の後の最初の行に合う正規表現の列である。列の正規表現は、続く
    行の全体に順に合う（「1」の行と「Scope」の行など）。end が空の範囲は、ファイルの終わりまで続く。
    each を書くと、範囲の中で each に合う行からも、ユニットが始まる。その ID は、each_id の「{}」に
    each の最初のグループを入れたものである。uid の「{}」には、start の最初の正規表現の最初のグループを入れる。
    each_from は、同じ ID の each の行が何回目に出たときからユニットを始めるかである。ASD-STE100 の各節は、
    節の頭に規則の一覧を置き、その後に規則ごとの説明を置く。一覧の行（1 回目）は節のユニットに残し、
    説明の行（2 回目）からユニットを始めるので、2 を書く。
    after は、範囲の始まりを探す行の位置の下限で、ほかの範囲の ID か「toc」を書く。既定では、目次の後から探す。
    table は、範囲が、左の列に見出しの語を持つ 2 列の表のときに真にする（table_lines）。
    """
    uid: str
    kind: str
    start: tuple
    end: tuple = ()
    each: str = ""
    each_id: str = "{}"
    each_from: int = 1
    after: str = "toc"
    table: bool = False


@dataclass
class TextDoc:
    """全文の原文 1 本の分け方。

    path は、リポジトリーのルートからのパスである。furniture は、ページの頭と足の繰り返しの行の正規表現で、
    行の全体に合う行を除く。目次を持つ原文では、spans の最初の範囲を目次（kind が toc）にする。
    column は、2 段組みの原文で右の段が始まる文字の位置である（fulltext.split_columns）。1 段組みの原文では 0 にする。
    edges は、ページの最初か最後の行にあるときだけ除く柱の正規表現である（fulltext.page_lines）。
    """
    std_id: str
    path: str
    furniture: list
    spans: list
    prefixes: list = field(default_factory=list)
    column: int = 0
    edges: list = field(default_factory=list)


def encoding_of(path):
    """原文のファイルの文字コード。UTF-8 で読めないファイルは、pdftotext が Windows-1252 で書いた。"""
    try:
        Path(path).read_bytes().decode("utf-8")
        return "utf-8"
    except UnicodeDecodeError:
        return "cp1252"


def as_tuple(patterns):
    return (patterns,) if isinstance(patterns, str) else tuple(patterns)


def find(lines, patterns, start):
    """start から後で、patterns の正規表現の列が続く行に順に合う最初の位置。見つからなければ None。"""
    rxs = [re.compile(p) for p in as_tuple(patterns)]
    for i in range(start, len(lines) - len(rxs) + 1):
        if all(rx.fullmatch(lines[i + k].text) for k, rx in enumerate(rxs)):
            return i
    return None


def span_bounds(doc, lines):
    """範囲ごとに、始まりの行の位置と、範囲の後の最初の行の位置を決める。見つからない範囲があれば止まる。"""
    bounds = {}
    for sp in doc.spans:
        low = bounds[sp.after][1] if sp.kind != "toc" and sp.after in bounds else 0
        first = find(lines, sp.start, low)
        if first is None:
            raise SystemExit(f"{doc.std_id} の範囲 {sp.uid} の始まりの行が見つからない: {sp.start}")
        stop = len(lines)
        if sp.end:
            stop = find(lines, sp.end, first + 1)
            if stop is None:
                raise SystemExit(f"{doc.std_id} の範囲 {sp.uid} の終わりの行が見つからない: {sp.end}")
        bounds[sp.uid] = (first, stop)
    return bounds


def span_id(fmt, pattern, text):
    m = re.fullmatch(pattern, text)
    return fmt.format(m.group(1)) if m and m.groups() and "{}" in fmt else fmt


def toc_unit(std, uid, reg, lines):
    """目次の見出しの行の後の行を、点線とページ番号を除いて 1 項目 1 行の箇条にする。"""
    entries, kept = toc_entries(lines[1:])
    kept = lines[:1] + kept
    reg.lines += kept
    blocks = [head_block(lines[:1], reg.loc)]
    blocks += [LBlock("- " + md_escape(text), text, reg.loc, 1, loc_lines=[ln.no]) for text, ln in entries]
    return make_unit(std, uid, "toc", None, reg, kept, blocks)


def body_unit(std, uid, kind, reg, lines, n_head=1):
    """範囲の行を 1 個のユニットにする。最初の n_head 行は見出しにし、ほかの行は段落と箇条にまとめる。

    箇条の番号が uid の下位の行（uid が 5.2 なら 5.2.1 など）は、小見出しの深さを持つ。
    1,500 語を超えるユニットは、common.split_long がこの深さで分ける。
    「- 」で始まる行は、「•」で始まる行と同じく箇条にする。どちらの記号も、原文の語数に数えない
    （waiso_units.source_words）。
    """
    lines = [Line(ln.no, "•" + ln.text[1:]) if DASH_ITEM.match(ln.text) else ln for ln in lines]
    reg.lines += lines
    blocks = [head_block(lines[:n_head], reg.loc)]
    blocks += [to_block(g, reg.loc) for g in group_lines(lines[n_head:], uid, "decimal")]
    for b in blocks:
        b.md = LONE_BACKSLASH.sub(lambda m: "&#92;" * len(m.group()), b.md)
    clause = uid if re.match(r"^[\dA-Z]", uid) else None
    return make_unit(std, uid, kind, clause, reg, lines, blocks)


def span_units(std, sp, reg, lines):
    """範囲を、each の行で区切ってユニットにする。"""
    n_start = len(as_tuple(sp.start))
    groups = [(span_id(sp.uid, as_tuple(sp.start)[0], lines[0].text), n_start, [])]
    seen = Counter()
    for k, ln in enumerate(lines):
        if k >= n_start and sp.each and re.fullmatch(sp.each, ln.text):
            uid = span_id(sp.each_id, sp.each, ln.text)
            seen[uid] += 1
            if seen[uid] >= sp.each_from:
                groups.append((uid, 1, []))
        groups[-1][2].append(ln)
    return [body_unit(std, uid, sp.kind, reg, group, n) for uid, n, group in groups]


# 2 列の表の行の、左の列の見出しの語と、右の列の文の間の 2 個以上の空白。
TABLE_GAP = re.compile(r"(\S.*?)\s{2,}(\S.*)")
# 左の列の見出しの語の、最大の文字の数。ISO/IEC 専門業務用指針 第 2 部の表 B.1 の最も長い見出しの行は 22 字である。
TABLE_LABEL = 24


def raw_texts(path, encoding):
    """原文のファイルの、行番号から、正規化する前の行の文字への対応。改ページ文字の後の部分を使う。"""
    text = Path(path).read_text(encoding=encoding)
    return {no: line.split("\f")[-1] for no, line in enumerate(text.split("\n"), 1)}


def table_lines(lines, raw):
    """左の列に見出しの語を持つ 2 列の表の行を、行ごとに、見出しの語の行と、右の列の文の行に並べ替える。

    pdftotext の -layout は、左の列の見出しの語と右の列の文を、同じ行に書く。そのままでは、見出しの語が
    右の列の文の途中に入る（表 B.1 の「Symbol for expressing logarithm」）。そこで、表の 1 行（空の行で
    区切った行の列）ごとに、左の列の語を 1 行にまとめて先に置き、右の列の文の行をその後に置く。
    左の列の語を持つ行は、正規化する前の行が字下げされていない行である。そのうち、2 個以上の空白の前が
    TABLE_LABEL 字以内の行は、見出しの語と右の列の文に分ける。空白のない TABLE_LABEL 字以内の行は、
    見出しの語だけの行である。字下げされた行と、ほかの行は、右の列の文の行である。語は増えも減りもしない。
    """
    out, labels, rights, prev = [], [], [], None

    def flush():
        if labels:
            out.append(Line(labels[0].no, " ".join(ln.text for ln in labels)))
        out.extend(rights)

    for ln in lines:
        if prev is not None and any(not raw.get(no, "").strip() for no in range(prev + 1, ln.no)):
            flush()
            labels, rights = [], []
        prev = ln.no
        flush_left = not raw.get(ln.no, " ")[:1].isspace()
        m = TABLE_GAP.fullmatch(ln.text)
        if flush_left and m and len(m.group(1)) <= TABLE_LABEL:
            labels.append(Line(ln.no, m.group(1)))
            rights.append(Line(ln.no, m.group(2)))
        elif flush_left and len(ln.text) <= TABLE_LABEL:
            labels.append(ln)
        else:
            rights.append(ln)
    flush()
    return out


def segment_text(doc, root):
    """全文の原文 1 本から、範囲を取り出してユニットにする。戻り値は (範囲の列, ユニットの列)。

    範囲が重なれば止まる。1 行が 2 個のユニットに入ると、検査項目「ファイルの対応」が成り立たないからである。
    """
    path = Path(root, doc.path)
    lines = page_lines(path, doc.furniture, doc.prefixes, True, encoding_of(path), doc.column, doc.edges)
    bounds = span_bounds(doc, lines)
    used = {}
    for sp in doc.spans:
        for i in range(*bounds[sp.uid]):
            if i in used:
                raise SystemExit(f"{doc.std_id} の範囲 {used[i]} と {sp.uid} が重なる: 行 {lines[i].no}")
            used[i] = sp.uid
    std = {"id": doc.std_id}
    regions, units = {}, []
    for sp in doc.spans:
        first, stop = bounds[sp.uid]
        reg = regions.setdefault(sp.kind, Region(sp.kind, path, []))
        part = lines[first:stop]
        if sp.table:
            part = table_lines(part, raw_texts(path, encoding_of(path)))
        if sp.kind == "toc":
            units.append(toc_unit(std, sp.uid, reg, part))
        else:
            units += span_units(std, sp, reg, part)
    for u in units:
        # 2 段組みの原文では、右の段の行が左の段の行の後に並ぶので、行番号が原文の順にならない。
        nos = [no for b in u.blocks for no in b.loc_lines]
        u.first, u.last = min(nos), max(nos)
    return list(regions.values()), units
