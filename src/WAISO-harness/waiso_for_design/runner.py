"""Design の検査が jobs/ のスクリプトを走らせる。版は design/checks.md「ツール」の版である。

axe-core は、npm の既定のキャッシュ（npx の作業のディレクトリー）に入れた 4.14.1 を使う。
"""
from pathlib import Path

from waiso_auth import jobs
from waiso_auth.checks import MissingData

JOBS = Path(__file__).resolve().parent / "jobs"
PINS = {"colors": ["colour-science==0.4.7"], "audio": ["soundfile==0.14.0", "pyebur128==0.1.1"],
        "png": ["pillow==13.0.0"], "page": ["playwright==1.65.2"]}
AXE = "axe-core@4.14.1"


def run(job, *args, stdin=None):
    return jobs.run(JOBS / f"{job}.py", PINS[job], *args, stdin=stdin)


def axe_path():
    """npm のキャッシュの node_modules/axe-core/axe.min.js。"""
    candidate = jobs.npm_package_directory(AXE) / "axe-core" / "axe.min.js"
    if not candidate.is_file():
        raise MissingData(f"{AXE} の axe.min.js がない：{candidate}")
    return str(candidate)
