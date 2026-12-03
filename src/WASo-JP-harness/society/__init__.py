"""エージェントソサエティーの管理システム。

式と用語は docs/society/formalization.md に従う。
"""
from pathlib import Path

HARNESS = Path(__file__).resolve().parent.parent
REPO = HARNESS.parent.parent
DATA = HARNESS / "data"
# 状態のディレクトリーとポートは、読み込みのときに決めない（society/instance.py）。
HOST = "127.0.0.1"

# メインエージェントの表示名と役割。エージェントの ID は、フックが渡す "o" のままにする。
MAIN = "メインエージェント"
ORCHESTRATOR = "オーケストレーター"
