"""units.jsonl のユニットをバッチにまとめ、batches.json を書く。

バッチは同じ種類のユニットだけで組み、語数の合計を MAX_BATCH_WORDS 以内にする
（docs/translation/standard/units.md のバッチの条件）。
"""
import argparse
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
UNITS = ROOT / ".work/units/coga/units.jsonl"
MAX_BATCH_WORDS = 4000


def make_batches(units, limit=MAX_BATCH_WORDS):
    """種類ごとに、原文の順のまま前から詰める。次のユニットで limit を超えるときに次のバッチに移る。

    種類の並びは、その種類のユニットが原文に初めて出る順にする。
    """
    order, by_type = [], {}
    for u in units:
        if u["type"] not in by_type:
            order.append(u["type"])
            by_type[u["type"]] = []
        by_type[u["type"]].append(u)
    batches = []
    for t in order:
        cur, n = [], 0
        for u in by_type[t]:
            if u["words"] > limit:
                raise SystemExit(f"{limit:,} 語を超えるユニットがある: {u['id']}（{u['words']:,} 語）")
            if cur and n + u["words"] > limit:
                batches.append((t, cur, n))
                cur, n = [], 0
            cur.append(u["id"])
            n += u["words"]
        if cur:
            batches.append((t, cur, n))
    return [{"id": f"b{i:03d}", "type": t, "words": n, "units": ids}
            for i, (t, ids, n) in enumerate(batches, 1)]


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("units", nargs="?", default=str(UNITS), help="units.jsonl のパス")
    ap.add_argument("--out", help="batches.json のパス。既定は units.jsonl と同じディレクトリ")
    ap.add_argument("--max-words", type=int, default=MAX_BATCH_WORDS)
    args = ap.parse_args()
    path = Path(args.units)
    with open(path, encoding="utf-8") as f:
        units = [json.loads(line) for line in f if line.strip()]
    batches = make_batches(units, args.max_words)

    # 全てのユニットがちょうど1つのバッチに入ることを確かめる。
    placed = [i for b in batches for i in b["units"]]
    if sorted(placed) != sorted(u["id"] for u in units) or len(set(placed)) != len(placed):
        raise SystemExit("バッチに入らないユニットか、2つのバッチに入るユニットがある")

    out = Path(args.out) if args.out else path.with_name("batches.json")
    out.write_text(json.dumps(batches, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(f"バッチ数: {len(batches)}（ユニット {len(units)}、{sum(u['words'] for u in units):,} 語）")
    for t in dict.fromkeys(b["type"] for b in batches):
        bs = [b for b in batches if b["type"] == t]
        print(f"  {t}: {len(bs)} バッチ、{sum(b['words'] for b in bs):,} 語"
              f"（最大 {max(b['words'] for b in bs):,} 語）")
    print(f"出力: {out}")


if __name__ == "__main__":
    sys.exit(main())
