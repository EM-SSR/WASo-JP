"""ソフトウェアのプロファイル Π_SW。検査 K'_SW と、Software の工程の表を waiso_auth に登録する。

式は docs/waiso-auth/software/formalization.md と languages.md に従う。
"""
from waiso_auth import REPO

DOMAIN = "SW"
# 親の分野（決定 53）。Docs の検査、型、規則も、この分野の審査に使う
PARENT = "Docs"
PROCESS_MD = REPO / "docs" / "waiso-auth" / "software" / "process.md"
MODEL = "waiso-software"
