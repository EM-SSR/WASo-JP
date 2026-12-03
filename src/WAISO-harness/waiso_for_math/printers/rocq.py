"""Rocq の系統：`Require Import` の行と `Check @λ.` のファイルを、プロジェクトの -Q と -R でコンパイルした出力。

`About` はライブラリーのパスも出力し、文と関係のない変更で変わるので、`Check` を使う。
`Set Printing Width` は、長い文を幅で改行させない。
"""
import tempfile
from pathlib import Path

from waiso_auth.checks import MissingData
from waiso_for_software.adapters import ToolMissing, call
from waiso_for_software.adapters import rocq as adapter


def stmt(project, name):
    try:
        found, rocq, code, log = adapter.build(Path(project))
    except ToolMissing as e:
        raise MissingData(f"Rocq がない：{e}")
    if code:
        raise MissingData(f"rocq compile が失敗した：{log.strip()[-200:]}")
    imports = "\n".join(f"Require Import {found.module(f)}." for f in found.files)
    with tempfile.TemporaryDirectory() as tmp:
        probe = Path(tmp) / "Statement.v"
        probe.write_text(f"{imports}\nSet Printing Width 4000.\nCheck @{name}.\n", encoding="utf-8")
        done = call([rocq, "compile", *found.args, "-output-directory", tmp, str(probe)], found.root)
    if done.returncode:
        raise MissingData(f"Check @{name} が失敗した：{(done.stderr or done.stdout).strip()[-200:]}")
    return done.stdout
