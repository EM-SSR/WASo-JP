"""C と C++ のアダプター。プロジェクトは CMake で書き、試験は CTest に登録する。

コンパイラーは GCC で、GCC の -fcondition-coverage が MC/DC の条件を数える。網羅は gcov の JSON（-b -g）から LCOV を書く。
gcovr 8.8 の LCOV は MC/DC の記録（MCF、MCH）を書かないので、gcovr を使わない（2026-11-25 に GCC 16.1 で確認した）。
診断は GCC の -fdiagnostics-format=sarif-file が翻訳単位ごとに書いた SARIF を 1 個にまとめる。型の誤りも GCC の診断なので、
lint と type は同じ診断から作り、type は level が error の result だけにする。
"""
import json
import shutil
from pathlib import Path

from waiso_for_software.adapters import (
    OUTPUTS,
    Adapter,
    Step,
    ToolMissing,
    call,
    lizard,
    register,
)
from waiso_for_software.formats import COUNTERS

FLAGS = "--coverage -fcondition-coverage -fdiagnostics-format=sarif-file -Wall -Wextra"


def _build(project, out):
    build = out / "build"
    if not (build / "CMakeCache.txt").is_file():
        generator = ["-G", "Ninja"] if shutil.which("ninja") else ["-G", "MinGW Makefiles"]
        done = call(["cmake", "-S", str(project), "-B", str(build), *generator, "-DCMAKE_C_COMPILER=gcc",
                     "-DCMAKE_CXX_COMPILER=g++", f"-DCMAKE_C_FLAGS={FLAGS}", f"-DCMAKE_CXX_FLAGS={FLAGS}"], project)
        if done.returncode:
            raise ToolMissing(f"CMake の構成に失敗した：{done.stderr[-500:]}")
        call(["cmake", "--build", str(build)], project)
    return build


def run_test(project, out):
    build = _build(project, out)
    call(["ctest", "--test-dir", str(build), "--output-junit", str(out / OUTPUTS["test"])], project)
    return out / OUTPUTS["test"]


def run_coverage(project, out):
    """gcov の JSON の 1 行目を、gcda ごとに gcov.jsonl に並べる。"""
    build = _build(project, out)
    lines = [call(["gcov", "-b", "-g", "--json-format", "--stdout", str(g)], build).stdout.split("\n", 1)[0]
             for g in build.rglob("*.gcda")]
    native = out / "gcov.jsonl"
    native.write_text("\n".join(lines), encoding="utf-8")
    return native


def conv_coverage(native, target):
    """行の count、分岐の count（throw を除く）、条件の count と covered を、ソースファイルごとに LCOV の集計にする。

    出力のディレクトリーの下のファイル（CMake が試しにコンパイルするファイル）は除く。
    """
    out_dir = native.parent.resolve()
    table = {}
    for line in native.read_text(encoding="utf-8").splitlines():
        for f in json.loads(line).get("files", []) if line.strip() else []:
            path = Path(f["file"]).resolve()
            if out_dir in path.parents:
                continue
            c = table.setdefault(path.as_posix(), dict.fromkeys(COUNTERS, 0))
            for ln in f["lines"]:
                c["LF"] += 1
                c["LH"] += ln["count"] > 0
                branches = [b for b in ln.get("branches", []) if not b.get("throw")]
                c["BRF"] += len(branches)
                c["BRH"] += sum(b["count"] > 0 for b in branches)
                c["MCF"] += sum(k["count"] for k in ln.get("conditions", []))
                c["MCH"] += sum(k["covered"] for k in ln.get("conditions", []))
    text = "".join(f"SF:{sf}\n" + "".join(f"{k}:{v}\n" for k, v in c.items()) + "end_of_record\n"
                   for sf, c in table.items())
    target.write_text(text, encoding="utf-8")
    return target


def _diagnostics(project, out):
    build = _build(project, out)
    runs = [r for f in build.rglob("*.sarif") for r in json.loads(f.read_text(encoding="utf-8")).get("runs", [])]
    return {"version": "2.1.0", "runs": runs}


def run_lint(project, out):
    target = out / OUTPUTS["lint"]
    target.write_text(json.dumps(_diagnostics(project, out), ensure_ascii=False), encoding="utf-8")
    return target


def run_type(project, out):
    doc = _diagnostics(project, out)
    for run in doc["runs"]:
        run["results"] = [r for r in run.get("results", []) if r.get("level") == "error"]
    target = out / OUTPUTS["type"]
    target.write_text(json.dumps(doc, ensure_ascii=False), encoding="utf-8")
    return target


register(Adapter("c", frozenset({".c", ".h", ".cc", ".cpp", ".cxx", ".hh", ".hpp"}), frozenset({"stmt", "dec", "mcdc"}), {
    "test": Step(run_test), "coverage": Step(run_coverage, conv_coverage), "lint": Step(run_lint), "type": Step(run_type),
    "complexity": Step(lizard.run, lizard.conv), "proof": None}))
