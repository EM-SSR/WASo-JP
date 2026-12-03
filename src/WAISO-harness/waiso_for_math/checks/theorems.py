"""math-theorems：定理と証明の対応の記録（checks.md「math-theorems」、design.md「math-theorems」、design-branches.md）。

Thm_doc は、記録の documents の qmd の div のうち、id が thm-、lem-、cor-、prp- で開始するものである。記録の 1 個の行は
1 本のブランチである。定理に行がなければ no-record を返す。行ごとに no-formal-proof、proof-rejected、not-approved、
statement-changed の順に条件を調査し、最初に成り立った kind の行を返す。計算できない値の kind の行は、z を情報不足にする。
"""
import json
from pathlib import Path

from waiso_auth import thresholds
from waiso_auth.checks import MissingData, finding
from waiso_for_docs import blocks
from waiso_for_math import branches, statements
from waiso_for_software import formats

PREFIXES = ("thm-", "lem-", "cor-", "prp-")
KERNEL = "カーネルのチェックの失敗"
INSUFFICIENT = "情報不足"


def theorems_in(documents):
    return [(doc, b["id"]) for doc in documents for b in blocks.blocks(doc)
            if b["kind"] == "div" and b["id"] and b["id"].startswith(PREFIXES)]


def rejected(results, name, names):
    """rej(r)：SARIF に、file が宣言の名前の result か、プロジェクト全体の失敗（KERNEL で file が定理の外）の result がある。"""
    return any(r.file == name or (r.rule == KERNEL and r.file not in names) for r in results)


class Judge:
    """1 回の審査の中で、プロジェクトの定理の名前、SARIF、文の H を 1 回だけ計算する。

    常駐するサーバーの中で審査をまたいで値を使い回すと、文や証明の変更を見逃すので、キャッシュは審査ごとに作る。
    """

    def __init__(self):
        self._names, self._results, self._digests = {}, {}, {}

    def names(self, project):
        if project not in self._names:
            spec = project / "comparator.json"
            self._names[project] = (frozenset(json.loads(spec.read_text(encoding="utf-8")).get("theorem_names", []))
                                    if spec.is_file() else None)
        return self._names[project]

    def results(self, proof):
        if proof not in self._results:
            self._results[proof] = formats.sarif(proof) if proof.is_file() else None
        return self._results[proof]

    def digest(self, row):
        key = (row.project, row.name, branches.BRANCHES[row.branch])
        if key not in self._digests:
            try:
                self._digests[key] = statements.digest(statements.stmt(row.project, row.name, row.branch))
            except MissingData:
                self._digests[key] = None
        return self._digests[key]

    def kind_of(self, row):
        """行の（kind、z）。受理されるとき（None、None）。z は計算できない値のとき情報不足、ほかは None。"""
        names = self.names(row.project)
        if names is None:
            return "no-formal-proof", INSUFFICIENT
        if row.name not in names:
            return "no-formal-proof", None
        results = self.results(row.proof)
        if results is None:
            return "proof-rejected", INSUFFICIENT
        if rejected(results, row.name, names):
            return "proof-rejected", None
        if row.raw.get("status") != "承認":
            return "not-approved", None
        current = self.digest(row)
        if current is None:
            return "statement-changed", INSUFFICIENT
        if current != row.raw.get("statement_sha256"):
            return "statement-changed", None
        return None, None


RECORD = "定理と証明の対応の記録"
SEARCH_UP = 3


def record_of(doc):
    """定式化のドキュメント doc を documents に挙げた、対応の記録。

    探す範囲は、doc のディレクトリーとその下（記録は docs/records/ などに置く）と、親のディレクトリーの直下 3 段である。
    """
    doc = Path(doc).resolve()
    candidates = [*doc.parent.rglob("*.qmd"), *(q for folder in list(doc.parent.parents)[:SEARCH_UP] for q in folder.glob("*.qmd"))]
    for qmd in candidates:
        head = thresholds.header(qmd)
        if RECORD in str(head.get("type", "")) and any((qmd.parent / d).resolve() == doc for d in head.get("documents") or []):
            return qmd
    return None


def _from_document(file, params):
    """定式化のドキュメント：対応の記録の判定のうち、このドキュメントの定理の行を返す。記録がなければ、定理ごとに no-record。"""
    record = record_of(file)
    labels = [label for _, label in theorems_in([file])]
    if record is None:
        return [_row_finding(file, label, "なし", "no-record", None) for label in labels]
    return [dict(f, path=str(file)) for f in check(record, params) if f["value"] in set(labels)]


def _row_finding(file, label, branch, kind, z):
    out = dict(finding("math-theorems", file, f"定理 {label} のブランチ {branch} は受理されない（{kind}）", label, kind),
               value=label)
    return dict(out, z=z) if z else out


def check(file, params):
    file = Path(file)
    head = thresholds.header(file)
    if RECORD not in str(head.get("type", "")):
        return _from_document(file, params)
    if not head.get("documents"):
        raise MissingData("記録の YAML に documents の欄がない。")
    if missing := [d for d in head["documents"] if not (file.parent / d).is_file()]:
        raise MissingData(f"記録の documents のファイルがない：{'、'.join(missing)}")
    by_label = {}
    for row in branches.rows(file, head):
        by_label.setdefault(row.label, []).append(row)
    judge = Judge()
    out = []
    for _, label in theorems_in([file.parent / d for d in head["documents"]]):
        rows = by_label.get(label)
        if not rows:
            out.append(_row_finding(file, label, "なし", "no-record", None))
            continue
        for row in rows:
            kind, z = judge.kind_of(row)
            if kind:
                out.append(_row_finding(file, label, row.branch, kind, z))
    return out
