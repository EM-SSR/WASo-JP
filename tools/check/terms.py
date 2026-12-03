"""用語集の訳語が訳文に入っているかを調べる。

docs/translation/standard/glossary.md の最後の式を実行する。
用語ごとに、英語の語が原文にあり訳語が訳文にない組を出す。
使い方は tools/check/README.md にある。
"""
import argparse
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
GLOSSARY = ROOT / "docs/md-ref/glossary.md"
# 用語集の表の列。docs/translation/standard/glossary.md の (e, j, src, note) に当たる。
COLUMNS = ("英語", "訳語", "根拠", "注記")


# --- 用語集 ---------------------------------------------------------------

def split_row(line):
    """表の1行をセルに分ける。\\| はセルの区切りとみなさない。"""
    cells = re.split(r"(?<!\\)\|", line.strip().strip("|"))
    return [c.replace("\\|", "|").strip() for c in cells]


LINK = re.compile(r"\]\(([^)#\s]+\.md)\)")


def glossary_files(index):
    """用語集のファイルの列。index と、index からリンクした .md のうち「| 英語 | 訳語 |」の表を持つもの。

    表が大きい用語集は、glossary.md を索引にし、表を別のファイルに分ける（WAISO-JP の glossary/）。
    """
    files = [index]
    for target in LINK.findall(index.read_text(encoding="utf-8")):
        f = (index.parent / target).resolve()
        if f.is_file() and f not in files and "| 英語 | 訳語 |" in f.read_text(encoding="utf-8"):
            files.append(f)
    return files


def load_glossary(path):
    """英語、訳語、根拠、注記の4列の表を読み、{英語の語のリスト, 訳語} のリストを返す。

    英語の欄に「、」で並べた語は、どれか1つが原文にあれば当たりとする。
    英語と訳語の欄が両方埋まった行を使う。表は path とそのリンク先から読む（glossary_files）。
    """
    terms = []
    lines = [line for f in glossary_files(path) for line in f.read_text(encoding="utf-8").splitlines()]
    i = 0
    while i < len(lines) - 1:
        header = split_row(lines[i]) if lines[i].lstrip().startswith("|") else []
        if set(COLUMNS) <= set(header) and re.match(r"^\s*\|?\s*:?-", lines[i + 1]):
            col_en, col_ja = header.index("英語"), header.index("訳語")
            i += 2
            while i < len(lines) and lines[i].lstrip().startswith("|"):
                cells = split_row(lines[i])
                en = cells[col_en] if col_en < len(cells) else ""
                ja = cells[col_ja] if col_ja < len(cells) else ""
                if en and ja:
                    # 英語の後の括弧は、同じ語を概念ごとに分ける注記で、原文には出ない
                    words = [w.strip() for w in re.sub(r"（[^）]*）", "", en).split("、") if w.strip()]
                    terms.append({"en": words, "ja": ja, "qualified": "（" in en})
                i += 1
            continue
        i += 1
    return terms


# --- 検索 -----------------------------------------------------------------

def plain(text):
    """HTML コメント、タグ、太字の記号を外し、空白をそろえる。

    段落の境（空行）は ¶ に置き換え、英語の句が二つの段落にまたがって当たらないようにする。
    段落の中の改行は空白にする。原文には、行を折り返した段落がある。
    """
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    text = re.sub(r"<[^>]+>", "", text)
    text = text.replace("**", "")
    text = re.sub(r"\n[ \t]*\n\s*", " ¶ ", text)
    return re.sub(r"\s+", " ", text)


def en_pattern(word):
    """前後に英字が続かない箇所に当てる。複数形の s、es も当てる。

    大文字と小文字は区別しない。ただし、2 字目より後に大文字を持つ略語（DoE など）は区別する。
    区別しないと、DoE に複数形の s を付けた形が does に当たる。
    """
    body = r"\s+".join(map(re.escape, word.split()))
    # 複数形の es は、s、x、z、ch、sh で終わる語にだけ付く。plan に es を付けると planes に当たってしまう。
    plural = "(?:es)?" if re.search(r"(s|x|z|ch|sh)$", word, re.I) else "s?"
    flags = 0 if any(c.isupper() for c in word[1:]) else re.I
    return re.compile(rf"(?<![A-Za-z]){body}{plural}(?![A-Za-z])", flags)


def ja_contains(text, ja):
    return ja in text or ja.replace(" ", "") in text.replace(" ", "")


# --- 組 -------------------------------------------------------------------

