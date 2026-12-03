"""python -m organize scan [ルート]

管理システムを通さずに、強い規則の検査を端末で行う。
"""
import sys

from organize import scan


def main():
    sys.stdout.reconfigure(encoding="utf-8")
    args = sys.argv[1:]
    if not args or args[0] != "scan":
        sys.exit("使い方：python -m organize scan [ルート]")
    result = scan.scan(args[1] if len(args) > 1 else ".")
    print(scan.text(result, limit=10_000))
    sys.exit(1 if result["findings"] else 0)


if __name__ == "__main__":
    main()
