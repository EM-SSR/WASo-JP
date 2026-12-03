"""Docs の検査が jobs/ のスクリプトを走らせる。版は、2026-11-28 にこの端末で確認した版である。

kuromoji は npm のパッケージなので、Node.js で走らせる。lid.176 のモデルのファイルは、環境変数 WAISO_LID_MODEL か、
data/tools.json の roots の下の waiso-tools/lid/lid.176.ftz で探す（決定 68）。
"""
import functools
import json
import os
import subprocess
from pathlib import Path

from waiso import DATA
from waiso_auth import jobs
from waiso_auth.checks import MissingData

JOBS = Path(__file__).resolve().parent / "jobs"
PINS = {"blocks": ["markdown-it-py==4.3.0", "mdit-py-plugins==0.7.0"], "lid": ["fasttext-wheel==0.9.2", "numpy<2"]}
KUROMOJI = "kuromoji@0.1.2"


def run(job, *args, stdin=None):
    return jobs.run(JOBS / f"{job}.py", PINS[job], *args, stdin=stdin)


@functools.cache
def lid_model():
    if path := os.environ.get("WAISO_LID_MODEL"):
        return Path(path)
    roots = json.loads((DATA / "tools.json").read_text(encoding="utf-8"))["roots"]
    for root in roots:
        candidate = Path(os.path.expandvars(root)) / "waiso-tools" / "lid" / "lid.176.ftz"
        if candidate.is_file():
            return candidate
    raise MissingData("lid.176 のモデルのファイルがない。環境変数 WAISO_LID_MODEL か、roots の下の waiso-tools/lid/ に置く。")


def languages(lines):
    """行ごとの言語コード（lid.176 の最も確率の高いラベル）。"""
    return run("lid", lid_model(), stdin=lines) if lines else []


def nouns(sentences):
    """和文の文ごとの、続く名詞の形態素の数の最大（jobs/nouns.mjs）。"""
    if not sentences:
        return []
    modules = jobs.npm_package_directory(KUROMOJI)
    done = subprocess.run(["node", str(JOBS / "nouns.mjs")], check=False, input=json.dumps(sentences), capture_output=True,
                          text=True, encoding="utf-8", env={**os.environ, "NODE_PATH": str(modules)})
    if done.returncode:
        raise MissingData(f"nouns.mjs が失敗した：{done.stderr.strip()[-400:]}")
    return json.loads(done.stdout)
