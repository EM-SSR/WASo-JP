"""規則の表の規則の文が、規格の原文の文をそのまま引用しているかを確認する。

リポジトリーのルートで、次のように実行する。パスを省くと、docs/waiso/rules/ の全ての表を確認する。

    py -3.12 tools/check/rule_quotes.py [規則の表のパス ...]

判定は src/WAISO-harness/waiso/quotes.py の quoted(q) である。引用でない規則が 1 件でもあれば、終了コード 1 を返す。
"""
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "src" / "WAISO-harness"))

from waiso import quotes, rules  # noqa: E402


def main(args):
    sys.stdout.reconfigure(encoding="utf-8")
    paths = [Path(a) for a in args] or sorted(p for p in rules.RULES_DIR.rglob("*.md") if p.name != "README.md")
    bad = 0
    for path in paths:
        for message in quotes.findings(path.resolve()):
            print(f"{path}: {message}")
            bad += 1
    print(f"引用でない規則：{bad} 件")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
