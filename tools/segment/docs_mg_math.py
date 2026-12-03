"""Docs、MG、Math の 3 分野の規格の原文を、ユニットに分ける。

standards.py が、3 分野（デザイン、ソフトウェア、ニューラルウェア）の規格の後に呼ぶ。対象の規格は、
src/WAISO-harness/data/standards.tsv のうち、group の列が docs-、mg-、math- で始まる行である。
原文の形は次の三つで、形ごとに分け方が違う。

- ISO の試し読みの写し（-preview.md、-contents.md）：profiles.iso_units で、節の見出しの名前で分ける。
- そのほかの markdown の写し（DocBook、DITA、MathML、DLMF、Diátaxis、IEC の販売ページ）：LAYOUTS の行で
  profiles.layout_units が分ける。
- PDF から pdftotext で抜き出した全文（.txt と、その行を写した .md）と購入した本文：docs_mg_math_texts.py の
  TextDoc の範囲を、text_spans.segment_text が取り出す。

購入した本文のユニットは、ISO/IEC/IEEE 24765 のように group の列が 3 分野でない規格のものも、ここで作る。
分け方の詳細は、tools/segment/docs-management-math-standards.md にある。
"""
import csv

import docs_mg_math_texts as texts
from profiles import (STANDARDS, SOURCES, IsoOptions, Part, Skip, check_coverage, iso_units, layout_units,
                      read_source)
from text_spans import segment_text
from waiso_units import ROOT

GROUPS = ("docs-", "mg-", "math-")
# 日本語で書かれた規格の発行元。日本語の原文は訳さず、訳語の根拠に使う。
NOT_TRANSLATED = ("日本規格協会",)
# ユニットを作らない規格と、その理由。
NOT_SEGMENTED = {
    "S1000D": "本文は、ユーザーが利用条件に同意して取得する（決定 65、作業 t18）。docs/sources/standards/"
              "documentation/formats/ の写しは配布のページで、規格の本文ではない",
    "JCGM 200": "原文は英語と仏語の 2 段組みで、表の行の位置が段ごとにずれる。同じ語彙の英語の原文は、"
                "ISO/IEC Guide 99 の試し読みにある",
}

# 全文を pdftotext の行のまま markdown に写した規格。markdown の写しを iso_units と layout_units で読まず、
# docs_mg_math_texts.py の TextDoc の範囲だけを取り出す。
FULLTEXT_MARKDOWN = {doc.std_id for doc in texts.FREE if doc.path.endswith(".md")}
# 既にあるバッチの後にユニットを置く規格。バッチの ID は出力の順の番号なので、後からユニットにした規格を
# ほかの群の購入した本文の前に置くと、既にあるバッチの ID が変わる。2 本は 2026-11-29 にユニットにした。
SEGMENTED_LATER = ("Knuth 1989", "Inglis 2015")

# ISO の形の規格で、profiles.iso_units の既定と違う分け方をする規格。
ISO_OPTIONS = {
    # 用語の規格。番号で始まる見出しの節（「1 General statistical terms」など）を全て用語と定義にする。
    "ISO 3534-1": IsoOptions(vocabulary=True),
    "ISO 3534-2": IsoOptions(vocabulary=True),
    # 項の番号の後に、前の版（VIM の第 2 版）の項の番号を括弧で書く。
    "ISO/IEC Guide 99": IsoOptions(vocabulary=True, term_number=r"^\*\*(\d+(?:\.\d+)+)(?: \([^)]*\))?\*\*$"),
    # 試し読みは、記号の表の目的を述べた Introduction と、記号の名前の索引を表示する。索引は、目次、適用範囲、
    # 用語と定義のどれでもなく、検査と規則も根拠にしない。
    "ISO 80000-2": IsoOptions(extra={"Introduction": ("introduction", "body")},
                              skipped={"Alphabetical index": "記号の名前の索引。訳す範囲の外にある"}),
}

# OASIS の仕様の HTML の写しで、表紙から目次の前までの行。
OASIS_FRONT = "表紙、版の URL、委員会、状態、引用の形式、注意書き"

