"""規格のデータ（規格の一覧、規則の表）。依存の木の根で、ほかの部分を読み込まない。

式は docs/waiso-auth/formalization/tree.md に従う。
"""
from pathlib import Path

HARNESS = Path(__file__).resolve().parent.parent
REPO = HARNESS.parent.parent
DATA = HARNESS / "data"
GUI = HARNESS / "gui" / "waiso"
SOURCES = REPO / "docs" / "sources" / "standards"
