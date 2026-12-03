"""charcount：UTF-8 のテキストファイルの行の数と文字の数を、ファイルごとに出力するコマンド。

使い方と終了の状態は、../docs/usrd.qmd（取扱説明書）に記載した。
"""
import argparse
import sys

# 終了の状態。2 は argparse が使い方の誤りで返す値である
EXIT_OK = 0
EXIT_FILE_ERROR = 1


def parse_arguments(argv):
    parser = argparse.ArgumentParser(prog="charcount", description="行の数と文字の数を出力する。")
    only = parser.add_mutually_exclusive_group()
    only.add_argument("-l", "--lines", action="store_true", help="行の数だけを出力する")
    only.add_argument("-c", "--chars", action="store_true", help="文字の数だけを出力する")
    parser.add_argument("files", nargs="+", metavar="FILE", help="数えるファイル")
    return parser.parse_args(argv)


def count(text):
    """行の数は str.splitlines の要素の数、文字の数は Unicode の符号位置の数（改行を含む）である。"""
    return len(text.splitlines()), len(text)


def output_line(lines, chars, path, arguments):
    if arguments.lines:
        return f"{lines}\t{path}"
    if arguments.chars:
        return f"{chars}\t{path}"
    return f"{lines}\t{chars}\t{path}"


def main(argv=None):
    arguments = parse_arguments(argv)
    status = EXIT_OK
    for path in arguments.files:
        try:
            with open(path, encoding="utf-8", newline="") as stream:
                text = stream.read()
        except (OSError, UnicodeDecodeError) as error:
            # 読めないファイルがあっても、残りのファイルを数える
            print(f"charcount: {path}: {error}", file=sys.stderr)
            status = EXIT_FILE_ERROR
            continue
        print(output_line(*count(text), path, arguments))
    return status


if __name__ == "__main__":
    sys.exit(main())