LAYOUTS = {
    # The DocBook Schema Version 5.2。docbook.rnc の写しは、スキーマのコードなのでユニットにしない。
    "DocBook 5.2": [
        Part(r"### db\._info\.title\.req .*", skip="RELAX NG のスキーマのコード"),
        Part(r"### article の定義.*", skip="RELAX NG のスキーマのコード"),
        Part(r"OASIS logo", skip=OASIS_FRONT),
        Part(r"Table of Contents", "toc", "toc"),
        Part(r"## 1 Introduction", "1", "scope"),
        Part(r"## 2 The DocBook RELAX NG Schema", "2", "body", each=r"### (2\.\d) .*"),
        Part(r"## 3 Conformance", "3", "body"),
        Part(r"Appendix [A-E]\. .*", skip="附属書（引用文献、セキュリティーとプライバシー、謝辞、改訂の履歴、注意書き）"),
    ],
    # DITA 1.3 Part 0: Overview
    "DITA 1.3": [
        Skip(r"Next topic: .*", "ページの間を移るリンク"),
        Skip(r"Return to main page\.", "ページの間を移るリンク"),
        Skip(r"\| dita-v1\.3-errata02-os-part0-overview-complete .*", "ページの足の著作権の行"),
        Part(r"OASIS logo", skip=OASIS_FRONT),
        Part(r"Table of Contents", "toc", "toc"),
        Part(r"## 1 Introduction to DITA 1\.3", "1", "scope"),
        Part(r"## 1\.1 About the DITA specification: Overview", "1.1", "body"),
        Part(r"## 1\.2 Terminology", "1.2", "terms"),
        Part(r"## 1\.3 Normative references", skip="引用規格の節"),
    ],
    # Diátaxis の Start here のページ。適用範囲の章がないので、ページの頭の段落を適用範囲にする。
    "Diátaxis": [
        Part(r"\[English EN\]\(.*\)", skip="言語を選ぶリンク"),
        Part(r"# Start here - Diátaxis in five minutes¶", "start-here", "scope"),
        Part(r"## The four kinds of documentation¶", "the-four-kinds-of-documentation", "body",
             each=r"### (Tutorials|How-to guides|Reference|Explanation)¶"),
        Part(r"## The Diátaxis map¶", "map", "body"),
        Part(r"## The Diátaxis compass¶", "compass", "body"),
        Part(r"## Working¶", "working", "body"),
        Part(r"## Do what you like¶", "do-what-you-like", "body"),
        Part(r"## Get started¶", "get-started", "body"),
    ],
    # IEC/IEEE 82079-1:2019 の IEC Webstore の販売ページ。概要の段落を、販売ページの概要にする。
    "IEC/IEEE 82079-1": [
        Part(r"### Abstract", skip="販売ページの見出しと、規格の番号と表題"),
        Part(r"IEC/IEEE 82079-1:2019 is jointly developed .*", "catalog-abstract", "catalog-abstract"),
        Part(r"BASE PUBLICATION", skip="販売ページの言語、形式、価格の選択欄と書誌の表"),
    ],
    # MathML Version 3.0 2nd Edition（W3C 勧告）。A.2.1〜A.2.6 は、RELAX NG のスキーマのコードである。
    "MathML 3.0": [
        Part(r"#### 2\.1\.2 MathML and Namespaces", "2.1.2", "body"),
        Part(r"### 2\.3 Conformance", "2.3", "body", each=r"#{4,5} (2\.3\.\d(?:\.\d)?) .*"),
        Part(r"### A\.1 Use of MathML as Well-Formed XML", "A.1", "body"),
        Part(r"### A\.2 Using the RelaxNG Schema for MathML3", "A.2", "body"),
        Part(r"#{3,4} A\.2\.[1-6] .*", skip="RELAX NG のスキーマのコード"),
        Part(r"W3C", skip="表紙のロゴの代わりの文字"),
        Part(r"## Mathematical Markup Language \(MathML\) Version 3\.0 2nd Edition", skip="表紙と版の URL"),
        Part(r"### Abstract", "abstract", "scope"),
        Part(r"### Status of this Document", skip="勧告の状態の記載"),
        Part(r"### Table of Contents", "toc", "toc"),
    ],
    # NIST DLMF の Mathematical Introduction。適用範囲の章がないので、目的を述べた
    # Organization and Objective を適用範囲にする。
    "DLMF": [
        Part(r"## Mathematical Introduction", "introduction", "body"),
        Part(r"### Organization and Objective", "organization-and-objective", "scope"),
        Part(r"### (Methodology|Notation for the Special Functions|Graphics|Applications|Computation|Verification)",
             "{}", "body"),
        Part(r"### Common Notations and Definitions", "common-notations-and-definitions", "terms"),
        Part(r"### Special Acknowledgment", skip="謝辞"),
    ],
}


def group_standards():
    """standards.tsv のうち、group の列が 3 分野で始まり、訳す規格の行。"""
    with open(STANDARDS, encoding="utf-8", newline="") as f:
        return [s for s in csv.DictReader(f, delimiter="\t")
                if s["group"].startswith(GROUPS) and s["publisher"] not in NOT_TRANSLATED]


def markdown_sources(std):
    """sources の列のパターンに合う markdown の写し。ISO の形では、ISO のオープンデータの書誌（-catalog.md）を除く。

    書誌の scope の欄は、試し読みの適用範囲を短くしたものである（README の「18 本の規格」と同じ扱い）。
    """
    if not std["sources"] or std["id"] in FULLTEXT_MARKDOWN:
        return []
    paths = sorted(p for p in SOURCES.glob(std["sources"]) if p.suffix == ".md")
    if std["id"] in LAYOUTS:
        return paths
    return [p for p in paths if not p.name.endswith("-catalog.md")]


def segment_standard(std):
    """1 規格の原文を全て分ける。戻り値は (範囲の列, ユニットの列)。"""
    regions, units = [], []
    paths = markdown_sources(std)
    if paths:
        files = [read_source(p) for p in paths]
        if std["id"] in LAYOUTS:
            r, u = layout_units(std, files, LAYOUTS[std["id"]])
        else:
            r, u = iso_units(std, files, ISO_OPTIONS.get(std["id"]))
        for src in files:
            check_coverage(src, r)
        regions += r
        units += u
    for doc in texts.FREE + texts.PURCHASED:
        if doc.std_id == std["id"]:
            r, u = segment_text(doc, ROOT)
            regions += r
            units += u
    if not units:
        raise SystemExit(f"{std['id']} の原文がない: {std['sources'] or '（sources の列が空）'}")
    return regions, units


def segment_group():
    """3 分野の規格と、ほかの群の規格の購入した本文を分ける。戻り値は、profiles.segment_group と同じ形の列である。"""
    rows, later, done = [], [], set()
    for std in group_standards():
        done.add(std["id"])
        if std["id"] in NOT_SEGMENTED:
            continue
        regions, units = segment_standard(std)
        (later if std["id"] in SEGMENTED_LATER else rows).append((std["id"], regions, units, []))
    for doc in texts.PURCHASED:
        if doc.std_id not in done:
            regions, units = segment_text(doc, ROOT)
            rows.append((doc.std_id, regions, units, []))
    return rows + later
