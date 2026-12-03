"""デザインのプロファイル Π_Design。検査 K'_Design と、Design の工程の表を waiso_auth に登録する。

式は docs/waiso-auth/design/ の formalization.md と checks.md に従う。
"""
from waiso_auth import REPO

DOMAIN = "Design"
# 親の分野（決定 53）。Docs の検査、型、規則も、この分野の審査に使う
PARENT = "Docs"
PROCESS_MD = REPO / "docs" / "waiso-auth" / "design" / "process.md"
MODEL = "waiso-design"
