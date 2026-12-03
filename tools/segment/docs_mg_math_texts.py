"""Docs、MG、Math の規格の全文（pdftotext で抜き出した .txt と、その行を写した .md）から取り出す範囲。

text_spans.py が読む。範囲は、目次、適用範囲、用語と定義と、検査と規則が根拠にする節である。根拠の節の一覧は、
docs/waiso/translation.md「Docs、MG、Math の規格で検査と規則が根拠にする節」にある。
FREE は無料の原文（docs/sources/standards/ の下）、PURCHASED は購入した本文（.work/waiso-auth/purchased/text/）
である。購入した本文のユニットは、docs/md-ref/WAISO-JP/{群}/{規格}/ に書く（決定 64）。
"""
import re

from text_spans import Span, TextDoc

MG_SOURCES = "docs/sources/standards/management"
MATH_SOURCES = "docs/sources/standards/math"
NOTATION_SOURCES = f"{MATH_SOURCES}/notation"
DOC_SOURCES = "docs/sources/standards/document-structure"
PURCHASED_TEXT = ".work/waiso-auth/purchased/text"

# 購入した本文の各ページの、使用許諾の行。購入した人の名前と注文の番号を含むので、ユニットに入れない。
LICENCE = [r"(?:.*\s)?Licensed to .*", r"ISO Store Order: .*",
           r"Single user licence only, copying and networking prohibited\."]


# 全文を markdown に写したファイルの、ページの見出しと、テキストのブロックの記号の行
# （docs/sources/standards/math/notation/README.md「全文の Markdown の書き方」）
MARKDOWN_PAGES = [r"## PDF の \d+ ページ.*", r"```(?:text)?"]


def ecss_furniture(code, date):
    """ECSS の規格の各ページの頭の、規格の記号と日付の行。"""
    return [code, date]


def heading(number, title):
    """ECSS の形の見出し。番号の行と、表題の行が続く。"""
    return (number, title)


def annex(letter, title=r".*"):
    return (rf"Annex {letter} \((?:normative|informative)\)", title)


def nasa_furniture(code):
    """NASA の NODIS の PDF の各ページの頭と足の行。code は、頭の行の規格の記号の正規表現である。"""
    return [rf"(?:{code} -- \S+\s+)?(?:This document does not bind the public, except as authorized by law or as\s+)?"
            r"Page \d+ of \d+",
            r"incorporated into a contract\. This document is uncontrolled when printed\. Check",
            r"the NASA Online Directives Information System \(NODIS\) Library to verify that",
            r"this is the correct version before use: https://nodis3\.gsfc\.nasa\.gov\.",
            r"\| NODIS Library \| Program Formulation\(7000s\) \| Search \|"]


def nasa_spans(cited):
    """NASA の NPR と NID の範囲。目次、P.2 Applicability（適用範囲）、附属書 A の定義と、根拠の節。"""
    return [Span("toc", "toc", "Table of Contents", ("Preface", "P.1 Purpose", r"(?!P\.2 ).*")),
            Span("P.2", "scope", "P.2 Applicability", "P.3 Authority"),
            Span("appendix-a", "terms", "Appendix A. Definitions", "Appendix B. Acronyms")] + cited


# NPR 7120.5F と NID 7120.148 の、JCL の箇条（WR-14、WR-19。決定 66 で NID の同じ箇条を優先する）
NASA_JCL = [Span("2.4.3.1", "body", r"2\.4\.3\.1 At KDP B:", r"2\.4\.3\.2 .*"),
            Span("2.4.4.2", "body", r"2\.4\.4\.2 At KDP C, Mission Directorates shall plan.*", r"2\.4\.4\.5 .*",
                 each=r"(2\.4\.4\.[34]) .*")]


