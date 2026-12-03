"""pytest が試験を集める前に、同じ管理システムを使うハーネスのディレクトリーを読み込みのパスに入れる。

試験は、society（WASo-JP harness）と organize（WASo-organize-harness）を読み込む。言語のアダプターは、
PYTHONPATH を渡さずに pytest を走らせるので、ここで入れる。
"""
import sys
from pathlib import Path

SRC = Path(__file__).resolve().parents[2]
for harness in ("WAISO-harness", "WASo-JP-harness", "WASo-organize-harness"):
    if str(SRC / harness) not in sys.path:
        sys.path.insert(0, str(SRC / harness))

# fixtures/ の下は、言語のアダプターの試験に使う別のプロジェクトで、このハーネスの試験ではない
collect_ignore_glob = ["fixtures/*"]
