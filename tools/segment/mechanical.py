"""機械の規格（docs/sources/standards/mechanical/ の下）の原文を、ユニットに分ける。

standards.py が、電子回路とドキュメントの規格の後に呼ぶ。原文の形は次の四つで、形ごとに分け方が違う。

- PDF の全文（NASA、FDA、CAx-IF）：fulltext.py で、目次に載った見出しで分ける。
- ISO のプレビューとカタログのページの写し（.md）：目次、まえがきの変更点、適用範囲、用語と定義、概要。
- 販売ページの写し（ASME、NAFEMS）：概要と目次。
- 目次だけの PDF（ASME）：目次。

分け方の詳細と、訳さない原文は、tools/segment/README.md の「機械の規格」の節にある。
"""
import re
from dataclasses import dataclass
from pathlib import Path

from fulltext import FullTextDoc, normalize, page_lines, segment_fulltext, toc_entries
from waiso_units import KINDS, LBlock, Line, ROOT, Region, block, make_unit, md_escape

SOURCES = ROOT / "docs/sources/standards/mechanical"

# CAx-IF の推奨手順の各ページの足。著作権の行と、サイトのアドレスの行である。
CAXIF_FOOTER = [r"© CAx Interoperability Forum.*", r"© CAx Implementor Forum",
                r"https?://www\.(?:mbx-if|cax-if)\.(?:org|de)/?",
                r"www\.mbx-if\.de – www\.mbx-if\.eu – www\.mbx-if\.org"]

FULLTEXT = [
    # NASA-STD-7009B Standard for Models and Simulations。抜き出した文字にページ番号がない。
    FullTextDoc(
        "NASA-STD-7009B", "simulation/nasa-2024-nasa-std-7009b-models-simulations.txt",
        furniture=[r"NASA-STD-7009B"],
        front=[("history", "history", r"DOCUMENT HISTORY LOG"), ("foreword", "foreword", r"FOREWORD"),
               ("toc", "toc", r"TABLE OF CONTENTS")],
        first_heading=r"1\. SCOPE", body_start=r"STANDARD FOR MODELS AND SIMULATIONS",
        terms=("3",), missing_toc_headings={"1.2 Applicability": ["1.3 Tailoring"]}, page_numbers=False),
    # FDA 2016 Reporting of Computational Modeling Studies in Medical Device Submissions
    FullTextDoc(
        "FDA-2013-D-1530", "simulation/fda-2016-fda-2013-d-1530-reporting-cms.txt",
        furniture=[r"Contains Nonbinding Recommendations"],
        prefixes=[r"Contains Nonbinding Recommendations"],
        front=[("foreword", "preface", r"Preface"), ("toc", "toc", r"Table of Contents")],
        first_heading=r"Introduction",
        body_start=r"Reporting of Computational Modeling Studies in Medical Device",
        scheme="fda", terms=("glossary",)),
    # FDA 2023 Assessing the Credibility of Computational Modeling and Simulation in Medical Device
    # Submissions
    FullTextDoc(
        "FDA-2021-D-0980", "simulation/fda-2023-fda-2021-d-0980-credibility-cms.txt",
        furniture=[r"Contains Nonbinding Recommendations"],
        prefixes=[r"Contains Nonbinding Recommendations"],
        front=[("foreword", "preface", r"Preface"), ("toc", "toc", r"Table of Contents")],
        first_heading=r"I\. Introduction",
        body_start=r"Assessing the Credibility of Computational Modeling and Simulation in Medical Device",
        scheme="fda", terms=("IV",)),
    # Recommended Practices for the Representation and Presentation of Product Manufacturing
    # Information (PMI) (AP242)
    FullTextDoc(
        "CAx-IF PMI 4.1", "product-data/caxif-2024-pmi-v41-ap242.txt",
        furniture=[r"CAx-IF Recommended Practices Representation and Presentation .* Version 4\.1, .*"]
        + CAXIF_FOOTER,
        front=[("history", "history", r"Document History"), ("toc", "toc", r"Contents")],
        first_heading=r"1 Introduction", terms=("annex-b", "B")),
    # Recommended Practices for Geometric and Assembly Validation Properties
    FullTextDoc(
        "CAx-IF GVP 4.6", "product-data/caxif-2023-gvp-v46-validation-properties.txt",
        furniture=[r"CAx-IF Recommended Practices Geometric and Assembly .* Version 4\.6, .*"]
        + CAXIF_FOOTER,
        front=[("toc", "toc", r"Table of Contents"), ("history", "history", r"Document History")],
        first_heading=r"1 Introduction"),
    # Recommended Practices for PMI Polyline Presentation (AP203/AP214)
    FullTextDoc(
        "CAx-IF Polyline 2.3", "product-data/caxif-2014-polyline-v23-ap203-ap214.txt",
        furniture=[r"CAx-IF Recommended Practices PMI Polyline Presentation .* Version 2\.3, .*"]
        + CAXIF_FOOTER,
        front=[("toc", "toc", r"Table of Contents"), ("history", "history", r"Document History")],
        first_heading=r"1 Introduction", terms=("annex-b", "B"),
        missing_toc_headings={"2 Scope": ["3 Document Identification"]}),
    # CAx-IF Recommended Practices for PMI Unicode String Specifications
    FullTextDoc(
        "CAx-IF Unicode String 1.0", "product-data/caxif-2023-unicode-v10-pmi-strings.txt",
        furniture=[r"CAx-IF Recommended Practices PMI Unicode String Specifications Version 1\.0, .*"]
        + CAXIF_FOOTER,
        front=[("toc", "toc", r"Contents")],
        first_heading=r"1 Introduction", terms=("3.6",)),
]


