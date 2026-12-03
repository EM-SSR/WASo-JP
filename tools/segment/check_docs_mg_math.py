"""Docs、MG、Math の規格の切り分けについて、計画のフェーズ 1 の合格基準のうち 5 個を確認する。

計画は docs/waiso-auth/profiles/bootstrap-docs-management-math.md である。standards.py を実行した後に、
リポジトリーのルートで次を実行する。<前の出力> は、切り分けの前の units.jsonl と batches.json を写した
ディレクトリーである。

    python tools/segment/check_docs_mg_math.py <前の出力>

確認する項目は、次の 5 個である。一つでも成り立たなければ、終了コード 1 を返す。

1. 原文を全て含む：追加した全ての規格で、取り出した範囲ごとの原文の語数と、ユニットの語数の和が等しい
2. 根拠の節：docs/waiso/translation-docs-management-math.md の表の全てのユニットが、units.jsonl にある
3. 購入した本文：購入した本文の全てのユニットが、docs/md-ref/WAISO-JP/{群}/{規格}/ の下にあり、
   使用許諾の行を含まない
4. 既にあるユニットとバッチ：ID と語数が、切り分けの前と同じである（check_unchanged.py）
5. ログのパス：3 本のドキュメントに、path_rev と path_term の式のパスが書いてあり、docs/waiso/log/ と
   docs/waiso-auth/log/reviews/ の記録が、その式のパスにある
"""
import argparse
import csv
import json
import re
import sys
from collections import Counter
from pathlib import Path

import check_unchanged
import docs_mg_math
from docs_mg_math_texts import PURCHASED_TEXT
from md_ref_units import HEAD, MD_REF
from waiso_units import ROOT, slug

UNITS = ROOT / ".work/units/waiso"
CITED = ROOT / "docs/waiso/translation-docs-management-math.md"
CITED_SECTION = "## 検査と規則が根拠にする節"
LICENCE = re.compile(r"Licensed to|ISO Store Order|Single user licence")


def report(name, bad):
    for line in bad[:20]:
        print(f"    {line}")
    print(f"  {name}: {'成り立つ' if not bad else f'成り立たない（{len(bad)} 件）'}")
    return not bad


def source_coverage():
    """項目 1。docs_mg_math.py で分け直し、範囲ごとに語数を比べる。"""
    bad, n_std = [], 0
    with open(docs_mg_math.STANDARDS, encoding="utf-8", newline="") as f:
        added = [s for s in csv.DictReader(f, delimiter="\t") if s["group"].startswith(docs_mg_math.GROUPS)]
    rows = {sid: (regions, units) for sid, regions, units, _ in docs_mg_math.segment_group()}
    for std in added:
        if std["id"] in docs_mg_math.NOT_SEGMENTED or std["publisher"] in docs_mg_math.NOT_TRANSLATED:
            continue
        n_std += 1
        if std["id"] not in rows:
            bad.append(f"ユニットがない規格: {std['id']}")
            continue
        regions, units = rows[std["id"]]
        src, got = Counter(), Counter()
        for r in regions:
            src[r.loc] += r.words
        for u in units:
            for b in u.blocks:
                got[b.loc] += b.words
        bad += [f"{std['id']} {loc}: 原文 {src[loc]}、ユニット {got[loc]}"
                for loc in set(src) | set(got) if src[loc] != got[loc]]
    print(f"  追加した規格 {len(added)} 本のうち、ユニットにした規格: {n_std} 本")
    return report("1. 原文を全て含む", bad)


def cited_rows():
    """translation-docs-management-math.md の、根拠の節の表の (規格, 節, ユニットの ID の列)。"""
    text = CITED.read_text(encoding="utf-8")
    section = text.split(CITED_SECTION, 1)[1].split("\n## ", 1)[0]
    rows = []
    for line in section.splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) == 5 and cells[0] not in ("規格", "---"):
            rows.append((cells[0], cells[1], [i.strip() for i in cells[4].split("、")]))
    return rows


def cited_sections(units):
    """項目 2。"""
    have = {(u["standard"], u["id"].split("#")[0]) for u in units}
    rows = cited_rows()
    bad = [f"{std} {clause}: ユニット {uid} がない" for std, clause, ids in rows for uid in ids
           if (std, uid) not in have]
    print(f"  表の節: {len(rows)} 行、ユニット {sum(len(ids) for _, _, ids in rows)} 個")
    return report("2. 一覧の全ての節が、どれかのユニットに入る", bad)


