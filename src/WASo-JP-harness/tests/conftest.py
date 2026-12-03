"""pytest が試験を集める前に、同じ管理システムを使うハーネスと、このディレクトリーを読み込みのパスに入れる。

試験は、plugins.init で WAISO-harness と WASo-organize-harness を読み込み、補助の sigma.py を読み込む。
言語のアダプターは、PYTHONPATH を渡さずに pytest を走らせるので、ここで入れる。
"""
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
SRC = HERE.parents[1]
for path in (HERE, *(SRC / h for h in ("WAISO-harness", "WASo-JP-harness", "WASo-organize-harness"))):
    if str(path) not in sys.path:
        sys.path.insert(0, str(path))