# ---------------------------------------------------------------- 販売ページと目次だけの PDF

@dataclass
class SalesPage:
    """販売ページの写し 1 本の分け方。

    概要は、abstract_end に合う行の前で、abstract_after に合う最後の行の次の行から始まる。
    目次は、toc_after に合う行の次の行から、toc_end に合う行の前までで、skip に合う行を除く。
    """
    std_id: str
    path: str
    abstract_after: str
    abstract_end: str
    toc_after: str = ""
    toc_end: str = ""
    skip: tuple = ()


# ASME の販売ページの説明の終わり。安定保守の文は、取得した HTML では表示されない（simulation の README）。
ASME_END = (r"(?:Click here|Table of Contents|This standard has been placed on stabilized maintenance\..*"
            r"|About ASME Digital Books.*)")

SALES = [
    # Verification, Validation, and Uncertainty Quantification Terminology in Computational Modeling
    # and Simulation
    SalesPage("ASME VVUQ 1", "simulation/asme-2022-vvuq-1-sales.md", r"Description|\$\d+", ASME_END),
    # Standard for Verification and Validation in Computational Solid Mechanics
    SalesPage("ASME V&V 10", "simulation/asme-2019-vv-10-sales.md", r"Description|\$\d+", ASME_END),
    # Standard for Verification and Validation in Computational Fluid Dynamics and Heat Transfer
    SalesPage("ASME V&V 20", "simulation/asme-2009-vv-20-sales.md", r"Description|\$\d+", ASME_END),
    # Assessing Credibility of Computational Modeling through Verification and Validation:
    # Application to Medical Devices
    SalesPage("ASME V&V 40", "simulation/asme-2018-vv-40-sales.md", r"Description|\$\d+", ASME_END),
    # Engineering Simulation Quality Management Standard
    SalesPage("NAFEMS ESQMS:01", "simulation/nafems-2020-esqms-01-sales.md",
              r"Engineering Simulation Quality Management Standard", r"Contents",
              toc_after=r"Contents", toc_end=r"Document Details", skip=(r"\d+",)),
]

# 目次だけの PDF。(規格, ファイル) の組で、規格の ID は SALES と同じにする。
TOC_PDFS = [
    ("ASME V&V 20", "simulation/asme-2009-vv-20-toc.txt"),
    ("ASME VVUQ 10.2", "simulation/asme-2021-vvuq-10-2-toc.txt"),
]


