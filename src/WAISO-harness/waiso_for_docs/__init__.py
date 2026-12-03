"""ドキュメントのプロファイル Π_Docs。検査 K'_Docs と、Docs の工程の表を waiso_auth に登録する。

式は docs/waiso-auth/documentation/ の formalization.md と checks.md に、設計は design.md に従う。
Docs は、プロファイルの依存の木の根である。PCB、CAD、Design、SW、MG が、Docs を親に持つ（決定 53）。
"""
from waiso_auth import REPO

DOMAIN = "Docs"
# Y_Docs：ISO/IEC/IEEE 15289 の 7 個の一般の型と、記録の型（formalization.md「形式と型」）
TYPES = ("記述", "計画", "方針", "手順", "報告", "要求", "仕様", "記録")
PROCESS_MD = REPO / "docs" / "waiso-auth" / "documentation" / "process.md"
MODEL = "waiso-docs"
