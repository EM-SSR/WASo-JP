"""ドキュメントのヘッダーの検査。qmd の YAML のヘッダーを読む。

titleblock：ISO 7200 の箇条 5 のデータフィールドがヘッダーにある（fields に、フィールドの名前の列を渡す）。
doctype：ヘッダーの document_type が、ISO 29845 のドキュメントの種類の一覧にある（types に渡す）。
"""
import re
from pathlib import Path

from waiso_auth.checks import finding


def header(path):
    """YAML のヘッダーの最上位の項目。値は文字列のまま返す。"""
    text = Path(path).read_text(encoding="utf-8")
    m = re.match(r"^\ufeff?---\n(.*?)\n---", text, re.DOTALL)
    if not m:
        return None
    return dict(re.findall(r"^([\w-]+):\s*(.*)$", m.group(1), re.MULTILINE))


def titleblock(path, params):
    head = header(path)
    if head is None:
        return [finding("titleblock", path, "YAML のヘッダーがない。", kind="missing")]
    return [finding("titleblock", path, f"データフィールド {f} がない。", f, "field")
            for f in params.get("fields", []) if not head.get(f, "").strip()]


def doctype(path, params):
    head = header(path) or {}
    value = head.get("document_type", "").strip().strip('"')
    if value in params.get("types", []):
        return []
    return [finding("doctype", path, f"document_type「{value}」が、ドキュメントの種類の一覧にない。", kind="type")]
