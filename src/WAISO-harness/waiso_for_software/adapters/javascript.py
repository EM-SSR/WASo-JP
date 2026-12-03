"""JavaScript のアダプター（docs/waiso-auth/software/languages-javascript.md、決定 74）。

test と coverage は、1 回の node --test で測る。junit の報告と lcov の報告を、Node.js が直接出す。
プロジェクトのディレクトリーが S（測るソース）で、試験のファイルは S/tests/**/*.test.{js,mjs,cjs} である。
LCOV の SF は絶対パスにする。どの試験も読み込まなかったファイルには、LH が 0 の記録を足す。
complexity は lizard で測る。lint、type、proof のツールはまだ決めていない（⊥）。
"""
import csv
import io
import os

from waiso_auth import jobs
from waiso_for_software.adapters import OUTPUTS, Adapter, Step, call, lizard, register

SUFFIXES = (".js", ".mjs", ".cjs")
TESTS = "tests/**/*.test.{js,mjs,cjs}"
NATIVE_LCOV = "node-lcov.info"


def sources(project, out):
    """S の js、mjs、cjs のファイルのうち、試験のファイルと出力のディレクトリーの下のファイルを除いたもの。"""
    tests = project / "tests"
    return sorted(p.resolve() for p in project.rglob("*") if p.suffix in SUFFIXES and p.is_file()
                  and tests not in p.parents and out not in p.parents and "node_modules" not in p.parts)


def node_env(project):
    """試験が読み込む npm のパッケージ（S/tests/npm-packages.txt の 1 行に 1 個の「名前@版」）の場所を NODE_PATH に入れる。

    パッケージは npm の既定のキャッシュに入れ、プロジェクトのディレクトリーには置かない。試験は createRequire で読み込む。
    """
    listed = project / "tests" / "npm-packages.txt"
    if not listed.is_file():
        return None
    specs = [s.strip() for s in listed.read_text(encoding="utf-8").splitlines() if s.strip() and not s.startswith("#")]
    paths = [str(jobs.npm_package_directory(spec)) for spec in specs]
    return dict(os.environ, NODE_PATH=os.pathsep.join(paths))


def run_node(project, out):
    """node --test を 1 回走らせ、JUnit XML と、Node.js の LCOV を書く。"""
    call(["node", "--test", "--experimental-test-coverage",
          "--test-coverage-include=**/*.js", "--test-coverage-include=**/*.mjs", "--test-coverage-include=**/*.cjs",
          f"--test-coverage-exclude={TESTS}",
          "--test-reporter=junit", f"--test-reporter-destination={out / OUTPUTS['test']}",
          "--test-reporter=lcov", f"--test-reporter-destination={out / NATIVE_LCOV}", TESTS], project, node_env(project))
    return out / OUTPUTS["test"]


def run_coverage(project, out):
    if not (out / NATIVE_LCOV).is_file():
        run_node(project, out)
    native = out / NATIVE_LCOV
    fixed = fix_lcov(native.read_text(encoding="utf-8"), project, sources(project, out))
    target = out / OUTPUTS["coverage"]
    target.write_text(fixed, encoding="utf-8")
    return target


def fix_lcov(text, project, files):
    """SF を絶対パスにし、LCOV に入らなかったファイルに LF = 行の数、LH = 0 の記録を足す。"""
    out, seen = [], set()
    for line in text.splitlines():
        if line.startswith("SF:"):
            path = (project / line[3:].replace("\\", "/")).resolve()
            seen.add(path)
            line = f"SF:{path.as_posix()}"
        out.append(line)
    for path in files:
        if path not in seen:
            n = len(path.read_text(encoding="utf-8").splitlines())
            out += [f"SF:{path.as_posix()}", *(f"DA:{i},0" for i in range(1, n + 1)), f"LF:{n}", "LH:0", "end_of_record"]
    return "\n".join(out) + "\n"


def run_complexity(project, out):
    """lizard の CSV の file の列を、絶対パスにする。重要度の分類の記録の root は、S の外にあることがあるからである。"""
    native = lizard.run(project, out)
    rows = list(csv.reader(native.read_text(encoding="utf-8").splitlines()))
    for r in rows:
        if len(r) >= 10 and r[1].isdigit():
            r[6] = (project / r[6]).resolve().as_posix()
    buffer = io.StringIO()
    csv.writer(buffer, lineterminator="\n").writerows(rows)
    native.write_text(buffer.getvalue(), encoding="utf-8")
    return native


register(Adapter("javascript", frozenset(SUFFIXES), frozenset({"stmt", "dec"}), {
    "test": Step(run_node), "coverage": Step(run_coverage), "lint": None, "type": None,
    "complexity": Step(run_complexity, lizard.conv), "proof": None}))

