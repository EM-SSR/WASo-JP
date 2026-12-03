"""FreeCAD の外の Python で xcaf_writer を動かす。

FreeCAD 1.1.4 の Python には、OCCT の XCAF のバインディングがない。そのため、
uv で、OCCT 7.8.1 のバインディングを持つ一時的な環境を作り、そこで xcaf_writer を動かす。
uv は、環境をユーザーのキャッシュに置く。リポジトリーと FreeCAD のインストール先には置かない。
"""

import json
import os
import shutil
import subprocess
import sys
from pathlib import Path

# FreeCAD 1.1.4 は OCCT 7.8.1 を使う。バインディングも同じ版の OCCT にする。
OCP_REQUIREMENT = "cadquery-ocp==7.8.1.1.post1"

# cadquery-ocp 7.8.1.1.post1 は、CPython 3.10〜3.13 の wheel を持つ。
WRITER_PYTHON = "3.12"

# 環境変数で uv の実行ファイルのパスを指定できる。PATH に uv がない端末で使う。
UV_ENVIRONMENT_VARIABLE = "WAISO_UV"

# xcaf_writer を待つ時間の上限（秒）。初回は、uv が cadquery-ocp（約 50 MB）を取りに行く。
# その時間を含めて、900 秒にする。
TIMEOUT_SECONDS = 900

ADDON_ROOT = Path(__file__).resolve().parents[2]

# FreeCAD の Python の設定を、外の Python に引き継がない。
REMOVED_VARIABLES = ("PYTHONHOME", "PYTHONPATH", "VIRTUAL_ENV", "PYTHONDONTWRITEBYTECODE")


class WriterError(RuntimeError):
    """xcaf_writer が STEP のファイルを書けなかった。"""


def run_writer(payload_path, step_path):
    """xcaf_writer を動かし、標準出力の JSON を辞書にして返す。"""
    completed = subprocess.run(
        writer_command(payload_path, step_path),
        cwd=ADDON_ROOT,
        env=writer_environment(),
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=TIMEOUT_SECONDS,
        creationflags=no_window_flag(),
    )
    if completed.returncode != 0:
        raise WriterError(f"xcaf_writer が失敗した（終了コード {completed.returncode}）。\n{completed.stderr}")
    return json.loads(completed.stdout.strip().splitlines()[-1])


def writer_command(payload_path, step_path):
    """外の Python を起動するコマンドを返す。

    --no-project を付けるのは、上のディレクトリーにある pyproject.toml を uv に読ませないためである。
    """
    return [
        find_uv(), "run", "--no-project", "--python", WRITER_PYTHON, "--with", OCP_REQUIREMENT,
        "python", "-m", "xcaf_writer", str(payload_path), str(step_path),
    ]


def find_uv():
    candidates = (
        os.environ.get(UV_ENVIRONMENT_VARIABLE),
        shutil.which("uv"),
        str(Path.home() / ".local" / "bin" / ("uv.exe" if sys.platform == "win32" else "uv")),
    )
    for candidate in candidates:
        if candidate and Path(candidate).is_file():
            return candidate
    raise WriterError(f"uv が見付からない。uv を入れるか、環境変数 {UV_ENVIRONMENT_VARIABLE} に uv のパスを書く。")


def writer_environment():
    environment = dict(os.environ)
    for name in REMOVED_VARIABLES:
        environment.pop(name, None)
    environment["PYTHONIOENCODING"] = "utf-8"
    return environment


def no_window_flag():
    """Windows では、FreeCAD の GUI から動かすときに、コンソールの窓を開かない。"""
    return getattr(subprocess, "CREATE_NO_WINDOW", 0)