def text_block_lines(path):
    """販売ページの写しの、```text のブロックの中の行。"""
    out, inside = [], False
    for no, raw in enumerate(Path(path).read_text(encoding="utf-8").split("\n"), 1):
        if raw.startswith("```"):
            inside = raw.startswith("```text")
            continue
        t = normalize(raw)
        if inside and t:
            out.append(Line(no, t))
    return out


def find_line(lines, pattern, start=0, last_before=None):
    """pattern に行の全体が合う最初の行の位置。last_before を渡すと、その位置より前の最後の行を返す。"""
    rx = re.compile(pattern)
    hits = [i for i in range(start, last_before if last_before is not None else len(lines))
            if rx.fullmatch(lines[i].text)]
    if not hits:
        raise SystemExit(f"行が見つからない: {pattern}")
    return hits[-1] if last_before is not None else hits[0]


def joined_blocks(lines, loc):
    """1 行を 1 段落にする。小文字か句読点で始まる行は、リンクで折れた行なので前の段落につなぐ。"""
    groups = []
    for ln in lines:
        if groups and re.match(r"^[a-z.,;:)]", ln.text):
            groups[-1].append(ln)
        else:
            groups.append([ln])
    return [block("\n".join(md_escape(ln.text) for ln in g), g, loc) for g in groups]


def sales_units(page):
    """販売ページの概要と目次を、それぞれ 1 ユニットにする。"""
    path = SOURCES / page.path
    lines = text_block_lines(path)
    std = {"id": page.std_id}
    end = find_line(lines, page.abstract_end)
    start = find_line(lines, page.abstract_after, last_before=end) + 1
    body = [ln for ln in lines[start:end] if not any(re.fullmatch(p, ln.text) for p in page.skip)]
    reg = Region("catalog-abstract", path, body)
    regions = [reg]
    units = [make_unit(std, "catalog-abstract", "catalog-abstract", None, reg, body,
                       joined_blocks(body, reg.loc))]
    if page.toc_after:
        start = find_line(lines, page.toc_after) + 1
        end = find_line(lines, page.toc_end, start)
        items = [ln for ln in lines[start:end] if not any(re.fullmatch(p, ln.text) for p in page.skip)]
        reg = Region("toc", path, items)
        regions.append(reg)
        blocks = [LBlock("- " + md_escape(ln.text), ln.text, reg.loc, 1, loc_lines=[ln.no])
                  for ln in items]
        units.append(make_unit(std, "toc", "toc", None, reg, items, blocks))
    return regions, units


def toc_pdf_units(std_id, rel_path):
    """目次だけの PDF の「CONTENTS」から後を、目次のユニットにする。

    点線で終わり、ページ番号の無い行の次の、数字かローマ数字だけの行は、ページ番号として除く。
    """
    path = SOURCES / rel_path
    lines = page_lines(path, [])
    start = find_line(lines, r"CONTENTS")
    kept = [lines[start]]
    for prev, ln in zip(lines[start:], lines[start + 1:]):
        if re.fullmatch(r"\d{1,3}|[ivxlc]+", ln.text) and re.search(r"(?:\s*\.){3,}\s*$", prev.text):
            continue
        kept.append(ln)
    entries, rest = toc_entries(kept[1:])
    reg = Region("toc", path, [kept[0]] + rest)
    blocks = [LBlock("### " + kept[0].text, kept[0].text, reg.loc, 1, loc_lines=[kept[0].no])]
    for text, ln in entries:
        # 図と表の番号（「2.2-1」「7-1」）で始まる項目は深さ 2、ほかは深さ 1 にする。
        level = 2 if re.match(r"^\d+(?:\.\d+)*-\d+\s", text) else 1
        blocks.append(LBlock("- " + md_escape(text), text, reg.loc, level, loc_lines=[ln.no]))
    return [reg], [make_unit({"id": std_id}, "toc", "toc", None, reg, reg.lines, blocks)]


# ---------------------------------------------------------------- ISO のプレビューとカタログのページ

