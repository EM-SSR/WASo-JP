"""python -m waiso_for_software.adapters 言語 プロジェクト 出力のディレクトリー [量の種類 ...]

PYTHONPATH に src/WAISO-harness と src/WASo-JP-harness を入れて、リポジトリーのルートで実行する。
"""
import sys

from waiso_for_software.adapters import produce


def main(argv):
    if len(argv) < 3:
        print(__doc__)
        return 2
    for omega, result in produce(argv[0], argv[1], argv[2], set(argv[3:]) or None).items():
        print(f"{omega}\t{result}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
