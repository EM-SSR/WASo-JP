"""公用文の書き起こし（Official-Docs-JP）と PDF のテキストを、ページごとに比べる。

docs/translation/standard/bootstrap.md の「フェーズ 0 の確認」を実行する。
使い方と出力の読み方は tools/check/README.md にある。
"""
import argparse
import difflib
import json
import re
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MD_ROOT = ROOT / "docs/md-ref/Official-Docs-JP"
ORDER_FILE = Path(__file__).resolve().parent / "official-docs-order.txt"
PDF_GLOB = "*公用文作成の考え方*.pdf"
CONTEXT = 15

# 柱（上端の見出し）とノンブル（下端のページ番号）の位置。A4 縦（高さ 842pt）で、
# 柱は y = 19〜32、ノンブルは y = 788〜798 に置かれ、本文は y = 75〜770 に収まる。
HEADER_BOTTOM = 40
FOOTER_TOP = 780

PAGE_NUMBER = re.compile(r"^(\([０-９0-9]+\)|- ?\d+ ?-|<\d+>|[ivx]+)$")
RUNNING_TITLES = {"公用文作成の考え方", "目次", "解説の見方", "関係資料一覧", "索引"}

PAGE_MARK = re.compile(r"<!--\s*p\.\s*(\d+)\s*-->")


# --- markdown -------------------------------------------------------------

def load_markdown_pages(md_root, order_file):
    """一覧の順にファイルを連結し、<!-- p. n --> の印でページに分ける。

    印のないファイルの先頭は、前のファイルの最後のページに続ける。
    """
    pages = {}
    page = None
    for rel in read_order(order_file):
        text = (md_root / rel).read_text(encoding="utf-8")
        pos = 0
        for m in PAGE_MARK.finditer(text):
            add_page_text(pages, page, text[pos:m.start()], rel)
            page = int(m.group(1))
            pages.setdefault(page, "")
            pos = m.end()
        add_page_text(pages, page, text[pos:], rel)
    return pages


def add_page_text(pages, page, chunk, rel):
    if page is None:
        if chunk.strip():
            raise SystemExit(f"{rel}: 最初のページの印より前に本文がある")
        return
    pages[page] = pages.get(page, "") + chunk + "\n"


def read_order(order_file):
    lines = order_file.read_text(encoding="utf-8").splitlines()
    return [ln.strip() for ln in lines if ln.strip() and not ln.startswith("#")]


TABLE_RULE = re.compile(r"^\s*\|?\s*:?-{3,}:?\s*(\|\s*:?-{3,}:?\s*)*\|?\s*$")
WHITESPACE = re.compile(r"\s+")


def normalize_markdown(text):
    """書式を取り除き、本文の文字だけを残す。"""
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    lines = []
    for line in text.splitlines():
        if TABLE_RULE.match(line) or re.fullmatch(r"\s*([-*_])(\s*\1){2,}\s*", line):
            continue
        line = re.sub(r"^\s*(>\s?)+", "", line)      # 引用
        line = re.sub(r"^\s*#{1,6}\s+", "", line)     # 見出し
        line = re.sub(r"^\s*[-*+]\s+", "", line)      # 箇条
        lines.append(line)
    text = "\n".join(lines)
    text = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", text)  # リンクは文字を残す
    text = re.sub(r"<[^>]+>", "", text)                      # HTML タグは中の文字を残す
    # 太字の対だけを外す。「03‐5253‐****」のような本文の * は残す
    text = re.sub(r"\*\*(?=\S)(.+?)(?<=\S)\*\*", r"\1", text)
    text = text.replace("|", "")
    text = re.sub(r"\\(.)", r"\1", text)                     # \ のエスケープ
    return WHITESPACE.sub("", text)


# --- PDF ------------------------------------------------------------------