ISO_FILE = re.compile(r"^iso-\d{4}-(\d+(?:-\d+)*)-.+-(preview(?:-\d+)?|catalog)\.md$")
# ファイルの 1 行目の題名（「# ISO 128-1:2020 Technical product documentation ...」）から、規格の ID を取る。
ISO_ID = re.compile(r"^# (ISO [\d-]+):\d{4} ")
FOREWORD_CHANGES = re.compile(r"^This \w+ edition (?:of .+? )?cancels and replaces")
# 用語と定義で、番号だけが表示された項（「3.1.16 – 3.1.110」）。ここから後は無料の範囲の外である。
TERM_PLACEHOLDER = re.compile(r"^\d+(?:\.\d+)+(?:\s*[–-]\s*\d+(?:\.\d+)+)?$")
TERM_NUMBER = re.compile(r"^\*\*(\d+(?:\.\d+)+)\*\*$")
SUB_HEADING = re.compile(r"^#{2,3} (\d+(?:\.\d+)*)\s+(.*)$")


def iso_groups():
    """drawing、gps、product-data の ISO の原文のファイルを、規格の番号でまとめる。"""
    groups = {}
    for sub in ("product-data", "drawing", "gps"):
        d = SOURCES / sub
        if not d.is_dir():
            continue
        for p in sorted(d.glob("iso-*.md")):
            m = ISO_FILE.match(p.name)
            if m:
                groups.setdefault(m.group(1), []).append(p)
    return groups


def md_sections(path):
    """「## 」の見出しで、ファイルを節に分ける。値は (行番号, 元の行) の列で、見出しの行を含む。"""
    sections, cur = {}, None
    for no, raw in enumerate(Path(path).read_text(encoding="utf-8").split("\n"), 1):
        if raw.startswith("## "):
            cur = raw[3:].strip()
            sections[cur] = []
        if cur is not None:
            sections[cur].append((no, raw))
    return sections


def section_of(sections, pattern):
    """見出しが pattern に合う節の行。無ければ空の列。"""
    return next((v for k, v in sections.items() if re.fullmatch(pattern, k)), [])


def bare(raw):
    """markdown の見出しの #、行の全体を囲む太字の **、行頭の箇条の - を除いた原文の文字。"""
    t = re.sub(r"^#{2,3} ", "", raw.strip())
    t = re.sub(r"^\*\*(.*)\*\*$", r"\1", t)
    return normalize(re.sub(r"^- ", "", t))


def md_line_block(raw, line, loc):
    """原文の 1 行を、形に合わせて見出し、太字、箇条、段落のブロックにする。見出しは深さ 1 にする。"""
    t = raw.strip()
    level = 0
    if t.startswith("#") or TERM_NUMBER.match(t):
        md = "### " + line.text
        level = 1
    elif t.startswith("**"):
        md = "**" + line.text + "**"
    elif t.startswith("- "):
        md = "- " + md_escape(line.text)
    else:
        md = md_escape(line.text)
    return LBlock(md, line.text, loc, level, loc_lines=[line.no])


def iso_toc_unit(std, path, rows):
    """「Table of Contents」の節の箇条を、目次のユニットにする。字下げの深さを箇条の深さにする。"""
    reg = Region("toc", path, [])
    blocks = []
    for no, raw in rows:
        m = re.match(r"^( *)- (.*)$", raw)
        if not m:
            continue
        ln = Line(no, normalize(m.group(2)))
        reg.lines.append(ln)
        depth = len(m.group(1)) // 2
        blocks.append(LBlock("  " * depth + "- " + md_escape(ln.text), ln.text, reg.loc, depth + 1,
                             loc_lines=[no]))
    return reg, make_unit(std, "toc", "toc", None, reg, reg.lines, blocks)


def rows_unit(std, uid, kind, clause, reg, rows):
    """(行番号, 元の行) の列を 1 ユニットにし、行を範囲 reg に足す。"""
    lines = [Line(no, bare(raw)) for no, raw in rows]
    reg.lines += lines
    blocks = [md_line_block(raw, ln, reg.loc) for (_, raw), ln in zip(rows, lines)]
    return make_unit(std, uid, kind, clause, reg, lines, blocks)


