"""Lean 4 のアダプター。プロジェクトは lake で書く。網羅率と複雑度を測るツールはない。

証明のチェック（languages.md「Lean の証明のチェック」）は、プロジェクトのルートの comparator.json の theorem_names の定理ごとに
#print axioms を走らせ、sorryAx と、Ax_0 と permitted_axioms にない公理を数える。lake build の失敗はカーネルのチェックの失敗とする。
"""
import json
import re
from pathlib import Path

from waiso_for_software.adapters import (
    OUTPUTS,
    Adapter,
    Step,
    ToolMissing,
    call,
    register,
)
from waiso_for_software.formats import Case, write_junit, write_sarif

STANDARD_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
DIAGNOSTIC = re.compile(r"^(warning|error): (.+?\.lean):(\d+):\d+: (.*)$", re.MULTILINE)
# 「'名前' depends on axioms: [a, b]」の括弧の中は、長いと改行で折り返される。名前は「'」を含むことがある（add_comm'）
AXIOMS = re.compile(r"'([^\n]+?)' (?:depends on axioms: \[([^\]]*)\]|does not depend on any axioms)")


def run_test(project, out):
    if call(["lake", "check-test"], project).returncode:
        raise ToolMissing("lakefile にテストのドライバーがない。")
    done = call(["lake", "test"], project)
    return write_junit(out / OUTPUTS["test"], "lake test",
                       [Case("lake", "test", done.returncode != 0, (done.stdout + done.stderr)[-500:])])


def run_build(project, out):
    done = call(["lake", "build"], project)
    native = out / "lake-build.txt"
    native.write_text(f"exit {done.returncode}\n{done.stdout}\n{done.stderr}", encoding="utf-8")
    return native


def _diagnostics(native):
    return [{"rule": "lean", "file": f, "line": int(n), "level": level, "message": msg}
            for level, f, n, msg in DIAGNOSTIC.findall(native.read_text(encoding="utf-8"))]


def conv_lint(native, target):
    return write_sarif(target, "lean", _diagnostics(native))


def conv_type(native, target):
    """エラボレーターの誤り（level が error の診断）を、型のチェックの結果にする。"""
    return write_sarif(target, "lean", [d for d in _diagnostics(native) if d["level"] == "error"])


def _modules(project):
    return [".".join(p.relative_to(project).with_suffix("").parts) for p in project.rglob("*.lean")
            if ".lake" not in p.parts and p.name != "lakefile.lean"]


def run_proof(project, out):
    spec = project / "comparator.json"
    if not spec.is_file():
        raise ToolMissing("プロジェクトのルートに comparator.json（theorem_names、permitted_axioms）がない。")
    names = json.loads(spec.read_text(encoding="utf-8")).get("theorem_names", [])
    build = call(["lake", "build"], project)
    probe = out / "Axioms.lean"
    probe.write_text("\n".join([*(f"import {m}" for m in _modules(project)), *(f"#print axioms {n}" for n in names)]) + "\n",
                     encoding="utf-8")
    done = call(["lake", "env", "lean", str(probe)], project)
    native = out / "axioms.txt"
    # 1 行目は conv_proof が読む値：lake build の終了コードと comparator.json のパス
    head = json.dumps({"build": build.returncode, "spec": str(spec)})
    native.write_text(f"{head}\n{done.stdout}\n{done.stderr}", encoding="utf-8")
    return native


def conv_proof(native, target):
    head, _, text = native.read_text(encoding="utf-8").partition("\n")
    head = json.loads(head)
    spec = json.loads(Path(head["spec"]).read_text(encoding="utf-8"))
    allowed = STANDARD_AXIOMS | set(spec.get("permitted_axioms", []))
    rows = []
    if head["build"] != 0:
        rows.append({"rule": "カーネルのチェックの失敗", "file": "lakefile", "line": 1, "level": "error",
                     "message": "lake build が失敗した。"})
    found = {name: {a.strip() for a in (axioms or "").replace("\n", " ").split(",") if a.strip()}
             for name, axioms in AXIOMS.findall(text)}
    for name in spec.get("theorem_names", []):
        axioms = found.get(name)
        if axioms is None:
            rows.append({"rule": "カーネルのチェックの失敗", "file": name, "line": 1, "level": "error",
                         "message": f"{name} の公理を読めない（定理がないか、ビルドに失敗した）。"})
        elif "sorryAx" in axioms:
            rows.append({"rule": "sorryAx", "file": name, "line": 1, "level": "error", "message": f"{name} は sorry を使う。"})
        elif extra := axioms - allowed:
            rows.append({"rule": "許可にない公理", "file": name, "line": 1, "level": "error",
                         "message": f"{name} が許可にない公理を使う：{'、'.join(sorted(extra))}"})
    return write_sarif(target, "lean", rows)


register(Adapter("lean", frozenset({".lean"}), frozenset(), {
    "test": Step(run_test), "coverage": None, "lint": Step(run_build, conv_lint), "type": Step(run_build, conv_type),
    "complexity": None, "proof": Step(run_proof, conv_proof)}))
