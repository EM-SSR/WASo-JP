"""プロジェクトの構造化のハーネス。

式は docs/organize/formalization.md、規則は docs/organize/rules.md に従う。
"""
from pathlib import Path

HARNESS = Path(__file__).resolve().parent.parent
REPO = HARNESS.parent.parent
DATA = HARNESS / "data"
GUI = HARNESS / "gui"
RULES_MD = REPO / "docs" / "organize" / "rules.md"


def finding(rule, path, message, line=None, quote=None):
    return {"rule": rule, "path": path, "line": line, "quote": quote, "message": message}
