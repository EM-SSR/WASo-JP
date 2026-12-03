"""検査が、外部のライブラリーを入れた uv の環境で、プロファイルの jobs/ のスクリプトを走らせる。

管理システムのサーバーの Python には、検査が使う外部のライブラリーがない。スクリプトは waiso のパッケージを読み込まず、
入力を引数か標準入力の JSON で受け取り、結果を標準出力の JSON で返す。
"""
import functools
import json
import os
import subprocess
from pathlib import Path

from waiso_auth.checks import MissingData


def run(script, pins, *args, stdin=None):
    """script の標準出力の JSON。スクリプトが失敗したときは MissingData（判定の値は情報不足）。"""
    cmd = ["uv", "run", "--no-project", "--python", "3.12", *[a for p in pins for a in ("--with", p)],
           "python", "-I", str(script), *map(str, args)]
    done = subprocess.run(cmd, input=None if stdin is None else json.dumps(stdin), capture_output=True, text=True, check=False,
                          encoding="utf-8", errors="replace")
    if done.returncode:
        raise MissingData(f"{script.name} が失敗した：{done.stderr.strip()[-400:]}")
    return json.loads(done.stdout)


@functools.cache
def npm_package_directory(spec):
    """npm の既定のキャッシュに spec（名前@版）を入れた node_modules のディレクトリー。

    npm exec は、そのディレクトリーの .bin を PATH の先頭に置くので、PATH から node_modules を取り出す。
    """
    name = spec.rsplit("@", 1)[0]
    done = subprocess.run(["npm", "exec", "--yes", f"--package={spec}", "--", "node", "-e", "console.log(process.env.PATH)"],
                          capture_output=True, text=True, check=False, shell=os.name == "nt")
    for entry in done.stdout.strip().split(os.pathsep):
        modules = Path(entry).parent
        if entry.endswith(".bin") and (modules / name / "package.json").is_file():
            return modules
    raise MissingData(f"{spec} が npm のキャッシュにない：{done.stderr.strip()[-300:]}")
