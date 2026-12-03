"""Isabelle の系統：`thm λ` を持つ理論 Statement を、プロジェクトのセッションの上のセッションとしてビルドした出力。

show_types と show_sorts で、人間が承認する文に型とソートを含める。セッションの名前は実行ごとに変える。build_log は
名前で最後のビルドの記録を読むので、名前が同じだと、ビルドに失敗した回に前の回の文を読むからである。
"""
import tempfile
import uuid
from pathlib import Path

from waiso_auth.checks import MissingData
from waiso_for_software.adapters import ToolMissing
from waiso_for_software.adapters import isabelle as adapter


def stmt(project, name):
    project = Path(project)
    try:
        tool = adapter.Isabelle()
    except ToolMissing as e:
        raise MissingData(f"Isabelle がない：{e}")
    session = adapter.session_of(project)
    theory = name.split(".", 1)[0]
    check = "WAISO_Statement_" + uuid.uuid4().hex[:12]
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp)
        (folder / "ROOT").write_text(f"session {check} = {session} +\n  theories\n    Statement\n", encoding="utf-8")
        (folder / "Statement.thy").write_text(
            f'theory Statement\n  imports "{session}.{theory}"\nbegin\ndeclare [[show_types, show_sorts]]\nthm {name}\nend\n',
            encoding="utf-8")
        code, log = tool.build(check, [project, folder], project)
    if code:
        raise MissingData(f"thm {name} の理論のビルドが失敗した：{log.strip()[-200:]}")
    for kind, path, _, body in adapter.messages(log):
        if kind == "Output" and Path(path).stem == "Statement":
            return body
    raise MissingData(f"thm {name} の出力がない。")
