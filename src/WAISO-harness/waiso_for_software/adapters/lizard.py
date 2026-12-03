"""lizard の循環的複雑度。C と C++、Rust のアダプターが使う（clippy の cognitive_complexity は v(G) と別の量である）。"""
import csv

from waiso_for_software.adapters import call
from waiso_for_software.formats import write_sarif

PIN = "lizard==1.26.1"


def run(project, out):
    # 出力のディレクトリー（CMake と cargo のビルドの生成物）を測らない
    exclude = ["-x", f"./{out.relative_to(project).as_posix()}/*"] if project in out.parents else []
    done = call(["uv", "run", "--no-project", "--with", PIN, "python", "-m", "lizard", "--csv", *exclude, "."], project)
    native = out / "lizard.csv"
    native.write_text(done.stdout, encoding="utf-8")
    return native


def conv(native, target):
    """--csv の列は NLOC、CCN、token、PARAM、length、location、file、function、long_name、start、end の順である。"""
    rows = []
    for r in csv.reader(native.read_text(encoding="utf-8").splitlines()):
        if len(r) >= 10 and r[1].isdigit():
            rows.append({"rule": "cyclomatic", "file": r[6], "line": int(r[9]), "level": "note",
                         "message": f"{r[7]} の循環的複雑度 {r[1]}", "properties": {"complexity": int(r[1])}})
    return write_sarif(target, "lizard", rows)
