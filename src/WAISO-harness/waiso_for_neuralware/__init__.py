"""ニューラルウェアのプロファイル Π_NW。Software のプロファイルの上に作る（決定 38）。

式は docs/waiso-auth/neuralware/ の formalization.md、checks.md、artifact-checks.md、metrics.md に従う。
"""
from waiso_auth import REPO

DOMAIN = "NW"
PARENT = "SW"
PROCESS_MD = REPO / "docs" / "waiso-auth" / "neuralware" / "process.md"
MODEL = "waiso-neuralware"
