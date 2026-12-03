"""機械（CAD、CAE）のプロファイル Π_CAD。CAD の検査と、CAD の工程の表を waiso_auth に登録する。

式は docs/waiso-auth/cad/formalization.md に従う。
"""
from waiso_auth import REPO

PROCESS_MD = REPO / "docs" / "waiso-auth" / "cad" / "process.md"
MODEL = "waiso-cad"
DOMAIN = "CAD"
# 親の分野（決定 53）。Docs の検査、型、規則も、この分野の審査に使う
PARENT = "Docs"
