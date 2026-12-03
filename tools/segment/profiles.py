"""デザイン、ソフトウェア、ニューラルウェアの 3 分野の規格の原文を、ユニットに分ける。

原文は docs/sources/standards/{design,software,neuralware}/ の下の markdown で、写し手が HTML と PDF から
書いた。standards.py が、機械の規格の後に、分野を選んで呼ぶ。対象の規格は、
src/WAISO-harness/data/standards.tsv のうち、sources の列が分野のディレクトリーで始まる行である。
日本語で書かれた資料（NOT_TRANSLATED の発行元の行）は訳さないので、ユニットを作らない。

原文の形は次の二つで、形ごとに分け方が違う。

- ISO のプレビューの写しと、同じ見出しを持つ全文の写し（ISO/IEC Guide 71、22989、29119-1）：目次、
  まえがきの変更点、適用範囲、用語と定義の節を、見出しの名前で探す。
- そのほかの全文の写し（WCAG 2.2、ECSS の 2 本、EU の AI 法、NIST の資料など）：LAYOUTS に書いた行で
  ユニットを区切る。

1 規格の原文が複数のファイルに分かれているときは、前のファイルの最後の節が、次のファイルの先頭に続く。
どちらの形でも、ファイルの全ての行が、ユニットに入るか、読まない行（取得の記録など）に当たるかを確かめる。
分け方の詳細は、tools/segment/profile-standards.md にある。
"""
import csv
import re
from dataclasses import dataclass, field
from pathlib import Path

from fulltext import normalize
from waiso_units import LBlock, Line, ROOT, Region, clean, make_unit, md_escape, rel, slug

STANDARDS = ROOT / "src/WAISO-harness/data/standards.tsv"
SOURCES = ROOT / "docs/sources/standards"
DOMAINS = ("design", "software", "neuralware")
# 日本語で書かれた資料の発行元。日本語の資料は訳さない（docs/sources/standards/neuralware/frameworks の README）。
NOT_TRANSLATED = ("総務省・経済産業省", "AISI")

# 本文の段落のブロックの深さ。common.split_long は、見出しで分けても 1,500 語を超える塊を、段落の境目で分ける。
PARAGRAPH_LEVEL = 9
# ファイルの先頭の、取得の記録の行（「- URL: ...」「- 取得日: ...」など）。
RECORD = re.compile(r"^- [^:：]+[:：] ")
# 取得の記録の項目と、項目の下の字下げした箇条（取得元のプレビューが表示したページの一覧など）。
RECORD_ITEM = re.compile(r"^(?:- [^:：]+[:：] |\s+- )")
HEADING = re.compile(r"^(#{2,4}) ")
TOC_ITEM = re.compile(r"^( *)- (.*)$")


# ---------------------------------------------------------------- ファイルの読み方

@dataclass
class Row:
    """原文の 1 行。no はファイルの行番号（1 から）、raw は元の markdown の行。"""
    no: int
    raw: str

    @property
    def text(self):
        """語数を数える文字。waiso_units.md_words と同じく、見出しの #、箇条の -、\\ を除く。"""
        t = re.sub(r"^(#+|\s*-)(?=\s)", "", self.raw).replace("\\", "")
        return clean(t)


@dataclass
class SourceFile:
    """原文のファイル 1 本。

    lead は、取得の記録の後で、最初の「## 」の見出しより前の行である。前のファイルの最後の節の続きに当たる。
    sections は「## 」の見出しごとの行の列で、見出しの行を含む。
    skipped は、ユニットに入れない行の番号と理由である。check_coverage が、全ての行の行き先を確かめる。
    """
    path: Path
    lead: list
    sections: list
    skipped: dict = field(default_factory=dict)

    def skip(self, rows, reason):
        for r in rows:
            self.skipped[r.no] = reason

    def body(self):
        """取得の記録の後の全ての行。"""
        return self.lead + [r for sec in self.sections for r in sec]