FREE = [
    # ECSS-M-ST-10C Rev.1 Space project management — Project planning and implementation
    TextDoc("ECSS-M-ST-10C Rev.1", f"{MG_SOURCES}/planning/ecss-2009-m-st-10c-rev1-project-planning.txt",
            ecss_furniture(r"ECSS-M-ST-10C Rev\. 1", r"6 March 2009"), [
                Span("toc", "toc", "Table of contents", "Introduction"),
                Span("1", "scope", heading("1", "Scope"), heading("2", "Normative references")),
                Span("3", "terms", heading("3", "Terms and definitions"), heading("4", "Principles"),
                     each=r"(3\.\d+(?:\.\d+)?)\s+\S.*"),
                Span("A.2.1", "body", r"A\.2\.1 Scope and content", r"A\.2\.2\s+Special remarks"),
                Span("C.2.1", "body", r"C\.2\.1 Scope and contents", r"C\.2\.2\s+Special remarks"),
                Span("D.2.1", "body", r"D\.2\.1 Scope and contents?", r"D\.2\.2\s+Special remarks"),
                Span("annex-h", "body", annex("H"), "Bibliography"),
            ]),
    # ECSS-M-ST-10-01C Space project management — Organization and conduct of reviews
    TextDoc("ECSS-M-ST-10-01C", f"{MG_SOURCES}/planning/ecss-2008-m-st-10-01c-reviews.txt",
            ecss_furniture(r"ECSS-M-ST-10-01C", r"15 November 2008"), [
                Span("toc", "toc", "Table of contents", heading("1", "Scope")),
                Span("1", "scope", heading("1", "Scope"), heading("2", "Normative references")),
                Span("3", "terms", heading("3", "Terms, definitions and abbreviated terms"),
                     heading("4", "Fundamentals of reviews"), each=r"(3\.\d+(?:\.\d+)?)\s+\S.*"),
                Span("5.6", "body", r"5\.6\s+RID processing and action item follow-up", annex("A")),
            ]),
    # ECSS-M-ST-60C Space project management — Cost and schedule management
    TextDoc("ECSS-M-ST-60C", f"{MG_SOURCES}/schedule-cost/ecss-2008-m-st-60c-cost-schedule.txt",
            ecss_furniture(r"ECSS-M-ST-60C", r"31 July 2008"), [
                Span("toc", "toc", "Table of contents", "Introduction"),
                Span("1", "scope", heading("1", "Scope"), heading("2", "Normative references")),
                Span("3", "terms", heading("3", "Terms, definitions and abbreviated terms"),
                     heading("4", "Cost and schedule management"), each=r"(3\.\d+(?:\.\d+)?)\s+\S.*"),
                Span("5.2", "body", r"5\.2 Schedule control", r"5\.3 Schedule reporting"),
                Span("B.2.1", "body", r"B\.2\.1 Scope and content", r"B\.2\.2\s+Special remarks"),
                Span("C.2.1", "body", r"C\.2\.1 Scope and content", r"C\.2\.2\s+Special remarks"),
                Span("annex-g", "body", annex("G"), annex("H")),
            ]),
    # ECSS-M-ST-80C Space project management — Risk management。図 5-5 と 5-6 は 5.2.1 にある。
    # 5.2.2 の見出しの番号は、ページの頭の規格の記号と同じ行にある。
    TextDoc("ECSS-M-ST-80C", f"{MG_SOURCES}/risk/ecss-2008-m-st-80c-risk-management.txt",
            ecss_furniture(r"ECSS-M-ST-80C", r"31 July 2008"), [
                Span("toc", "toc", "Table of contents", "Introduction"),
                Span("1", "scope", heading("1", "Scope"), heading("2", "Normative references")),
                Span("3", "terms", heading("3", "Terms, definitions and abbreviated terms"),
                     heading("4", "Principles of risk management"), each=r"(3\.\d+(?:\.\d+)?)\s+\S.*"),
                Span("5.2.1", "body", (r"5\.2\.1\s+Step 1: Define risk management", "implementation requirements"),
                     r"5\.2\.2\s+ECSS-M-ST-80C"),
                Span("annex-b", "body", annex("B"), annex("C")),
                Span("annex-c", "body", annex("C"), annex("D")),
            ]),
    # NPR 7120.5F NASA Space Flight Program and Project Management Requirements
    TextDoc("NPR 7120.5F", f"{MG_SOURCES}/planning/nasa-2021-npr-7120-5f-program-project-management.txt",
            nasa_furniture(r"NPR 7120\.5F"), nasa_spans(NASA_JCL)),
    # NID 7120.148（NPR 7120.5F の暫定の指令）
    TextDoc("NID 7120.148", f"{MG_SOURCES}/planning/nasa-2024-nid-7120-148-program-project-management.txt",
            nasa_furniture(r"N(?:PR 7120\.5F|ID 7120\.148)"), nasa_spans(NASA_JCL)),
    # NPR 7123.1D NASA Systems Engineering Processes and Requirements
    TextDoc("NPR 7123.1D", f"{MG_SOURCES}/planning/nasa-2023-npr-7123-1d-systems-engineering.txt",
            nasa_furniture(r"NPR 7123\.1D"), nasa_spans([])),
    # GAO-16-89G Schedule Assessment Guide。適用範囲の章がないので、目的と読者を述べた Preface を適用範囲にする。
    TextDoc("GAO-16-89G", f"{MG_SOURCES}/schedule-cost/gao-2015-16-89g-schedule-assessment-guide.txt",
            [r"Page [ivxlc\d]+\s+GAO-16-89G Schedule Assessment Guide"], [
                Span("toc", "toc", "CONTENTS", "ACRONYMS AND ABBREVIATIONS"),
                Span("preface", "scope", "PREFACE", "CONTENTS", after=""),
                Span("best-practice-2", "body", "BEST PRACTICE 2", "BEST PRACTICE 3"),
                Span("best-practice-5", "body", "BEST PRACTICE 5", "BEST PRACTICE 6"),
                Span("best-practice-7", "body", "BEST PRACTICE 7", "BEST PRACTICE 8"),
                Span("appendix-iv", "body", "APPENDIX IV", "APPENDIX V"),
                Span("appendix-vi", "body", "APPENDIX VI", "APPENDIX VII"),
                Span("glossary", "terms", "GLOSSARY"),
            ]),
    # GAO-20-195G Cost Estimating and Assessment Guide。表 23 と、表 23 の後の p. 258 の段落（WR-11〜13）。
    TextDoc("GAO-20-195G", f"{MG_SOURCES}/schedule-cost/gao-2020-20-195g-cost-estimating-guide.txt",
            [r"Page [ivxlc\d]+\s+GAO-20-195G Cost Estimating and Assessment Guide", "Letter",
             r"Chapter \d+: [^.]*:", "Execution", "Glossary"], [
                Span("toc", "toc", "Contents", "Acronyms and Abbreviations"),
                Span("preface", "scope", r"441 G St\. N\.W\.\s+To use public funds effectively.*",
                     r"Introduction\s+Developing reliable cost estimates.*"),
                Span("table-23", "body", r"Table 23: EVM Performance Indexes\s+Formula\s+Indicator",
                     r"Graph the Data to\s+In addition to the performance indexes.*"),
                Span("glossary", "terms", r"Glossary\s+Glossary", r"References\s+References"),
            ]),
    # JCGM 100:2008 Evaluation of measurement data — Guide to the expression of uncertainty in measurement
    TextDoc("JCGM 100", f"{MATH_SOURCES}/uncertainty/jcgm-2008-100-gum.txt",
            [r"(?:\d+\s+)?© JCGM 2008 – All rights reserved(?:\s+\d+)?", r"JCGM 100:2008(?:\(E\))?.*"], [
                Span("toc", "toc", r"Contents\s+Page", "Foreword"),
                Span("1", "scope", "1 Scope", "2 Definitions"),
                Span("2", "terms", "2 Definitions", "3 Basic concepts", each=r"(2\.\d+(?:\.\d+)?)(?:\s+\S.*)?"),
                Span("5.1.2", "body", r"5\.1\.2\s+The\s+combined.*", r"5\.1\.3\s.*"),
                Span("7.2.6", "body", r"7\.2\.6\s.*", r"7\.2\.7\s.*"),
            ]),
    # OpenMath 2.0 Revision 2。適用範囲の章がないので、1 章 Introduction to OpenMath を適用範囲にする。
    TextDoc("OpenMath 2.0", f"{MATH_SOURCES}/markup/openmath-2019-20r2-standard.txt", [], [
                Span("toc", "toc", "Contents", "Chapter 1"),
                Span("1", "scope", ("Chapter 1", "Introduction to OpenMath"), "Chapter 2"),
            ]),
    # ISO/IEC Directives, Part 2（2021、第 9 版、版の比較 RLV）。附属書 B は、対数の書き方の表を含む（WT-3）。
    TextDoc("ISO/IEC Directives Part 2", f"{DOC_SOURCES}/iso-iec-2021-directives-part2-cta.txt",
            [r"–\s*\d+\s*–\s+ISO/IEC DIR 2 RLV © ISO/IEC 2021", r"ISO/IEC DIR 2 RLV © ISO/IEC 2021\s+–\s*\d+\s*–"], [
                Span("toc", "toc", "CONTENTS", "INTRODUCTORY CLAUSES TO THE ISO/IEC DIRECTIVES, PART 2"),
                Span("1", "scope", "1 Scope", "2 Normative references"),
                Span("3", "terms", "3 Terms and definitions", "GENERAL PRINCIPLES",
                     each=r"(3\.\d+(?:\.\d+)?)(?:\s+\S.*)?"),
                Span("4", "body", "4 Objective of standardization", "5 Principles"),
                Span("5.6", "body", r"5\.6 Consistency", r"5\.7 Avoidance.*"),
                Span("6.4", "body", r"6\.4 Subdivision of the subject matter within an individual document",
                     r"6\.5 Supplementary content"),
                Span("9.3", "body", r"9\.3 Quantities, units, symbols and signs", r"9\.4 Values.*"),
                Span("22.3.2", "body", r"22\.3\.2 Subdivision", r"22\.3\.3 Hanging paragraphs"),
                Span("22.3.3", "body", r"22\.3\.3 Hanging paragraphs", r"22\.4 Referencing"),
                Span("27.5", "body", r"27\.5 Specific principles and rules", r"28 Figures"),
                Span("annex-b", "body", ("Annex B", r"\(normative\)"), ("Annex C", r"\(normative\)"), table=True),
            ]),
    # Knuth、Larrabee、Roberts の Mathematical Writing（1989）。§1 の点 1〜3（WT-8〜WT-10）は、PDF の 3 ページにある。
    # 点 3 の文は、点 2 の例の行の後に続く。そこで、前書きの文と点 1〜3 を、§1 の番号を ID に持つ 1 個のユニットにする。
    TextDoc("Knuth 1989", f"{NOTATION_SOURCES}/knuth-1989-mathematical-writing-01.md", MARKDOWN_PAGES, [
                Span("1", "body",
                     r"The following points are especially important, in your instructor’s view:",
                     r"4\. The statement just preceding a theorem, algorithm, etc\., should be .*"),
            ]),
    # Inglis、Aberdein の Beauty Is Not Simplicity（2015）。5.2 The Four Factors（WT-28）は、PDF の 13 と 14 ページにある。
    TextDoc("Inglis 2015", f"{NOTATION_SOURCES}/inglis-2015-beauty-04.md",
            MARKDOWN_PAGES + [r"Downloaded from https://academic\.oup\.com/.*", r"\d+ • Inglis and Aberdein",
                              r"Beauty Is Not Simplicity • \d+"], [
                Span("5.2", "body", r"5\.2\. The Four Factors .*", r"5\.3\. Correlates of Beauty .*"),
            ]),
]

