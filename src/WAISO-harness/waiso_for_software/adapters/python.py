"""Python のアダプター。ツールは uv の一時の環境で動かし、プロジェクトのディレクトリーに環境を作らない。

版は docs/waiso-auth/software/languages.md「アダプターの中身」の表の版である。MC/DC を測るツールはないので、cap は stmt と dec。
"""
import json
import os

from waiso_for_software.adapters import OUTPUTS, Adapter, Step, call, register
from waiso_for_software.formats import write_sarif

PINS = {"pytest": "pytest==9.2.0", "coverage": "coverage==7.17.5", "ruff": "ruff==0.17.6", "mypy": "mypy==2.4.1",
        "radon": "radon==6.0.1"}


def uv_python(*packages, project=None):
    """ツールの一時の環境。project を渡すと、プロジェクトが使うライブラリーも入れる（試験と型の検査が import するため）。
    ライブラリーは、プロジェクトのディレクトリーの requirements.txt か pyproject.toml から読む。"""
    deps = []
    if project and (project / "requirements.txt").is_file():
        deps = ["--with-requirements", "requirements.txt"]
    elif project and (project / "pyproject.toml").is_file():
        deps = ["--with-editable", "."]
    return ["uv", "run", "--no-project", *[a for p in packages for a in ("--with", PINS[p])], *deps, "python", "-m"]


def _env(out):
    # 網羅のデータ .coverage を出力のディレクトリーに置き、test と coverage の段で共有する。
    # __pycache__ をプロジェクトのディレクトリーに作らない
    return dict(os.environ, COVERAGE_FILE=str(out / ".coverage"), PYTHONDONTWRITEBYTECODE="1")


def run_test(project, out):
    # -p no:cacheprovider で、.pytest_cache をプロジェクトのディレクトリーに作らない
    call([*uv_python("pytest", "coverage", project=project), "coverage", "run", "--branch", "-m", "pytest",
          "-p", "no:cacheprovider", f"--junitxml={out / OUTPUTS['test']}"], project, _env(out))
    return out / OUTPUTS["test"]


def run_coverage(project, out):
    call([*uv_python("coverage"), "coverage", "lcov", "-o", str(out / OUTPUTS["coverage"])], project, _env(out))
    return out / OUTPUTS["coverage"]


def run_lint(project, out):
    call([*uv_python("ruff"), "ruff", "check", "--no-cache", "--exit-zero", "--output-format", "sarif", "--output-file",
          str(out / OUTPUTS["lint"]), "."], project)
    return out / OUTPUTS["lint"]


def run_type(project, out):
    # 試験のファイルが import する pytest も入れる。.mypy_cache は出力のディレクトリーに置く
    done = call([*uv_python("mypy", "pytest", project=project), "mypy", "--cache-dir", str(out / ".mypy_cache"),
                 "--output", "json", "."], project)
    native = out / "mypy.jsonl"
    native.write_text(done.stdout, encoding="utf-8")
    return native


def conv_type(native, target):
    """mypy の JSON の行（file、line、severity、code、message）を SARIF の result にする。"""
    rows = [json.loads(line) for line in native.read_text(encoding="utf-8").splitlines() if line.startswith("{")]
    return write_sarif(target, "mypy", [{"rule": r.get("code") or "mypy", "file": r["file"], "line": r["line"],
                                         "level": "error" if r.get("severity") == "error" else "note",
                                         "message": r["message"]} for r in rows])


def run_complexity(project, out):
    done = call([*uv_python("radon"), "radon", "cc", "-j", "."], project)
    native = out / "radon.json"
    native.write_text(done.stdout, encoding="utf-8")
    return native


def conv_complexity(native, target):
    """radon cc -j の関数とメソッドごとの complexity を、properties.complexity に持つ result にする。"""
    doc = json.loads(native.read_text(encoding="utf-8") or "{}")
    rows = [{"rule": "cyclomatic", "file": f, "line": b["lineno"], "level": "note",
             "message": f"{b['name']} の循環的複雑度 {b['complexity']}", "properties": {"complexity": b["complexity"]}}
            for f, blocks in doc.items() if isinstance(blocks, list) for b in blocks]
    return write_sarif(target, "radon", rows)


register(Adapter("python", frozenset({".py", ".pyi"}), frozenset({"stmt", "dec"}), {
    "test": Step(run_test), "coverage": Step(run_coverage), "lint": Step(run_lint),
    "type": Step(run_type, conv_type), "complexity": Step(run_complexity, conv_complexity), "proof": None}))
