"""切り分けの前と後で、既にあるユニットとバッチの ID と語数が同じかを確認する。

前の units.jsonl と batches.json を、別のディレクトリーに写してから standards.py を実行し、次を実行する。

    python tools/segment/check_unchanged.py <前の出力のディレクトリー> [<後の出力のディレクトリー>]

前のユニットの全てについて、後の出力に、規格と ID が同じで語数が同じユニットがあることを確認する。
前のバッチの全てについて、後の出力に、ID、規格、種類、語数、ユニットの列が同じバッチがあることを確認する。
一つでも違えば、違いを表示して終了コード 1 を返す。
"""
import argparse
import json
import sys
from pathlib import Path

from waiso_units import ROOT


def load_units(d):
    with open(Path(d) / "units.jsonl", encoding="utf-8") as f:
        return [json.loads(line) for line in f if line.strip()]


def load_batches(d):
    return json.loads((Path(d) / "batches.json").read_text(encoding="utf-8"))


def compare_units(before, after):
    now = {(u["standard"], u["id"]): u for u in after}
    bad = []
    for u in before:
        v = now.get((u["standard"], u["id"]))
        if v is None:
            bad.append(f"ユニットがない: {u['standard']} {u['id']}")
        elif v["words"] != u["words"]:
            bad.append(f"語数が違う: {u['standard']} {u['id']}（前 {u['words']}、後 {v['words']}）")
    return bad


def compare_batches(before, after):
    now = {b["id"]: b for b in after}
    keys = ("standard", "kind", "words", "units")
    bad = []
    for b in before:
        v = now.get(b["id"])
        if v is None:
            bad.append(f"バッチがない: {b['id']}")
        elif any(v[k] != b[k] for k in keys):
            bad.append(f"バッチが違う: {b['id']}（{', '.join(k for k in keys if v[k] != b[k])}）")
    return bad


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("before", help="切り分けの前の units.jsonl と batches.json のディレクトリー")
    ap.add_argument("after", nargs="?", default=str(ROOT / ".work/units/waiso"), help="切り分けの後のディレクトリー")
    args = ap.parse_args()
    ub, ua = load_units(args.before), load_units(args.after)
    bb, ba = load_batches(args.before), load_batches(args.after)
    bad = compare_units(ub, ua) + compare_batches(bb, ba)
    for line in bad[:20]:
        print("  " + line)
    print(f"既にあるユニット {len(ub)} 個とバッチ {len(bb)} 個のうち、違うもの: {len(bad)} 件"
          f"（後のユニット {len(ua)} 個、バッチ {len(ba)} 個）")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
