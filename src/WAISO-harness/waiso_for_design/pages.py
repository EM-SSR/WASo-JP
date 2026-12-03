"""画面（HTML）と SVG を Chromium で開いた結果を、検査 contrast、spacing、target で共有する。

スタイルシートの検査は、そのスタイルシートを link で読む画面を検査する（design/checks.md「形式ごとの色の対」）。
"""
import functools
import re
from pathlib import Path

from waiso_for_design import reports, runner

LINK = re.compile(r"<link\b[^>]*>", re.IGNORECASE)


@functools.lru_cache(maxsize=64)
def _open(path, kind, viewport, mtime):
    return runner.run("page", stdin={"path": path, "kind": kind, "viewport": list(viewport),
                                     "axe": runner.axe_path() if kind == "html" else None})


def opened(file):
    """[(ビューポート, 結果)]。ビューポートは評価の報告書の欄 screens で決まる。"""
    kind = "svg" if file.suffix.lower() == ".svg" else "html"
    return [(vp, _open(str(file), kind, vp, file.stat().st_mtime)) for vp in reports.screens(file)]


def pages_using(css):
    """css を link 要素（rel が stylesheet）で読む画面。評価の報告書のディレクトリーの下、なければ css の親の下を探す。"""
    found = reports.evaluation(css)
    base = found[0].parent if found else css.parent.parent
    out = []
    for html in [*base.rglob("*.html"), *base.rglob("*.htm")]:
        for tag in LINK.findall(html.read_text(encoding="utf-8", errors="replace")):
            href = re.search(r"href\s*=\s*[\"']([^\"']+)", tag, re.IGNORECASE)
            if re.search(r"rel\s*=\s*[\"']?stylesheet", tag, re.IGNORECASE) and href \
                    and (html.parent / href.group(1)).resolve() == css.resolve():
                out.append(html)
    return out


def axe_nodes(result, rules, kinds=("violations", "incomplete", "passes")):
    """(結果の種類, 規則, node) の列。node は axe-core の結果の nodes の要素である。"""
    return [(kind, r["id"], node) for kind in kinds for r in result["axe"][kind] if r["id"] in rules for node in r["nodes"]]


def where(file, viewport, selector):
    return f"{Path(file).name} {selector} {viewport[0]}×{viewport[1]}"
