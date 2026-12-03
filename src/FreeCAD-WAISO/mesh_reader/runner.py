"""FreeCADCmd と、VTK を持つ外の Python を起動する。

FreeCAD 1.1.4 が持つ VTK は 9.3 である。要素の品質は、VTK 9.7.2 の vtkMeshQuality で計算する。
そのため、uv で、VTK 9.7.2 を持つ一時的な環境を作り、そこで measure を動かす。
uv は、環境をユーザーのキャッシュに置く。リポジトリーと FreeCAD のインストール先には置かない。
"""

import json
import os
import shutil
import subprocess
from pathlib import Path

from freecad_waiso.export.runner import find_uv, no_window_flag, writer_environment

FREECAD_FORMATS = (".inp", ".frd")

# VTK と NumPy の版。どちらも、PyPI に出てから 2 週間より古い版である。
VTK_REQUIREMENT = "vtk==9.7.2"
NUMPY_REQUIREMENT = "numpy==2.5.4"

# VTK が依存するパッケージ（matplotlib など）は、この日より前に出た版を使う。
EXCLUDE_NEWER = "2026-11-10"

# vtk 9.7.2 は、CPython 3.12 の wheel を持つ。
MEASURE_PYTHON = "3.12"

# 環境変数で FreeCADCmd のパスを指定できる。PATH に FreeCADCmd がない端末で使う。
FREECAD_ENVIRONMENT_VARIABLE = "WAISO_FREECAD_CMD"

# 待つ時間の上限（秒）。初回は、uv が vtk（約 80 MB）を取りに行く。その時間を含める。
TIMEOUT_SECONDS = 1800

PACKAGE_ROOT = Path(__file__).resolve().parent
ADDON_ROOT = PACKAGE_ROOT.parent
FREECAD_SCRIPT = PACKAGE_ROOT / "freecad_read.py"


class MeshReaderError(RuntimeError):
    """ファイルを読めなかったか、測度を計算できなかった。"""


def read_with_freecad(source, exchange_path, freecad_cmd=None):
    """FreeCADCmd で freecad_read.py を動かし、交換のファイルのパスを返す。

    FreeCADCmd は、スクリプトの中の例外でも終了コード 0 を返す。そのため、
    freecad_read.py は、誤りを交換のファイルの error に書く。
    """
    environment = dict(os.environ, WAISO_MESH_INPUT=str(source), WAISO_MESH_EXCHANGE=str(exchange_path))
    completed = subprocess.run(
        [find_freecad_cmd(freecad_cmd), str(FREECAD_SCRIPT)], env=environment, capture_output=True,
        text=True, encoding="utf-8", errors="replace", timeout=TIMEOUT_SECONDS, creationflags=no_window_flag(),
    )
    if not exchange_path.is_file():
        raise MeshReaderError(f"FreeCADCmd が交換のファイルを書かなかった。\n{completed.stdout}\n{completed.stderr}")
    error = json.loads(exchange_path.read_text(encoding="utf-8")).get("error")
    if error:
        raise MeshReaderError(f"feminout がファイルを読めなかった。\n{error}")
    return exchange_path


def find_freecad_cmd(freecad_cmd=None):
    candidates = (freecad_cmd, os.environ.get(FREECAD_ENVIRONMENT_VARIABLE),
                  shutil.which("FreeCADCmd"), shutil.which("freecadcmd"))
    for candidate in candidates:
        if candidate and Path(candidate).is_file():
            return candidate
    raise MeshReaderError(
        f"FreeCADCmd が見付からない。--freecad-cmd か環境変数 {FREECAD_ENVIRONMENT_VARIABLE} にパスを書く。")


def run_measure(measure_input):
    """measure を uv で動かし、標準出力の最後の行の JSON を辞書にして返す。"""
    completed = subprocess.run(
        measure_command(measure_input), cwd=ADDON_ROOT, env=writer_environment(), capture_output=True,
        text=True, encoding="utf-8", errors="replace", timeout=TIMEOUT_SECONDS, creationflags=no_window_flag(),
    )
    if completed.returncode != 0:
        raise MeshReaderError(f"measure が失敗した（終了コード {completed.returncode}）。\n{completed.stderr}")
    return json.loads(completed.stdout.strip().splitlines()[-1])


def measure_command(measure_input):
    """measure を起動するコマンドを返す。

    --no-project を付けるのは、上のディレクトリーにある pyproject.toml を uv に読ませないためである。
    """
    return [
        find_uv(), "run", "--no-project", "--python", MEASURE_PYTHON, "--exclude-newer", EXCLUDE_NEWER,
        "--with", VTK_REQUIREMENT, "--with", NUMPY_REQUIREMENT,
        "python", "-m", "mesh_reader.measure", str(measure_input),
    ]
