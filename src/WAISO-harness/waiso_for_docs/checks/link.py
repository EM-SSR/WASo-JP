"""docs-link：参照先のファイルか、ファイルの中のアンカーがないリンク（design.md「docs-link」）。

スキーム（http: など）を持つ参照先は判定しない。参照先のパスは、ドキュメントのディレクトリーからの相対パスである。
"""
import re
from pathlib import Path

from waiso_auth.checks import finding
from waiso_for_docs import blocks

LINK = re.compile(r"\[[^\]]*\]\(([^)\s]+)\)")
SCHEME = re.compile(r"^[A-Za-z][A-Za-z0-9+.-]*:")
DOCUMENT = (".md", ".qmd")


def anchors(path):
    return {h["id"] for h in blocks.headings(path)} | {b["id"] for b in blocks.blocks(path) if b["kind"] == "div" and b["id"]}


def broken(file, target):
    """参照先がないときの理由。参照先があれば None。"""
    path_part, _, anchor = target.partition("#")
    path = (file.parent / path_part).resolve() if path_part else file
    if not path.exists():
        return f"参照先のファイル {path_part} がない"
    if anchor and path.suffix.lower() in DOCUMENT and anchor not in anchors(path):
        return f"参照先 {path.name} に、アンカー #{anchor} の見出しがない"
    return None


def check(file, params):
    file = Path(file)
    out = []
    for b in blocks.blocks(file):
        if b["kind"] in ("code", "math", "front_matter"):
            continue
        for target in LINK.findall(b["raw"]):
            if SCHEME.match(target):
                continue
            if reason := broken(file, target):
                out.append(dict(finding("docs-link", file, reason, f"{file}:{b['line']}", "broken"), value=target))
    return out