def load_pdf_pages(pdf_path):
    """各ページのテキストを、柱とノンブルを除いて返す。

    位置の帯に入った行のうち、柱とノンブルの形に合う行だけを除く。
    帯に入っても形に合わない行は本文に残し、warnings に記録する。
    """
    import pymupdf

    pages, warnings = {}, []
    with pymupdf.open(pdf_path) as doc:
        for index, page in enumerate(doc, 1):
            kept = []
            for block in page.get_text("dict")["blocks"]:
                for line in block.get("lines", []):
                    text = "".join(span["text"] for span in line["spans"])
                    if not text.strip():
                        continue
                    y0, y1 = line["bbox"][1], line["bbox"][3]
                    if y1 < HEADER_BOTTOM or y0 > FOOTER_TOP:
                        if is_running_line(text):
                            continue
                        warnings.append(f"p. {index}: 上端か下端にある行を本文に残した：{text.strip()}")
                    kept.append(text)
            pages[index] = "\n".join(kept)
    return pages, warnings


def is_running_line(text):
    s = WHITESPACE.sub("", text)
    return bool(PAGE_NUMBER.match(s)) or "＞" in s or s in RUNNING_TITLES


def normalize_pdf(text):
    return WHITESPACE.sub("", text)


# --- 比較 -----------------------------------------------------------------

def compare(pdf_text, md_text):
    """difflib の差分を、前後 CONTEXT 字つきで返す。"""
    matcher = difflib.SequenceMatcher(None, pdf_text, md_text, autojunk=False)
    diffs = []
    for op, i1, i2, j1, j2 in matcher.get_opcodes():
        if op == "equal":
            continue
        diffs.append({
            "op": op,
            "pdf": pdf_text[i1:i2],
            "md": md_text[j1:j2],
            "before": pdf_text[max(0, i1 - CONTEXT):i1],
            "after": pdf_text[i2:i2 + CONTEXT],
        })
    return diffs


def run(pdf_path, md_root, order_file):
    pdf_pages, warnings = load_pdf_pages(pdf_path)
    md_pages = load_markdown_pages(md_root, order_file)
    result = {"pages": 0, "matched": [], "mismatched": [], "warnings": warnings}
    for page in sorted(set(pdf_pages) | set(md_pages)):
        x = normalize_pdf(pdf_pages.get(page, ""))
        y = normalize_markdown(md_pages.get(page, ""))
        result["pages"] += 1
        if x == y:
            result["matched"].append(page)
            continue
        result["mismatched"].append({
            "page": page,
            "pdf_chars": len(x),
            "md_chars": len(y),
            # 文字の多重集合が同じなら、違いは並び順だけである
            "same_multiset": Counter(x) == Counter(y),
            "diffs": compare(x, y),
        })
    return result


def print_text(result, out):
    print(f"ページ数: {result['pages']}", file=out)
    print(f"一致: {len(result['matched'])}", file=out)
    print(f"差分あり: {len(result['mismatched'])}", file=out)
    for w in result["warnings"]:
        print(f"注意: {w}", file=out)
    for page in result["mismatched"]:
        order = "並び順の違いのみ" if page["same_multiset"] else "文字の過不足あり"
        print(f"\n== p. {page['page']}（PDF {page['pdf_chars']} 字、markdown "
              f"{page['md_chars']} 字、{order}、差分 {len(page['diffs'])} 箇所）", file=out)
        for d in page["diffs"]:
            print(f"  [{d['op']}] …{d['before']}【PDF:{d['pdf']}｜MD:{d['md']}】{d['after']}…",
                  file=out)


def main():
    parser = argparse.ArgumentParser(description="Official-Docs-JP と PDF のテキストをページごとに比べる")
    parser.add_argument("--pdf", type=Path, help="公用文の PDF。省略すると docs/pdf/ から探す")
    parser.add_argument("--md-root", type=Path, default=MD_ROOT)
    parser.add_argument("--order", type=Path, default=ORDER_FILE)
    parser.add_argument("--json", action="store_true", help="結果を JSON で出す")
    args = parser.parse_args()

    pdf = args.pdf or next((ROOT / "docs/pdf").glob(PDF_GLOB), None)
    if pdf is None:
        raise SystemExit("docs/pdf/ に公用文の PDF がない")
    result = run(pdf, args.md_root, args.order)

    sys.stdout.reconfigure(encoding="utf-8")
    if args.json:
        json.dump(result, sys.stdout, ensure_ascii=False, indent=2)
        print()
    else:
        print_text(result, sys.stdout)
    return 0 if not result["mismatched"] else 1


if __name__ == "__main__":
    sys.exit(main())