def read_source(path):
    """ファイルを、題名と取得の記録、最初の見出しの前の行、「## 」の見出しの節に分ける。

    取得の記録は、題名の行の後に続く「- 項目: 値」の行の塊である。記録の後の空行までを読まない行にする。
    """
    rows = [Row(no, raw.rstrip()) for no, raw in
            enumerate(path.read_text(encoding="utf-8").split("\n"), 1)]
    i = 0
    while i < len(rows) and (not rows[i].raw or rows[i].raw.startswith("# ")):
        i += 1
    while i < len(rows) and (RECORD.match(rows[i].raw)
                             or (i > 0 and RECORD_ITEM.match(rows[i].raw) and RECORD_ITEM.match(rows[i - 1].raw))):
        i += 1
    while i < len(rows) and not rows[i].raw.strip():
        i += 1
    src = SourceFile(path, [], [])
    src.skip(rows[:i], "題名と取得の記録")
    for r in rows[i:]:
        if r.raw.startswith("## "):
            src.sections.append([])
        if src.sections:
            src.sections[-1].append(r)
        else:
            src.lead.append(r)
    return src


def title_of(section):
    return section[0].raw[3:].strip()


def chunks(rows):
    """空行で区切った行の塊。表、数式、引用、箇条は、空行を含まないので 1 個の塊になる。"""
    out = [[]]
    for r in rows:
        if r.raw.strip():
            out[-1].append(r)
        elif out[-1]:
            out.append([])
    return [c for c in out if c]


def to_blocks(rows, loc):
    """行の塊を、markdown のまま 1 ブロックにする。見出しで始まる塊は、見出しの深さを持つ。"""
    blocks = []
    for c in chunks(rows):
        m = HEADING.match(c[0].raw)
        level = PARAGRAPH_LEVEL
        if m:
            level = len(m.group(1)) - 1
        blocks.append(LBlock("\n".join(r.raw for r in c), " ".join(r.text for r in c), loc, level,
                             loc_lines=[r.no for r in c]))
    return blocks


def rows_unit(std, uid, kind, clause, reg, rows):
    """行の列を 1 ユニットにし、空でない行を範囲 reg に足す。"""
    lines = [Line(r.no, r.text) for r in rows if r.raw.strip()]
    reg.lines += lines
    return make_unit(std, uid, kind, clause, reg, lines, to_blocks(rows, reg.loc))


