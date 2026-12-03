"""Lean の系統：`#check @λ` の 1 行の Lean のファイルを、プロジェクトで `lake env lean` で実行した出力。"""
import shutil
import tempfile
from pathlib import Path

from waiso_auth.checks import MissingData
from waiso_for_software.adapters import call, lean


def stmt(project, name):
    project = Path(project)
    if shutil.which("lake") is None:
        raise MissingData("lake がない。Lean の定理の文を出せない。")
    # lake env lean は、ビルドしたモジュールを読み込む。ビルドは差分だけを行う
    build = call(["lake", "build"], project)
    if build.returncode:
        raise MissingData(f"lake build が失敗した：{(build.stderr or build.stdout).strip()[-200:]}")
    with tempfile.TemporaryDirectory() as tmp:
        probe = Path(tmp) / "Statement.lean"
        probe.write_text("\n".join([*(f"import {m}" for m in lean._modules(project)), f"#check @{name}"]) + "\n",
                         encoding="utf-8")
        done = call(["lake", "env", "lean", str(probe)], project)
    if done.returncode:
        raise MissingData(f"#check @{name} が失敗した：{(done.stderr or done.stdout).strip()[-200:]}")
    return done.stdout
