"""NIST の STEP File Analyzer（sfa-cl）を使う検査。sfa-cl は結果を入力のファイルの隣に書くので、写しで実行する。"""
import re
import shutil
import subprocess
import tempfile
from pathlib import Path

from waiso_auth import tools
from waiso_auth.checks import finding
from waiso_for_cad.checks import step

# sfa-cl の構文の検査の行：「名前(行): error: 説明」か「名前(行): warning: 説明」
SYNTAX_LINE = re.compile(r"^\s*\S+\((\d+)\):\s*(error|warning):\s*(.+?)\s*$")


def cli():
    return tools.find("sfa-cl", "SFA_CLI", ["SFA/sfa-cl.exe", "SFA*/sfa-cl.exe"])


def syntax_lines(path):
    with tempfile.TemporaryDirectory() as tmp:
        copy = Path(tmp) / "model.stp"
        shutil.copy(path, copy)
        proc = subprocess.run([cli(), str(copy), "syntax", "noopen", "nolog"], capture_output=True, text=True,
                              encoding="utf-8", errors="replace", cwd=tmp, check=False)
    return [m.groups() for line in proc.stdout.splitlines() if (m := SYNTAX_LINE.match(line))]


def step_syntax(path, params):
    out = [finding("step-syntax", path, f"{message}（{severity}）", f"{line} 行", severity)
           for line, severity, message in syntax_lines(path)]
    if not step.schema(path).upper().startswith(step.AP242):
        out.append(finding("step-syntax", path, f"FILE_SCHEMA が AP242 でない：{step.schema(path) or '不明'}",
                           "HEADER", "schema"))
    return out