def toc_unit(std, uid, reg, rows):
    """目次の行を、1 項目 1 ブロックの目次のユニットにする。字下げの深さを箇条の深さにする。

    箇条でない行（「List of Tables」など）は、深さ 0 の項目にする。
    """
    blocks, lines = [], []
    for r in rows:
        if not r.raw.strip():
            continue
        m = TOC_ITEM.match(r.raw)
        depth, text = (len(m.group(1)) // 2, m.group(2)) if m else (0, r.raw.strip())
        ln = Line(r.no, normalize(text))
        lines.append(ln)
        blocks.append(LBlock("  " * depth + "- " + md_escape(ln.text), ln.text, reg.loc, depth + 1,
                             loc_lines=[r.no]))
    reg.lines += lines
    return make_unit(std, uid, "toc", None, reg, lines, blocks)


class Regions:
    """原文のファイルと種類の組ごとの範囲。検査項目「原文を全て含む」は、範囲ごとに語数を比べる。"""

    def __init__(self, path):
        self.path = path
        self.by_kind = {}

    def __getitem__(self, kind):
        if kind not in self.by_kind:
            self.by_kind[kind] = Region(kind, self.path, [])
        return self.by_kind[kind]

    def nonempty(self):
        return [r for r in self.by_kind.values() if r.lines]


class UnitIds:
    """1 規格のユニットの ID。ファイルをまたいで続く節の 2 個目からは、ID の後に「-part2」などを付ける。"""

    def __init__(self):
        self.used = set()

    def new(self, uid):
        out, n = uid, 1
        while out in self.used:
            n += 1
            out = f"{uid}-part{n}"
        self.used.add(out)
        return out


# ---------------------------------------------------------------- ISO の形

# 読まない節。ISO の規格で訳すのは、目次、まえがきの変更点、適用範囲、用語と定義である
# （docs/waiso/translation.md「18 本の規格の発行元ごとの訳す範囲」）。
ISO_SKIPPED_SECTIONS = re.compile(r"\d+ (?:Normative )?references?", re.IGNORECASE)
# 節の見出しの書き方の違い。IEC の規格は、目次の見出しを「CONTENTS」と書く。古い版の規格は、見出しを大文字で書き（「1 SCOPE AND FIELD OF APPLICATION」）、
# 用語と定義を「3 Definitions」と書く。用語の規格の Guide 99 などは、番号のない「Scope」を持つ。
ISO_TOC = re.compile(r"Table of Contents|CONTENTS")
ISO_FOREWORD = re.compile(r"(?:ISO/IEC )?Foreword", re.IGNORECASE)
ISO_SCOPE = re.compile(r"(1 )?Scope(?: and field of application)?", re.IGNORECASE)
ISO_TERMS = re.compile(r"\d+ (?:Terms\b.*|Definitions?)", re.IGNORECASE)
CONTINUED = "（続き）"
# まえがきのうち、前の版を置き換えたことを書いた段落と、それに続く変更点。「Any feedback」の段落の前で終わる。
FOREWORD_CHANGES = re.compile(r".*\bcancels and replaces\b.*")
FOREWORD_END = re.compile(r"^Any feedback\b")
# 用語と定義で、番号だけが表示された項（「3.1.15 – 3.3.3」）と、購入を求める OBP の表示。
TERM_PLACEHOLDER = re.compile(r"^\d+(?:\.\d+)+(?:\s*[–-]\s*\d+(?:\.\d+)+)?$")
# OBP の表示は、引用の「> 」を付けて写したファイルと、付けずに写したファイルがある。目次だけを表示する
# 試し読みでは、「Only informative sections of standards ... To view the full content ...」の形である。
OBP_NOTICE = re.compile(r"^(?:> )?Only informative sections of (?:the standard|standards) are publicly available\.")
TERM_NUMBER = re.compile(r"^\*\*(\d+(?:\.\d+)+)\*\*$")
TERM_HEADING = re.compile(r"^#{2,3} (\d+(?:\.\d+)*)\s+\S")


@dataclass
class IsoOptions:
    """ISO の形の分け方を、規格ごとに足す値。既定の値では、3 分野の規格と同じに分ける。

    extra は、表にない見出しの節を 1 個のユニットにする {見出し: (ID, 種類)} である。
    vocabulary が真の規格（用語の規格）では、番号で始まる見出しの節を全て用語と定義にする。
    term_number は、用語の項の番号の行の正規表現で、最初のグループが項の番号である。空のときは TERM_NUMBER を使う。
    ISO/IEC Guide 99 は、項の番号の後に前の版の番号を書く（「**1.2 (1.1, Note 2)**」）。
    skipped は、読まない節の {見出し: 理由} である。
    """
    extra: dict = field(default_factory=dict)
    vocabulary: bool = False
    term_number: str = ""
    skipped: dict = field(default_factory=dict)


def iso_units(std, files, options=None):
    """ISO の形の 1 規格の原文を、節の見出しの名前で分ける。知らない見出しの節があれば止まる。

    2 本目からのファイルの、最初の見出しより前の行は、前のファイルの最後の節の続きにする。
    """
    options = options or IsoOptions()
    ids, regions, units = UnitIds(), [], []
    # 前の節の見出しと、前の節の最後のユニットの ID の組。
    last = None
    for src in files:
        regs = Regions(src.path)
        sections = [(title_of(sec), sec, True) for sec in src.sections]
        if src.lead:
            if last is None:
                raise SystemExit(f"取得の記録の外の行が、最初の見出しの前にある: "
                                 f"{rel(src.path)}:{src.lead[0].no}")
            sections.insert(0, (last[0], src.lead, False))
        for title, rows, headed in sections:
            new = iso_section(std, src, regs, ids, title, rows, headed, last, options)
            units += new
            last = (title, new[-1].id if new else (last[1] if last else None))
        regions += regs.nonempty()
    return regions, units


def iso_section(std, src, regs, ids, title, rows, headed, last, options):
    """ISO の形の節 1 個をユニットにする。headed が偽の行は、見出しを持たない前の節の続きである。

    写し手が、ファイルをまたいで続く節に付けた見出し（「## Table of Contents（続き）」）は、読まない行にし、
    節の残りの行を、見出しを持たない前の節の続きとして分ける。
    """
    notice = [r for r in rows if OBP_NOTICE.match(r.raw.strip())]
    if notice:
        # 購入を求める OBP の表示（「... To view the full standard you will need to purchase it.」）は、
        # 規格の本文ではない。どの節にあっても、読まない行にする。
        src.skip(notice, "購入を求める表示")
        rows = [r for r in rows if r not in notice]
    base = title.removesuffix(CONTINUED)
    if base != title and headed:
        src.skip(rows[:1], "写し手が付けた続きの見出し")
        rows, headed = rows[1:], False
    if base in options.extra:
        uid, kind = options.extra[base]
        return [rows_unit(std, ids.new(uid), kind, None, regs[kind], rows)]
    if base in options.skipped:
        src.skip(rows, options.skipped[base])
        return []
    if ISO_TOC.fullmatch(base):
        if headed:
            src.skip(rows[:1], "目次の見出し")
            rows = rows[1:]
        return [toc_unit(std, ids.new("toc"), regs["toc"], rows)]
    if ISO_FOREWORD.fullmatch(base):
        if headed:
            src.skip(rows[:1], "まえがきの見出し")
            rows = rows[1:]
        rows = foreword_rows(src, rows)
        if not rows:
            return []
        return [rows_unit(std, ids.new("foreword-changes"), "foreword-changes", None,
                          regs["foreword-changes"], rows)]
    scope = ISO_SCOPE.fullmatch(base)
    if scope:
        uid = "1" if scope.group(1) else "scope"
        return [rows_unit(std, ids.new(uid), "scope", uid, regs["scope"], rows)]
    if ISO_SKIPPED_SECTIONS.fullmatch(base):
        src.skip(rows, "引用規格の節")
        return []
    if ISO_TERMS.fullmatch(base) or (options.vocabulary and re.fullmatch(r"\d+ .*", base)):
        number = re.compile(options.term_number) if options.term_number else TERM_NUMBER
        return term_units(std, src, regs["terms"], ids, rows, last, number)
    raise SystemExit(f"分け方の決まっていない節がある: {rel(src.path)} 「{title}」")


def foreword_rows(src, rows):
    """まえがきのうち、前の版からの変更点の行。ほかの行は、読まない行にする。

    変更点は、「cancels and replaces」を含む段落から、「Any feedback」の段落の前までである。
    第 1 版の規格のまえがきには変更点がないので、まえがきの全ての行を読まない。
    """
    start = next((i for i, r in enumerate(rows) if FOREWORD_CHANGES.fullmatch(r.raw)), None)
    if start is None:
        src.skip(rows, "前の版からの変更点がないまえがき")
        return []
    end = next((i for i in range(start, len(rows)) if FOREWORD_END.match(rows[i].raw)), len(rows))
    src.skip(rows[:start] + rows[end:], "前の版からの変更点の外のまえがき")
    return rows[start:end]


def term_units(std, src, reg, ids, rows, last, number=TERM_NUMBER):
    """用語と定義の節を、項の番号（**3.1.1**）と下位の見出し（### 3.1）で区切る。

    number は、項の番号の行の正規表現である（IsoOptions.term_number）。
    番号だけが表示された項と、購入を求める表示の行は、読まない行にする。項の番号より前の行は、前のファイルの
    最後の項の続きである。
    """
    groups = []
    for r in rows:
        t = r.raw.strip()
        if TERM_PLACEHOLDER.fullmatch(t) or OBP_NOTICE.match(t):
            src.skip([r], "番号だけの項と購入を求める表示")
            continue
        m = number.match(t) or TERM_HEADING.match(t)
        if m:
            groups.append((ids.new(m.group(1)), m.group(1), []))
        elif not groups:
            if not t:
                continue
            base = last[1].split("-part")[0]
            groups.append((ids.new(base), base, []))
        groups[-1][2].append(r)
    return [rows_unit(std, uid, "terms", clause, reg, group) for uid, clause, group in groups]


# ---------------------------------------------------------------- 行で区切る形

@dataclass
class Part:
    """ユニットの始まりの行。start は行の全体に合う正規表現で、合った行からユニットが始まる。

    uid の「{}」には、start の最初のグループを入れる。each を書くと、Part の中で each に合う行からも
    ユニットが始まり、その ID は each_id の「{}」に each の最初のグループを入れたものになる。
    グループの文字が箇条の番号でなければ、英小文字とハイフンにする。
    skip を書いた Part の行は、ユニットに入れず、skip を理由にして読まない行にする。
    """
    start: str
    uid: str = ""
    kind: str = ""
    each: str = ""
    each_id: str = "{}"
    skip: str = ""


@dataclass
class Skip:
    """どの Part の中にあっても読まない行。pattern は行の全体に合う正規表現である。"""
    pattern: str
    reason: str


# PDF から写した資料のページの区切り（「<!-- p. 4 -->」）。
PAGE_BREAK = Skip(r"<!-- p\. \d+ -->", "ページの区切り")
# ECSS の規格の、要求と箇条の番号（「**5.3.4.1 System requirement review**」「**6.2.2.1 .**」）。
ECSS_REQUIREMENT = r"\*\*(\d+(?:\.\d+){3}) .*\*\*"

LAYOUTS = {
    # Web Content Accessibility Guidelines (WCAG) 2.2。達成基準は箇条の番号を ID にし、用語は 1 語を
    # 1 ユニットにする。
    "WCAG 2.2": [
        Part(r"## Table of Contents", "toc", "toc"),
        Part(r"## Abstract", "abstract", "scope"),
        Part(r"## Guideline (\d+\.\d+) .*", "{}", "body",
             each=r"### Success Criterion (\d+(?:\.\d+)+) .*"),
        Part(r"## 6\. Glossary", "6", "terms", each=r"\*\*([^*]+)\*\*", each_id="glossary-{}"),
    ],
    # Recommendation ITU-R BS.1770-5 Algorithms to measure audio programme loudness and true-peak
    # audio level
    "ITU-R BS.1770-5": [
        Part(r"## RECOMMENDATION ITU-R BS\.1770-5", "recommendation", "body"),
        Part(r"### Scope", "scope", "scope"),
        Part(r"### Keywords", "keywords", "body"),
        Part(r"The ITU Radiocommunication Assembly,", "recommends", "body"),
        Part(r"## Annex 1 — .*", "annex-1", "body"),
        Part(r"## Annex 2 — .*", "annex-2", "body"),
    ],
    # EBU R 128 Loudness normalisation and permitted maximum level of audio signals
    "EBU R 128": [
        Part(r"## Loudness normalisation and permitted maximum level of audio signals",
             "recommendation", "body"),
        Part(r"## Definitions", "definitions", "terms"),
        Part(r"## References", "references", "body"),
    ],
    # ECSS-E-ST-40C Rev.1 Space engineering — Software。用語は 1 語を、要求は箇条 1 個を 1 ユニットにする。
    "ECSS-E-ST-40C Rev.1": [
        Part(r"## Table of contents", "toc", "toc"),
        Part(r"## 1 Scope", "1", "scope"),
        Part(r"## (3|3\.1) .*", "{}", "terms"),
        Part(r"## 3\.2 .*", "3.2", "terms", each=r"\*\*(3\.2\.\d+)\*\*"),
        Part(r"## (3\.[34]) .*", "{}", "terms"),
        Part(r"#{2,3} (5\.\d+(?:\.\d+)?) .*", "{}", "body", each=ECSS_REQUIREMENT),
        Part(r"## Annex ([A-Z]) .*", "annex-{}", "body"),
        Part(r"#{2,3} ([QR](?:\.\d+)+) .*", "{}", "body"),
    ],
    # ECSS-Q-ST-80C Rev.2 Space product assurance — Software product assurance
    "ECSS-Q-ST-80C Rev.2": [
        Part(r"## Table of contents", "toc", "toc"),
        Part(r"## 1 Scope", "1", "scope"),
        Part(r"## (3|3\.1) .*", "{}", "terms"),
        Part(r"## 3\.2 .*", "3.2", "terms", each=r"\*\*(3\.2\.\d+)\*\*"),
        Part(r"## (3\.[34]) .*", "{}", "terms"),
        Part(r"### (6\.2\.2) .*", "{}", "body", each=ECSS_REQUIREMENT),
        Part(r"## Annex ([A-Z]) .*", "annex-{}", "body"),
        Part(r"## (D\.\d+) .*", "{}", "body"),
    ],
    # ISO/IEC 5055 Automated source code quality measures。全文の PDF から写した。7 章は、弱点の特性
    # （7.1〜7.4）ごとに 1 ユニットにする。
    "ISO/IEC 5055": [
        Part(r"## Table of Contents", "toc", "toc"),
        Part(r"## Foreword", skip="前の版からの変更点がないまえがき"),
        Part(r"## 1 Scope", "1", "scope"),
        Part(r"## 2 Conformance", "2", "body"),
        Part(r"## 3 Normative References", skip="引用規格の節"),
        Part(r"## 4 Terms and Definitions", "4", "terms", each=r"\*\*(4\.\d+)\*\*"),
        Part(r"## 7 List of ASCQM Weaknesses", "7", "body", each=r"### (7\.\d+) .*"),
        Part(r"## 9 Calculation of the Quality Measures", "9", "body"),
    ],
    # NIST AI 100-1 Artificial Intelligence Risk Management Framework (AI RMF 1.0)。適用範囲の章がないので、
    # 読者を述べた 2 章を適用範囲にする。
    "NIST AI 100-1": [
        PAGE_BREAK,
        Part(r"Table of Contents", "toc", "toc"),
        Part(r"Executive Summary", "executive-summary", "body"),
        Part(r"## Part 1: Foundational Information", "1", "body"),
        Part(r"## (1\.1) .*", "{}", "body"),
        Part(r"## (2)\. Audience", "{}", "scope"),
    ],
    # NIST AI 600-1 Generative Artificial Intelligence Profile。適用範囲の章がないので、目的と対象を述べた
    # 1 章を適用範囲にする。
    "NIST AI 600-1": [
        PAGE_BREAK,
        Part(r"Table of Contents", "toc", "toc"),
        Part(r"## (1)\. Introduction", "{}", "scope"),
        Part(r"## (2)\. .*", "{}", "body"),
    ],
    # NIST AI 100-2e2025 Adversarial Machine Learning。適用範囲の章がないので、読者を述べた Audience を
    # 適用範囲にする。用語集は、頭文字の見出しごとに 1 ユニットにする。
    "NIST AI 100-2e2025": [
        PAGE_BREAK,
        Part(r"Table of Contents", "toc", "toc"),
        Part(r"Audience .*", "audience", "scope"),
        Part(r"(Background|Trademark Information|How to Read This Document) .*", "{}", "body"),
        Part(r"(?:Acknowledgments|Author Contributions) .*", skip="謝辞と著者の分担"),
        Part(r"## Appendix A\. Glossary", "glossary", "terms", each=r"([A-Z])",
             each_id="glossary-{}"),
    ],
    # Regulation (EU) 2024/1689（AI 法）。目次は写し手が条の見出しを並べたものである。定義（第 3 条）は、
    # 1 項目を 1 ユニットにする。
    "Regulation (EU) 2024/1689": [
        Skip(r"この目次は、規則の本文にはない。.*", "写し手の注記"),
        Part(r"## 目次", "toc", "toc"),
        Part(r"## Article (1)", "article-{}", "body"),
        Part(r"## Article (2)", "article-{}", "scope"),
        Part(r"## Article (3)", "article-{}", "terms", each=r"- \((\d+)\) .*", each_id="article-3-{}"),
        Part(r"## Article (\d+)", "article-{}", "body"),
        Part(r"## ANNEX ([IVX]+)", "annex-{}", "body"),
    ],
    # Regulation (EU) 2026/1744（Digital Omnibus on AI）
    "Regulation (EU) 2026/1744": [
        Part(r"## REGULATION \(EU\) 2026/1744 .*", "title", "body"),
        Part(r"## Article (\d+)", "article-{}", "body"),
    ],
}


def part_id(fmt, m):
    """Part の ID。グループの文字が箇条の番号でなければ、英小文字とハイフンにする。"""
    if not m.groups():
        return fmt
    g = m.group(1)
    if not re.fullmatch(r"\d+(?:\.\d+)*", g):
        g = slug(g)
    return fmt.format(g)


@dataclass
class Cut:
    """cut_parts が区切った行の列。skip が空でなければ、行を読まない。base は「-part2」などを付ける前の ID。"""
    uid: str
    base: str
    kind: str
    skip: str
    part: Part
    rows: list = field(default_factory=list)


def layout_units(std, files, layout):
    """LAYOUTS の行でユニットを区切る。Part は、ファイルをまたいで原文の順に探す。

    Part のどれかが見つからないとき、最初の Part より前にどの Part にも入らない行があるときは止まる。
    """
    parts = [p for p in layout if isinstance(p, Part)]
    skips = [s for s in layout if isinstance(s, Skip)]
    regions, units, found, ids, last = [], [], set(), UnitIds(), None
    for src in files:
        regs = Regions(src.path)
        cuts, last = cut_parts(src, parts, skips, found, ids, last)
        for c in cuts:
            if c.skip:
                src.skip(c.rows, c.skip)
            elif c.kind == "toc":
                if c.rows and re.fullmatch(c.part.start, c.rows[0].raw):
                    src.skip(c.rows[:1], "目次の見出し")
                    c.rows = c.rows[1:]
                units.append(toc_unit(std, c.uid, regs["toc"], c.rows))
            else:
                units.append(rows_unit(std, c.uid, c.kind, c.base, regs[c.kind], c.rows))
        regions += regs.nonempty()
    missing = [p.start for i, p in enumerate(parts) if i not in found]
    if missing:
        raise SystemExit(f"{std['id']} の原文に見つからない行がある: {missing}")
    return regions, units


def cut_parts(src, parts, skips, found, ids, last):
    """ファイルの行を Part と each の行で区切り、Cut の列と、最後の Cut を返す。found に見つけた Part を足す。

    ファイルの先頭で Part にも each にも合わない行は、前のファイルの最後の Cut の続きにする。
    """
    out = []
    for r in src.body():
        skip = next((s for s in skips if re.fullmatch(s.pattern, r.raw)), None)
        if skip:
            src.skip([r], skip.reason)
            continue
        hit = next(((i, p, m) for i, p in enumerate(parts)
                    for m in [re.fullmatch(p.start, r.raw)] if m), None)
        cur = out[-1] if out else last
        each = cur and cur.part.each and re.fullmatch(cur.part.each, r.raw)
        if hit:
            i, part, m = hit
            found.add(i)
            base = part_id(part.uid, m)
            out.append(Cut(ids.new(base) if not part.skip else "", base, part.kind, part.skip, part))
        elif each:
            base = part_id(cur.part.each_id, each)
            out.append(Cut(ids.new(base), base, cur.kind, cur.skip, cur.part))
        elif not out:
            if not r.raw.strip():
                continue
            if last is None:
                raise SystemExit(f"どの Part にも入らない行がある: {rel(src.path)}:{r.no}")
            out.append(Cut(ids.new(last.base) if not last.skip else "", last.base, last.kind,
                           last.skip, last.part))
        out[-1].rows.append(r)
    return out, (out[-1] if out else last)


# ---------------------------------------------------------------- 全体

def check_coverage(src, regions):
    """ファイルの空でない行が全て、ユニットの範囲か読まない行のどちらかちょうど一方に入ることを確かめる。"""
    content = {r.no for r in src.body() if r.raw.strip()}
    covered = [ln.no for reg in regions if reg.file == src.path for ln in reg.lines]
    both = set(covered) & set(src.skipped)
    lost = content - set(covered) - set(src.skipped)
    twice = {n for n in covered if covered.count(n) > 1}
    if lost or both or twice:
        raise SystemExit(f"行の行き先が決まらない: {rel(src.path)}（どこにも入らない {sorted(lost)[:5]}、"
                         f"範囲と読まない行の両方 {sorted(both)[:5]}、2 個の範囲 {sorted(twice)[:5]}）")


def domain_standards(domain):
    """standards.tsv のうち、sources の列が分野のディレクトリーで始まり、訳す資料の行。"""
    with open(STANDARDS, encoding="utf-8", newline="") as f:
        return [s for s in csv.DictReader(f, delimiter="\t")
                if s["sources"].startswith(domain + "/") and s["publisher"] not in NOT_TRANSLATED]


def segment_standard(std):
    """1 規格の原文のファイルを全て読み、LAYOUTS に行があればその行で、なければ ISO の形で分ける。"""
    paths = sorted(p for p in SOURCES.glob(std["sources"]) if p.suffix == ".md")
    if not paths:
        raise SystemExit(f"{std['id']} の原文のファイルがない: {std['sources']}")
    files = [read_source(p) for p in paths]
    if std["id"] in LAYOUTS:
        regions, units = layout_units(std, files, LAYOUTS[std["id"]])
    else:
        regions, units = iso_units(std, files)
    for src in files:
        check_coverage(src, regions)
    return regions, units


def segment_group(domains=DOMAINS):
    """選んだ分野の規格を全て分ける。戻り値は、mechanical.segment_group と同じ形の列である。"""
    unknown = [d for d in domains if d not in DOMAINS]
    if unknown:
        raise SystemExit(f"知らない分野: {unknown}（選べるのは {', '.join(DOMAINS)}）")
    rows = []
    for domain in domains:
        for std in domain_standards(domain):
            regions, units = segment_standard(std)
            rows.append((std["id"], regions, units, []))
    return rows