def iso_copyright(year, *bodies):
    """購入した ISO の本文の、ページの頭と足の著作権の行。pdftotext が「©」を U+FFFD か「c」で書いた行がある。"""
    names = "|".join(bodies or ("ISO/IEC",))
    return [rf"(?:[ivxlc\d]+\s+)?(?:c\s+|© )?(?:(?:{names}) {year}|{year} (?:{names}))\s*-+\s*All rights reserved(?:\s+[ivxlc\d]+)?"]


# 箇条の番号と名前とページ番号を並べた柱（「4.2 Definitions of terms  7」「2  Scope」「1. Scope  1」）
SECTION_EDGES = [r"(?:\d+|[A-Z])(?:\.\d+)*\.?\s.*\S\s{2}[ivxlc\d]+", r"(?:\d+|[A-Z])\.(?:\d+\.)*\s+\S.*",
                 r"[ivxlc\d]+\s{2}\S.*"]


def entry(number, following):
    """ISO/IEC/IEEE 24765 の 1 項目。following は、次の項目の番号である。"""
    return Span(number, "terms", re.escape(number), re.escape(following))


PURCHASED = [
    # ISO/IEC/IEEE 24748-1:2024。表 1 は 4.3.2 にある（WR-18）。
    TextDoc("ISO/IEC/IEEE 24748-1", f"{PURCHASED_TEXT}/ISO_IEC_IEEE_24748-1_2024(en).txt",
            LICENCE + [r"(?:International Standard\s+)?ISO/IEC/IEEE 24748-1:2024\(en\)"]
            + iso_copyright(2024, "ISO/IEC", "IEEE"), [
                Span("toc", "toc", r"Contents\s+Page", "Foreword"),
                Span("1", "scope", "1 Scope", "2 Normative references"),
                Span("3", "terms", "3 Terms and definitions", "4 Life cycle-related concepts", each=r"(3\.\d+)"),
                Span("4.3.2", "body", r"4\.3\.2 System life cycle stages", r"4\.3\.3 Stages in a SoI and its enabling systems"),
                Span("5.1", "body", r"5\.1 General", r"5\.2 Concept stage"),
                Span("A.9.3", "body", r"A\.9\.3 Recursive application of processes",
                     r"A\.9\.4 Concurrent application of processes"),
            ]),
    # ISO/IEC/IEEE 24765:2017。Docs の規則が根拠にする項目だけを取り出す。目次、適用範囲、ほかの項目は、
    # 試し読みの原文から作ったユニットにある（docs/sources/standards/software/vocabulary/）。
    TextDoc("ISO/IEC/IEEE 24765", f"{PURCHASED_TEXT}/ISO_IEC_IEEE_24765_2017(en).txt",
            LICENCE + [r"ISO/IEC/IEEE 24765:2017\(E\)"] + iso_copyright(2017, "ISO/IEC", "IEEE"), [
                entry("3.686", "3.687"), entry("3.798", "3.799"), entry("3.1123", "3.1124"),
                entry("3.1909", "3.1910"), entry("3.2913", "3.2914"), entry("3.2958", "3.2959"),
                entry("3.3035", "3.3036"), entry("3.3412", "3.3413"), entry("3.4168", "3.4169"),
                entry("3.4169", "3.4170"), entry("3.4409", "3.4410"),
            ]),
    # ISO/IEC 10967-1:2012 Language independent arithmetic — Part 1。5.2 の注記 2 と 5.2.1〜5.2.4、A.6（WT-14、WT-17）。
    TextDoc("ISO/IEC 10967-1", f"{PURCHASED_TEXT}/ISO_IEC_10967-1_2012(en).txt",
            LICENCE + [r".*ISO/IEC 10967-1:2012\(E\).*", "INTERNATIONAL STANDARD"] + iso_copyright(2012), [
                Span("toc", "toc", "Contents", "Foreword"),
                Span("1", "scope", "1 Scope", "2 Conformity"),
                Span("4", "terms", "4 Symbols and definitions", r"5 Specifications for integer and floating point.*",
                     each=r"(4\.\d+(?:\.\d+)*)(?:\s+\S.*)?"),
                Span("5.2", "body", r"5\.2 Floating point datatypes and operations", r"5\.2\.5 Floating point result function",
                     each=r"(5\.2\.\d) \S.*"),
                Span("A.6", "body", r"A\.6 Accuracy relaxation for add, subtract, multiply, and divide",
                     r"A\.7 Accuracy relaxation for floating point conversion"),
            ], edges=SECTION_EDGES),
    # ISO/IEC 10967-2:2001 Part 2: Elementary numerical functions。5.3.1、5.3.6、A.1（WT-15）。
    TextDoc("ISO/IEC 10967-2", f"{PURCHASED_TEXT}/ISO_IEC_10967-2_2001(en).txt",
            LICENCE + [r".*ISO/IEC 10967-2:2001\(E\).*"] + iso_copyright(2001), [
                Span("toc", "toc", "Contents", "Foreword"),
                Span("1", "scope", "1 Scope", "2 Conformity"),
                Span("4", "terms", "4 Symbols and definitions", r"5 Specifications for integer and floating point operations",
                     each=r"(4\.\d+(?:\.\d+)*)(?:\s+\S.*)?"),
                Span("5.3.1", "body", r"5\.3\.1 Maximum error requirements", r"5\.3\.2 Sign requirements"),
                Span("5.3.6", "body", r"5\.3\.6 Operations for exponentiations and logarithms",
                     r"5\.3\.7 Introduction to operations for trigonometric elementary functions"),
                Span("A.1", "body", r"A\.1 Maximum error relaxation", r"A\.2 Extra accuracy requirements relaxation"),
            ], edges=SECTION_EDGES),
    # ISO/IEC 10967-3:2006 Part 3: Complex integer and floating point arithmetic。5.2.1 と附属書 A（WT-16）。
    TextDoc("ISO/IEC 10967-3", f"{PURCHASED_TEXT}/ISO_IEC_10967-3_2006(en).txt",
            LICENCE + [r".*ISO/IEC 10967-3:2006\(E\).*"] + iso_copyright(2006), [
                Span("toc", "toc", "Contents", "Foreword"),
                Span("1", "scope", "1 Scope", "2 Conformity"),
                Span("4", "terms", "4 Symbols and definitions", r"5 Specifications for imaginary and complex.*",
                     each=r"(4\.\d+(?:\.\d+)*)(?:\s+\S.*)?"),
                Span("5.2.1", "body", r"5\.2\.1 Maximum error requirements", r"5\.2\.2 \S.*"),
                Span("annex-a", "body", "Annex A", "Annex B"),
            ], edges=SECTION_EDGES),
    # ISO/IEC 13568:2002 Z formal specification notation。5.2（図 1 と 5.2.1、5.2.5）と 6.1（WT-18、WT-19）。
    TextDoc("ISO/IEC 13568", f"{PURCHASED_TEXT}/ISO_IEC_13568_2002(en).txt",
            LICENCE + [r"(?:\S.*\s+)?ISO/IEC 13568:2002\(E\)(?:\s+\S.*)?"] + iso_copyright(r"2002"), [
                Span("toc", "toc", r"Contents\s+Page", "Foreword"),
                Span("1", "scope", "1 Scope", "2 Normative references"),
                Span("3", "terms", "3 Terms and definitions", "4 Metalanguages",
                     each=r"(3\.\d+(?:\.\d+)*)(?:\s+\S.*)?"),
                Span("5.2", "body", r"5\.2 Conformance requirements", r"5\.3 Structure of this document",
                     each=r"(5\.2\.\d) \S.*"),
                Span("6.1", "body", r"6\.1 Introduction", r"6\.2 Formal definition of Z characters"),
            ]),
    # ISO/IEC 13568:2002/Cor 1:2007 の 6.1 の訂正（WT-19）
    TextDoc("ISO/IEC 13568", f"{PURCHASED_TEXT}/ISO_IEC_13568_2002_Cor_1_2007(en).txt",
            LICENCE + [r"ISO/IEC 13568:2002/Cor\.1:2007\(E\)"] + iso_copyright(2007), [
                Span("cor1-6.1", "body", r"Page 18, in 6\.1", r"Page 19, in 6\.2"),
            ]),
    # ISO/IEC 14977:1996 Extended BNF。2 段組みの原文で、文字は画像から読み取った文字である。
    # 4（4.2〜4.21）、7.8、8.1（WT-20〜WT-22）。
    TextDoc("ISO/IEC 14977", f"{PURCHASED_TEXT}/ISO_IEC_14977_1996(en).txt",
            LICENCE + [r"ISO/IEC 14977 : 1996\(E\).*", r"(?:@|©) ISO/IEC",
                       # 目次と同じページにある、著作権の案内の行
                       r"All rights reserved\. Unless otherwise specified, no part of", r"this publication may be",
                       r"reproduced or utilized in any form or by any means, electronic or mechanical, including",
                       r"photocopying and microfilm, without permission in writing from the publisher\.",
                       r"Printed in Switzerland", r"ISOLIEC Copyright Office.*"], [
                Span("toc", "toc", "Contents", "Foreword"),
                Span("1", "scope", "1 Scope", "2 Normative references"),
                Span("3", "terms", "3 Definitions", r"4 The form of each syntactic element of Ex-"),
                Span("4", "body", r"4 The form of each syntactic element of Ex-", r"5\.1 General", each=r"(4\.\d+) \S.*"),
                Span("7.8", "body", r"7\.8 Invalid character sequences", r"8 Examples"),
                Span("8.1", "body", r"8\.1 The syntax of Extended BNF", r"8\.2 Extended BNF used to define itself.*"),
            ], column=60),
    # ISO/IEC 40314:2016 MathML 3.0 2nd Edition。適用範囲の章はない。2.3.1、2.3.2、A.1、A.2（WT-23〜WT-25）。
    # A.2.1〜A.2.6 は RELAX NG のスキーマのコードなので取り出さない。
    TextDoc("ISO/IEC 40314", f"{PURCHASED_TEXT}/ISO_IEC_40314_2016(en).txt",
            LICENCE + [r"(?:\S.*\s+)?ISO/IEC 40314:2016\(E\)"] + iso_copyright(2016), [
                Span("toc", "toc", "Contents", ("Chapter 1", "Introduction")),
                Span("2.3.1", "body", r"2\.3\.1 MathML Conformance", r"2\.3\.3 Attributes for unspecified data",
                     each=r"(2\.3\.\d(?:\.\d)?) \S.*"),
                Span("A.1", "body", r"A\.1 Use of MathML as Well-Formed XML", r"A\.2 Using the RelaxNG Schema for MathML3"),
                Span("A.2", "body", r"A\.2 Using the RelaxNG Schema for MathML3", r"A\.2\.1 Full MathML"),
                Span("glossary", "terms", r"Glossary \(Non-Normative\)", r"\S.*\(Non-Normative\)"),
            ], edges=[r"\d+\s+Chapter \d+\. .*", r"\d+\s+Appendix [A-Z]\. .*", r"(?:\d+|[A-Z])(?:\.\d+)*\.\s.*\s{2}\d+",
                      r"\d{1,3}"]),
    # ASD-STE100 Issue 9。Part 1 の節 1〜9。各節の頭の規則の一覧は節のユニットに残し、規則ごとの説明を
    # 1 規則 1 ユニットにする（Span の each_from）。
    TextDoc("ASD-STE100", f"{PURCHASED_TEXT}/ASD-STE100_ISSUE9.txt",
            ["ASD-STE100 Simplified Technical English", r"\d{4}-\d{2}-\d{2}", r"Issue 9\s+.+\s+Page \S+",
             r"Page \S+\s+.+\s+Issue 9", "Blank Page"], [
                Span("toc", "toc", r"Table of contents\s+---", "Subject-to-rule index"),
                Span("general-introduction", "scope", "General introduction", "Acknowledgments and dedication"),
            ] + [Span(f"section-{n}", "body", rf"Section {n} - {title}", end, after="general-introduction",
                      each=rf"Rule ({n}\.\d+)\b.*", each_id="rule-{}", each_from=2)
                 for n, title, end in [
                     (1, "Words", "Section 2 - Multi-word nouns"), (2, "Multi-word nouns", "Section 3 - Verbs"),
                     (3, "Verbs", "Section 4 - Sentences"), (4, "Sentences", "Section 5 - Procedural writing"),
                     (5, "Procedural writing", "Section 6 - Descriptive writing"),
                     (6, "Descriptive writing", "Section 7 - Safety instructions"),
                     (7, "Safety instructions", "Section 8 - Punctuation and word count"),
                     (8, "Punctuation and word count", "Section 9 - Writing practices"),
                     (9, "Writing practices", "Part 2 - Dictionary")]]),
]