def purchased_files(units, groups):
    """項目 3。units.jsonl の購入した本文のユニットと、md-ref のファイルの先頭のコメントを突き合わせる。"""
    want = {(u["standard"], u["id"]) for u in units if u["source"].startswith(PURCHASED_TEXT + "/")}
    found, bad = set(), []
    for p in MD_REF.rglob("*.en.md"):
        text = p.read_text(encoding="utf-8")
        if not text.startswith(HEAD):
            continue
        m = re.match(re.escape(HEAD) + r"(\S+) \| standard: (.+?) \| kind:", text)
        std, uid = m.group(2), m.group(1)
        rel = p.relative_to(MD_REF).parts
        if rel[:2] != (groups.get(std, "?"), slug(std)):
            bad.append(f"置き場所が違う: {p.relative_to(ROOT).as_posix()}")
        if LICENCE.search(text):
            bad.append(f"使用許諾の行がある: {p.relative_to(ROOT).as_posix()}")
        found.add((std, uid))
    bad += [f"ファイルがない: {s} {i}" for s, i in sorted(want - found)]
    bad += [f"units.jsonl にない: {s} {i}" for s, i in sorted(found - want)]
    print(f"  購入した本文のユニット: {len(want)} 個、md-ref のファイル: {len(found)} 個")
    return report("3. 購入した本文の全てのユニットが、docs/md-ref/WAISO-JP/{群}/{規格}/ にある", bad)


def unchanged(before):
    """項目 4。"""
    bad = (check_unchanged.compare_units(check_unchanged.load_units(before), check_unchanged.load_units(UNITS))
           + check_unchanged.compare_batches(check_unchanged.load_batches(before),
                                             check_unchanged.load_batches(UNITS)))
    return report("4. 既にあるユニットとバッチの ID と語数が、切り分けの前と同じである", bad)


def review_range(i):
    """code.md の range(i)。"""
    lo = 32 * ((i - 1) // 32) + 1
    return f"reviews-{lo}-{lo + 31}"


def log_paths(groups):
    """項目 5。ドキュメントのパスの記述と、ディスクの上の記録の場所を確認する。"""
    bad = []
    docs = {
        "docs/waiso/translation.md": ["docs/waiso/log/terms/{群}/terms-{規格}.json"],
        "docs/waiso/log/README.md": ["waiso/log/reviews/{範囲}/review-{ID}.json", "waiso/log/terms/{群}/terms-{規格}.json",
                                     review_range(1), review_range(33)],
        "docs/waiso-auth/log/reviews/README.md": ["log/reviews/{範囲}/review-{ID}.json", review_range(1),
                                                  review_range(33)],
    }
    for doc, needles in docs.items():
        text = (ROOT / doc).read_text(encoding="utf-8")
        bad += [f"{doc} に「{n}」がない" for n in needles if n not in text]
    n_rev = 0
    for log in (ROOT / "docs/waiso/log/reviews", ROOT / "docs/waiso-auth/log/reviews"):
        for p in log.rglob("review-*.json"):
            m = re.fullmatch(r"review-(\d+)\.json", p.name)
            n_rev += 1
            if m and p.parent.name != review_range(int(m.group(1))):
                bad.append(f"範囲のディレクトリーが式と違う: {p.relative_to(ROOT).as_posix()}")
    by_slug = {slug(s): g for s, g in groups.items()}
    terms = list((ROOT / "docs/waiso/log/terms").rglob("terms-*.json"))
    for p in terms:
        std = p.stem.removeprefix("terms-")
        if p.parent.name != by_slug.get(std):
            bad.append(f"群のディレクトリーが式と違う: {p.relative_to(ROOT).as_posix()}")
    print(f"  レビューの記録 {n_rev} 本、用語の記録 {len(terms)} 本")
    return report("5. 3 本のドキュメントのログのパスが、code.md の式に一致する", bad)


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("before", help="切り分けの前の units.jsonl と batches.json を写したディレクトリー")
    args = ap.parse_args()
    with open(UNITS / "units.jsonl", encoding="utf-8") as f:
        units = [json.loads(line) for line in f if line.strip()]
    with open(docs_mg_math.STANDARDS, encoding="utf-8", newline="") as f:
        groups = {s["id"]: s["group"] for s in csv.DictReader(f, delimiter="\t")}
    ok = [source_coverage(), cited_sections(units), purchased_files(units, groups), unchanged(args.before),
          log_paths(groups)]
    print(f"合格基準の 5 個のうち、成り立つもの: {sum(ok)} 個")
    return 0 if all(ok) else 1


if __name__ == "__main__":
    sys.exit(main())
