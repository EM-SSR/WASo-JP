"""MG の検査が jobs/ のスクリプトを走らせる。版は、2026-11-28 にこの端末で確認した版である。

MPXJ の Python のパッケージは、JPype1 で Java を呼ぶ。Java は、PATH の Amazon Corretto 25 で動くことを確認した（決定 68）。
"""
from pathlib import Path

from waiso_auth import jobs

JOBS = Path(__file__).resolve().parent / "jobs"
PINS = {"schedule": ["mpxj==16.10.0", "JPype1==1.7.1"]}


def run(job, *args, stdin=None):
    return jobs.run(JOBS / f"{job}.py", PINS[job], *args, stdin=stdin)
