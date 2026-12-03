"""検査が読む評価の報告書 R(δ) と、検査の結果の記録（CHK）。

R(δ) は、成果物のディレクトリーから親へたどり、各ディレクトリーとその子のディレクトリーで見付けた、type に「評価の報告書」を持つ qmd のうち、欄 targets に δ を持つもの
である（design/checks.md「検査が読む評価の報告書」）。targets のパスは、報告書のディレクトリーからの相対パスである。
"""
import re
from pathlib import Path

import yaml

from waiso_auth import REPO

REPORT = "評価の報告書"
RECORD = "検査の結果の記録"


def header(path):
    m = re.match(r"^\ufeff?---\n(.*?)\n---", Path(path).read_text(encoding="utf-8"), re.DOTALL)
    return (yaml.safe_load(m.group(1)) or {}) if m else {}


def _qmds_above(file, kind):
    """成果物の上のディレクトリーと、その子のディレクトリー（docs/ など）にある、type に kind を持つ qmd。
    リポジトリーのルートより上はたどらない。同じ qmd は 1 回だけ数える。"""
    out, seen = [], set()
    for d in [file.parent, *file.parent.parents]:
        for q in [*d.glob("*.qmd"), *d.glob("*/*.qmd")]:
            if q not in seen and kind in str((h := header(q)).get("type", "")):
                out.append((q, h))
            seen.add(q)
        if d == REPO:
            break
    return out


def _target_paths(report, head):
    return [(report.parent / (t["path"] if isinstance(t, dict) else t)).resolve() for t in head.get("targets") or []]


def evaluation(file):
    """R(δ) が 1 個のとき、その YAML のヘッダー。0 個か 2 個以上のときは None（欄を読まない）。"""
    file = Path(file).resolve()
    found = [(q, h) for q, h in _qmds_above(file, REPORT) if file in _target_paths(q, h)]
    return found[0] if len(found) == 1 else None


def screens(file):
    """欄 screens の、file を指す項のビューポートの列。項がなければ Playwright の既定の 1,280 × 720 で 1 回開く。"""
    found = evaluation(file)
    if found is None:
        return [(1280, 720)]
    report, head = found
    sizes = [tuple(s["viewport"]) for s in head.get("screens") or []
             if (report.parent / s["path"]).resolve() == Path(file).resolve() and s.get("viewport")]
    return sizes or [(1280, 720)]


def first_threshold(file, check):
    """CHK の記録の、file への check の最初の θ と、それより後に人間が承認した θ の集合。

    記録は qmd で、YAML の欄 checks に {check, path, theta, date, approved_by} の列を持つ。approved_by は、
    しきい値の変更を承認した人間の名前である。
    """
    file = Path(file).resolve()
    rows = sorted((r for q, h in _qmds_above(file, RECORD) for r in h.get("checks") or []
                   if r.get("check") == check and (q.parent / r.get("path", "")).resolve() == file and "theta" in r),
                  key=lambda r: str(r.get("date", "")))
    if not rows:
        return None, []
    return rows[0]["theta"], [r["theta"] for r in rows[1:] if r.get("approved_by")]
