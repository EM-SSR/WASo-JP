"""ドキュメントの禁止の語（data/prohibited.tsv の lex の語）を、ファイルごとに数える。

ライターとメインエージェントが、改訂の前と後に実行する。リポジトリーのルートで、次のように実行する。

    py -3.12 src/WASo-JP-harness/society/scan.py [ファイルかディレクトリー ...]

引数を省くと、docs/ と .claude/skills/ の .md を数える。docs/ の下の log/、md-ref/、sources/ は、記録と原文なので数えない。
"""
import sys
from collections import Counter
from pathlib import Path

HARNESS = Path(__file__).resolve().parents[1]
REPO = HARNESS.parents[1]
sys.path.insert(0, str(HARNESS))

from society import strong  # noqa: E402

SKIPPED = {"log", "md-ref", "sources"}


def targets(args):
    roots = [Path(a) for a in args] or [REPO / "docs", REPO / ".claude" / "skills"]
    for root in roots:
        files = [root] if root.is_file() else sorted(root.rglob("*.md"))
        yield from (p for p in files if not SKIPPED & set(p.parts))


def main(args):
    sys.stdout.reconfigure(encoding="utf-8")
    words, per_file = Counter(), Counter()
    for path in targets(args):
        found = strong.prohibited(path.read_text(encoding="utf-8"))
        if found:
            per_file[path.as_posix()] = len(found)
            words.update(f["quote"] for f in found)
    for name, n in per_file.most_common():
        print(f"{n}\t{name}")
    print(f"ファイル {len(per_file)} 本、禁止の語 {sum(per_file.values())} 件")
    print("語ごとの件数：" + "、".join(f"{w} {n}" for w, n in words.most_common(40)))
    return 1 if per_file else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
