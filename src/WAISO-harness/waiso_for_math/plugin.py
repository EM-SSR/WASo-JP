"""Math のプロファイル（waiso_for_math）を管理システムにつなぐ。society/plugins.py が読む。

親は SW である（決定 54）。API は、定理の文の一覧と承認の 2 個で、呼ぶのは人間である（design.md「定理の文の承認の画面」）。
"""
from pathlib import Path
from urllib.parse import parse_qs

from waiso import HARNESS
from waiso_auth import REPO, artifact, process, thresholds
from waiso_auth.checks import MissingData
from waiso_for_math import DOMAIN, MODEL, PARENT, PROCESS_MD, branches, statements
from waiso_for_math.checks import theorems

SOFTWARE_MD = REPO / "docs" / "waiso-auth" / "software" / "process.md"
# math/process.md「Software の表の行」：共通の 11 行と、SRC、SAN
SHARED = ("SYRS", "SDP", "REVP", "VERP", "ARCH", "VERR", "ACCP", "USRD", "MNTP", "DOCL", "HDR", "SRC", "SAN")
NAME = "waiso-for-math"
DEPENDS = ("waiso-for-software",)
TOOLS: dict = {}
GUI = HARNESS / "gui" / "math"
GUI_VIEWS = {"name": NAME, "module": f"/harness/{NAME}/views.js",
             "views": [{"id": "math-statements", "title": "定理の文", "export": "createStatements"}]}


def init(store):
    import waiso_for_math.checks  # noqa: F401  読み込むと検査と型が waiso_auth に登録される

    artifact.depends(DOMAIN, PARENT)
    process.register(MODEL, PROCESS_MD, domain=DOMAIN, include=(SOFTWARE_MD, SHARED))


def handlers():
    return {}


def _shown(doc):
    """記録の documents は、リポジトリーの外を指すこともある。そのときは絶対パスで示す。"""
    document = Path(doc).resolve()
    return str(document.relative_to(REPO) if REPO.resolve() in document.parents else document)


def _element(label, document, row):
    """ビュー「定理の文」の 1 行。文を出力できない行は、stmt を空にし、error に理由を書く。"""
    if row is None:
        return {"label": label, "document": document, "branch": "", "name": "", "stmt": "", "sha256": "",
                "approved_sha256": None, "status": None, "error": "記録に行がない"}
    try:
        stmt, error = statements.stmt(row.project, row.name, row.branch), ""
    except MissingData as e:
        stmt, error = "", str(e)
    return {"label": label, "document": document, "branch": row.branch, "name": row.name, "stmt": stmt,
            "sha256": statements.digest(stmt) if stmt else "", "approved_sha256": row.raw.get("statement_sha256"),
            "status": row.raw.get("status"), "error": error}


def statement_rows(record):
    """記録の行ごとの、定理、枝、宣言、stmt、H、h*、承認の状態。順は documents の定理の順、同じ定理の中は枝の順。"""
    record = REPO / record
    head = thresholds.header(record)
    by_label = {}
    for row in branches.rows(record, head):
        by_label.setdefault(row.label, []).append(row)
    out = []
    for doc, label in theorems.theorems_in([record.parent / d for d in head.get("documents") or []]):
        out += [_element(label, _shown(doc), row) for row in by_label.get(label) or [None]]
    return out


def api_get(path, query):
    if path == f"/api/{NAME}/statements":
        return statement_rows(parse_qs(query)["record"][0])
    return None


def api_post(path, body):
    if path == f"/api/{NAME}/statements/approve":
        return statements.approve(REPO / body["record"], body["label"], "人間", body.get("branch") or "lean",
                                  body.get("sha256"))
    return None


def hook_notes(name, tool_input):
    return []


def gui_file(rel):
    file = (GUI / rel).resolve()
    return file if GUI.resolve() in file.parents and file.is_file() else None