def foreword_rows(rows):
    """Foreword の節のうち、「This ... edition cancels and replaces」から「Any feedback」の前までの行。"""
    texts = [raw.strip() for _, raw in rows]
    start = next((i for i, t in enumerate(texts) if FOREWORD_CHANGES.match(t)), None)
    if start is None:
        return []
    end = next((i for i in range(start, len(texts)) if texts[i].startswith("Any feedback")), len(texts))
    return [r for r in rows[start:end] if r[1].strip()]


def term_groups(rows):
    """用語と定義の節を、項の番号（**3.1.1**）と下位の見出し（### 3.1）で区切る。番号だけの項の前で止める。"""
    groups = []
    for no, raw in rows:
        t = raw.strip()
        if TERM_PLACEHOLDER.fullmatch(t) or t.startswith(">"):
            break
        if not t:
            continue
        m = TERM_NUMBER.match(t) or SUB_HEADING.match(t)
        if m or not groups:
            groups.append((m.group(1) if m else "3", []))
        groups[-1][1].append((no, raw))
    return groups


def iso_units(paths):
    """ISO の 1 規格の原文を分ける。プレビューがあればプレビューを、無ければカタログのページの概要を使う。"""
    m = ISO_ID.match(paths[0].read_text(encoding="utf-8").split("\n", 1)[0])
    std = {"id": m.group(1)}
    previews = [p for p in paths if "-preview" in p.name]
    regions, units = [], []
    for path in previews:
        secs = md_sections(path)
        regs = {k: Region(k, path, []) for k in ("foreword-changes", "scope", "terms")}
        if section_of(secs, r"Table of Contents"):
            reg, unit = iso_toc_unit(std, path, section_of(secs, r"Table of Contents"))
            regions.append(reg)
            units.append(unit)
        rows = foreword_rows(section_of(secs, r"Foreword"))
        if rows:
            units.append(rows_unit(std, "foreword-changes", "foreword-changes", None,
                                   regs["foreword-changes"], rows))
        rows = [r for r in section_of(secs, r"1 Scope") if r[1].strip()]
        if rows:
            units.append(rows_unit(std, "1", "scope", "1", regs["scope"], rows))
        for clause, group in term_groups(section_of(secs, r"3 Terms and definitions")):
            units.append(rows_unit(std, clause, "terms", clause, regs["terms"], group))
        regions += [r for r in regs.values() if r.lines]
    if not previews:
        regions, units = iso_catalog(std, [p for p in paths if p.name.endswith("-catalog.md")][0])
    return std, regions, units


def iso_catalog(std, path):
    """カタログのページの「Abstract」の節を、販売ページの概要のユニットにする。"""
    rows = [r for r in section_of(md_sections(path), r"Abstract")[1:] if r[1].strip()]
    reg = Region("catalog-abstract", path, [])
    return [reg], [rows_unit(std, "catalog-abstract", "catalog-abstract", None, reg, rows)]


# ---------------------------------------------------------------- 全体

def segment_group():
    """機械の規格を全て分ける。戻り値は、規格ごとの (規格の ID, 範囲の列, ユニットの列, 注意) の列。

    注意は、目次にあるのに本文に見つからなかった見出しの列である。
    """
    rows = []
    for doc in [d for d in FULLTEXT if d.path.startswith("simulation/")]:
        rows.append((doc.std_id,) + segment_fulltext(doc, SOURCES))
    for page in SALES:
        regions, units = sales_units(page)
        for std_id, path in TOC_PDFS:
            if std_id == page.std_id:
                r, u = toc_pdf_units(std_id, path)
                regions, units = regions + r, units + u
        rows.append((page.std_id, regions, units, []))
    for std_id, path in TOC_PDFS:
        if std_id not in {p.std_id for p in SALES}:
            rows.append((std_id,) + toc_pdf_units(std_id, path) + ([],))
    for doc in [d for d in FULLTEXT if d.path.startswith("product-data/")]:
        rows.append((doc.std_id,) + segment_fulltext(doc, SOURCES))
    order = list(KINDS)
    for paths in iso_groups().values():
        std, regions, units = iso_units(paths)
        units.sort(key=lambda u: (order.index(u.type), u.source, u.first))
        rows.append((std["id"], regions, units, []))
    return rows
