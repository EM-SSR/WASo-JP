"""規格ごとに、ユニットに出る語の用語集の行 T|u を取り出す（docs/waiso/formalization.md「和訳」）。

用語集の各表の行のうち、英語の列の語が、その規格のユニットの原文に出るものを残す。
出力は .work/units/waiso/{規格}/glossary-subset.md で、元の表の見出しと列をそのまま使う。
"""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
GLOSSARY = ROOT / "docs" / "md-ref" / "WAISO-JP" / "glossary.md"
UNITS = ROOT / ".work" / "units" / "waiso"


def rows(text):
    """「| 英語 |」で始まる表の行。表が複数あるときは、最初の表の見出しを使い、全ての表の行を集める。"""
    head, out = None, []
    for line in text.splitlines():
        if line.startswith("| 英語 |") and head:
            continue
        if line.startswith("| 英語 |"):
            head = line
        elif head and line.startswith("|") and not set(line) <= set("|-: "):
            out.append(line)
    return head, out


def appears(english, source):
    """複数形と大文字の扱いは、検査 terms.py の en_pattern と同じにする。"""
    from terms import en_pattern
    # 英語の後の括弧は、同じ語を概念ごとに分ける注記で、原文には出ない
    english = re.sub(r"（[^）]*）", "", english)
    words = [w.strip() for w in re.split(r"[;,、]", english) if w.strip()]
    return any(en_pattern(w).search(source) for w in words)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--glossary", type=Path, default=GLOSSARY)
    parser.add_argument("--units", type=Path, default=UNITS)
    args = parser.parse_args()
    # 索引の glossary.md からリンクした表のファイルも読む（tools/check/terms.py の glossary_files と同じ規則）
    sys.path.insert(0, str(ROOT / "tools" / "check"))
    from terms import glossary_files

    head, lines = rows("\n".join(f.read_text(encoding="utf-8") for f in glossary_files(args.glossary)))
    by_std = {}
    for rec in map(json.loads, (args.units / "units.jsonl").read_text(encoding="utf-8").splitlines()):
        by_std.setdefault(rec["standard"], []).append(rec["text"])
    for std, texts in sorted(by_std.items()):
        source = "\n".join(texts)
        keep = [l for l in lines if appears(l.strip("|").split("|")[0], source)]
        folder = args.units / re.sub(r"[^a-z0-9]+", "-", std.lower()).strip("-")
        body = [f"# {std} の用語集の行（T|u）", "", f"元：docs/md-ref/WAISO-JP/glossary.md", "", head,
                "|" + "---|" * (head.count("|") - 1), *keep]
        (folder / "glossary-subset.md").write_text("\n".join(body) + "\n", encoding="utf-8")
        print(f"{std}：{len(keep)} 行")


if __name__ == "__main__":
    main()
