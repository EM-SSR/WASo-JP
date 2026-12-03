"""定理の形式の文 stmt(t)、その SHA-256 の H(stmt(t))、人間の承認の書き込み（design.md「math-theorems」、
design-branches.md、変更 H6）。

stmt は、ブランチの種類の系統（printers）で文を出力し、空白を正規化する。承認は、記録の YAML のヘッダーの、ラベルとブランチの
行だけを再出力し、本文とほかの行を変えない。
"""
import datetime
import hashlib
import re
from pathlib import Path

import yaml

from waiso_auth import thresholds
from waiso_auth.checks import MissingData
from waiso_for_math import branches, printers


def stmt(project, name, branch="lean"):
    return printers.stmt(branches.BRANCHES[branch], Path(project), name)


def digest(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def split(record):
    m = re.match(r"^﻿?---\n(.*?)\n---\n?(.*)$", record.read_text(encoding="utf-8"), re.DOTALL)
    if not m:
        raise MissingData("記録に YAML のヘッダーがない。")
    return m.group(2)


def approve(record, label, approver, branch="lean", expected=None):
    """記録の (label, branch) の行に、今の H(stmt) と、承認の状態、承認した人、日付を書く。

    expected は、人間が画面で読んだ文の H である。今の H と違えば ValueError を送り、記録を書き換えない。
    """
    record = Path(record)
    head = thresholds.header(record)
    row = next((r for r in branches.rows(record, head) if r.label == label and r.branch == branch), None)
    if row is None:
        raise ValueError(f"記録に、ラベル {label}、ブランチ {branch} の行がない。")
    current = digest(stmt(row.project, row.name, branch))
    if expected and expected != current:
        raise ValueError(f"{label} のブランチ {branch} の文が、GUI を開いた後に変更された。GUI を再度開いて承認する。")
    row.raw.update(statement_sha256=current, status="承認", approved_by=approver,
                   approved=datetime.date.today().isoformat())
    body = split(record)
    text = yaml.safe_dump(head, sort_keys=False, allow_unicode=True)
    record.write_text(f"---\n{text}---\n{body}", encoding="utf-8", newline="\n")
    return row.raw
