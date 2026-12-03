"""report-items：評価の報告書の YAML の欄（design/checks.md「report-items」）。"""
import hashlib

from waiso_auth.checks import finding
from waiso_for_design.reports import header

REQUIRED = ("type", "targets", "context", "requirements", "method", "checks", "ratings")


def check(file, params):
    head = header(file)
    rows = [dict(finding("report-items", file, f"欄 {k} がない", k, "missing-field"), value="")
            for k in REQUIRED if k not in head]
    for t in head.get("targets") or []:
        path, written = (t.get("path"), t.get("sha256")) if isinstance(t, dict) else (t, None)
        target = file.parent / str(path)
        if not target.is_file():
            rows.append(dict(finding("report-items", file, f"{path} のファイルがない", str(path), "missing-target"), value=""))
        # 書いた値が 0 や空の文字列でも、書いてあれば比べる。比べないのは、欄 sha256 がないときだけである
        elif written is not None and (actual := hashlib.sha256(target.read_bytes()).hexdigest()) != str(written):
            rows.append(dict(finding("report-items", file, f"{path} が評価の後に変わった", str(path), "stale-target"),
                             value=f"{written}、{actual}"))
    return rows
