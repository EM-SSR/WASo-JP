"""Math の検査が jobs/ のスクリプトと外部のツールを走らせる。版は、2026-11-28 にこの端末で確認した版である。

外部のツールは、data/tools.json の roots の下で探す（決定 68）。
- LaTeXML 0.8.8：strawberry-perl/perl/site/bin/latexmlmath を perl.exe で直接呼ぶ。latexmlmath.bat を cmd から呼ぶと、
  cmd が ^ をエスケープ文字として消すからである。PATH には、XML::LibXML の DLL がある strawberry-perl/c/bin を入れる。
- Z の型検査器 fuzz：fuzz/src/fuzz.exe と、ライブラリーのファイル fuzz/src/fuzzlib
- MathML 3 の RelaxNG のスキーマ：waiso-tools/mathml3-rng/mathml3.rng
"""
import functools
import json
import os
import re
import subprocess
from pathlib import Path

from waiso import DATA
from waiso_auth import jobs
from waiso_auth.checks import MissingData

JOBS = Path(__file__).resolve().parent / "jobs"
PINS = {"uncertainty": ["sympy==1.14.0"], "recompute": ["mpmath==1.3.0"], "mathml": ["lxml==6.2.0"]}


def run(job, *args, stdin=None):
    return jobs.run(JOBS / f"{job}.py", PINS[job], *args, stdin=stdin)


def tool(*parts):
    """roots の下の parts のパス。なければ None。"""
    for root in json.loads((DATA / "tools.json").read_text(encoding="utf-8"))["roots"]:
        candidate = Path(os.path.expandvars(root)).joinpath(*parts)
        if candidate.exists():
            return candidate
    return None


@functools.lru_cache(maxsize=4096)
def mathml(latex):
    """LaTeX の数式 1 個の、表示用の MathML の文字列。LaTeXML がないか、変換に失敗したときは MissingData。"""
    perl = tool("strawberry-perl", "perl", "bin", "perl.exe")
    script = tool("strawberry-perl", "perl", "site", "bin", "latexmlmath")
    if perl is None or script is None:
        raise MissingData("LaTeXML（Strawberry Perl の latexmlmath）がない。")
    env = {**os.environ, "PATH": f"{perl.parents[2] / 'c' / 'bin'}{os.pathsep}{os.environ.get('PATH', '')}"}
    done = subprocess.run([str(perl), str(script), "--quiet", "--pmml=-", latex], check=False, capture_output=True,
                          text=True, encoding="utf-8", errors="replace", env=env)
    if done.returncode or "<math" not in done.stdout:
        raise MissingData(f"latexmlmath が数式を変換できない：{latex[:40]}：{done.stderr.strip()[-200:]}")
    return done.stdout


def fuzz(path):
    """fuzz の出力（標準出力と標準エラー）。fuzz がないときは None。

    fuzz は長い行を字下げして折り返すので、ファイルのディレクトリーで短い名前を渡し、折り返した行をつなげて返す。
    """
    exe, lib = tool("fuzz", "src", "fuzz.exe"), tool("fuzz", "src", "fuzzlib")
    if exe is None or lib is None:
        return None
    path = Path(path)
    done = subprocess.run([str(exe), "-p", str(lib), path.name], check=False, cwd=path.parent, capture_output=True,
                          text=True, encoding="utf-8", errors="replace")
    return re.sub(r"\n[ \t]+", " ", done.stdout + done.stderr)


def schema():
    return tool("waiso-tools", "mathml3-rng", "mathml3.rng")
