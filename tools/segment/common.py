"""coga.py と batch.py が使う、ユニットの型、分割、出力、検査項目「原文を全て含む」の表示。"""
import json
from collections import Counter
from dataclasses import dataclass, field
from pathlib import Path

MAX_UNIT_WORDS = 1500

# docs/translation/standard/units.md の「種類ごとの訳し方」のうち、COGA に使う種類名。
BODY = "本文"
PATTERN = "パターン"
STORY = "ストーリーとペルソナ"
TERM = "用語"
TABLE = "表"
RECORD = "書誌と記録"


@dataclass
class Block:
    """markdown の1ブロック。plain は語数を数えるための原文のテキスト。

    loc は原文の位置（節の id）。検査項目「原文を全て含む」の差を節ごとに出すために持つ。
    level は小見出しの深さ（h2 なら 2）。0 は小見出しでないブロック。split_long はここで切る。
    """
    md: str
    plain: str
    loc: object
    level: int = 0

    @property
    def words(self):
        return len(self.plain.split())


@dataclass
class Unit:
    id: str
    heading_path: list
    type: str
    blocks: list = field(default_factory=list)

    @property
    def words(self):
        return sum(b.words for b in self.blocks)

    @property
    def text(self):
        return "\n\n".join(b.md for b in self.blocks if b.md)


def split_long(unit, limit=MAX_UNIT_WORDS):
    """limit を超えるユニットを、原文の小見出しの位置で分ける。

    最も浅い小見出しで切り、前から詰めて limit 以下の塊にする。
    塊がまだ limit を超えるときは、一段深い小見出しで同じことをする。
    """
    pieces = _split_blocks(unit.blocks, limit)
    if len(pieces) == 1:
        return [unit]
    return [Unit(f"{unit.id}#{i:02d}", unit.heading_path, unit.type, p)
            for i, p in enumerate(pieces, 1)]


def _split_blocks(blocks, limit):
    total = sum(b.words for b in blocks)
    levels = sorted({b.level for b in blocks[1:] if b.level})
    if total <= limit or not levels:
        return [blocks]
    sections = _cut_at_level(blocks, levels[0])
    out = []
    for chunk in _pack(sections, limit):
        if sum(b.words for b in chunk) > limit:
            out.extend(_split_blocks(chunk, limit))
        else:
            out.append(chunk)
    return out


def _cut_at_level(blocks, level):
    """level の小見出しの直前で切る。先頭のブロックでは切らない。"""
    sections = [[]]
    for i, b in enumerate(blocks):
        if i > 0 and b.level and b.level <= level:
            sections.append([])
        sections[-1].append(b)
    return sections


def _pack(sections, limit):
    """連続する節を、語数の和が limit を超えない範囲で前から詰める。"""
    chunks, cur, n = [], [], 0
    for sec in sections:
        w = sum(b.words for b in sec)
        if cur and n + w > limit:
            chunks.append(cur)
            cur, n = [], 0
        cur = cur + sec
        n += w
    if cur:
        chunks.append(cur)
    return chunks


def id_to_path(out_dir, unit_id):
    """id の '#' はディレクトリの区切りにする（introduction#01 → introduction/01.md）。"""
    return Path(out_dir, *unit_id.replace("#", "/").split("/")).with_suffix(".md")


def write_units(units, out_dir):
    out_dir = Path(out_dir)
    out_dir.mkdir(parents=True, exist_ok=True)
    paths = [id_to_path(out_dir, u.id) for u in units]
    dup = [p for p, n in Counter(paths).items() if n > 1]
    if dup:
        # 検査項目「ファイルの対応」の前提。1つのパスに1つのユニットを書く。
        raise SystemExit(f"同じパスに複数のユニットがある: {dup[:5]}")
    with open(out_dir / "units.jsonl", "w", encoding="utf-8") as f:
        for u in units:
            rec = {"id": u.id, "heading_path": u.heading_path, "type": u.type,
                   "words": u.words, "text": u.text}
            f.write(json.dumps(rec, ensure_ascii=False) + "\n")
    for u, p in zip(units, paths):
        p.parent.mkdir(parents=True, exist_ok=True)
        head = f"<!-- id: {u.id} | type: {u.type} | words: {u.words} -->\n\n"
        p.write_text(head + u.text + "\n", encoding="utf-8")


def report(units, source_words, loc_name):
    """ユニット数、種類ごとの語数、検査項目「原文を全て含む」の結果を表示する。

    source_words は原文を位置ごとに数えた語数（Counter）。ユニット側も同じ位置で集計し、
    差の出た位置を表示する。
    """
    print(f"ユニット数: {len(units)}")
    by_type = Counter()
    n_type = Counter()
    for u in units:
        by_type[u.type] += u.words
        n_type[u.type] += 1
    for t, w in sorted(by_type.items(), key=lambda kv: -kv[1]):
        print(f"  {t}: {n_type[t]} ユニット、{w:,} 語")
    over = [u for u in units if u.words > MAX_UNIT_WORDS]
    for u in over:
        print(f"  {MAX_UNIT_WORDS:,} 語を超えるユニット: {u.id}（{u.words:,} 語）")

    unit_words = Counter()
    for u in units:
        for b in u.blocks:
            unit_words[b.loc] += b.words
    total_src = sum(source_words.values())
    total_units = sum(unit_words.values())
    ok = total_src == total_units
    print(f"原文を全て含む: 原文 {total_src:,} 語、ユニットの和 {total_units:,} 語 → "
          f"{'一致' if ok else '不一致'}")
    for loc in sorted(set(source_words) | set(unit_words), key=str):
        d = unit_words[loc] - source_words[loc]
        if d:
            print(f"  {loc_name} {loc}: 原文 {source_words[loc]}、ユニット {unit_words[loc]}（差 {d:+d}）")
    return ok