def collect_pairs(paths):
    """引数を (原文, 訳文) の組にする。2つともディレクトリなら、同じ相対パスの .md を組にする。

    訳文に .md がなく .qmd があるときは、.qmd を組にする（WAISO-JP の訳文は qmd）。
    同じ相対パスに訳文がないときは、同じ名前（ユニットの ID）の訳文を、訳文のディレクトリーの下から探す。
    """
    if len(paths) % 2:
        raise SystemExit("原文と訳文を組で渡す（引数の数が奇数）")
    pairs = []
    for src, tgt in zip(paths[::2], paths[1::2]):
        if src.is_dir() and tgt.is_dir():
            # glossary-subset.md は tools/segment/glossary_subset.py が書く用語集の行で、ユニットではない
            # 訳文は、直下が 32 個を超える規格では箇条ごとのディレクトリーにある。組はユニットの ID（ファイル名）で作る
            targets = {p.stem: p for p in tgt.rglob("*.*") if p.suffix in (".md", ".qmd") and p.name != "README.md"}
            for s in sorted(p for p in src.rglob("*.md") if p.name != "glossary-subset.md"):
                t = tgt / s.relative_to(src)
                if not t.is_file() and t.with_suffix(".qmd").is_file():
                    t = t.with_suffix(".qmd")
                pairs.append((s, t if t.is_file() else targets.get(s.stem, t)))
        else:
            pairs.append((src, tgt))
    return pairs


def concepts(terms):
    """英語が同じ行をまとめる。括弧で概念ごとに分けた行は、どれか一つの訳語があれば当たりとする。

    どの概念の訳語が合うかは、原文の文脈で決まるので、レビューで判定する。
    括弧の付いた行しかない語は、原文が別の概念で使うと当てはまる行がないので、ここでは調べない。
    """
    out, plain_keys = {}, set()
    for term in terms:
        key = tuple(sorted(w.lower() for w in term["en"]))
        words, jas = out.setdefault(key, (tuple(term["en"]), []))
        if term["ja"] not in jas:
            jas.append(term["ja"])
        if not term["qualified"]:
            plain_keys.add(key)
    return dict(out[k] for k in plain_keys)


def check(pairs, terms):
    misses, missing_files = [], []
    terms = concepts(terms)
    for src, tgt in pairs:
        if not tgt.is_file():
            missing_files.append(tgt)
            continue
        s = plain(src.read_text(encoding="utf-8"))
        t = plain(tgt.read_text(encoding="utf-8"))
        for words, jas in terms.items():
            found = [w for w in words if en_pattern(w).search(s)]
            if found and not any(ja_contains(t, ja) for ja in jas):
                misses.append({"source": src, "target": tgt, "en": found[0], "ja": "、".join(jas)})
    return misses, missing_files


def display_path(path):
    try:
        return path.resolve().relative_to(Path.cwd().resolve()).as_posix()
    except ValueError:
        return path.as_posix()


def main():
    parser = argparse.ArgumentParser(description="用語集の訳語が訳文に入っているかを調べる")
    parser.add_argument("paths", nargs="+", type=Path,
                        help="原文 訳文 [原文 訳文 ...]。ディレクトリの組も渡せる")
    parser.add_argument("--glossary", type=Path, default=GLOSSARY)
    parser.add_argument("--json", action="store_true", help="結果を JSON で出す")
    args = parser.parse_args()

    if not args.glossary.is_file():
        raise SystemExit(f"用語集がない：{args.glossary}")
    terms = load_glossary(args.glossary)
    if not terms:
        raise SystemExit("用語集に、英語・訳語・根拠・注記の列を持つ表が見つからない")
    misses, missing_files = check(collect_pairs(args.paths), terms)

    sys.stdout.reconfigure(encoding="utf-8")
    if args.json:
        out = [{**m, "source": display_path(m["source"]), "target": display_path(m["target"])}
               for m in misses]
        json.dump({"misses": out, "missing_targets": [display_path(p) for p in missing_files]},
                  sys.stdout, ensure_ascii=False, indent=2)
        print()
    else:
        for m in misses:
            print(f"{display_path(m['target'])}: 「{m['en']}」の訳語「{m['ja']}」がない"
                  f"（原文 {display_path(m['source'])}）")
        for p in missing_files:
            print(f"{display_path(p)}: 訳文のファイルがない")
        print(f"{len(misses)} 件")
    return 1 if misses or missing_files else 0


if __name__ == "__main__":
    sys.exit(main())
