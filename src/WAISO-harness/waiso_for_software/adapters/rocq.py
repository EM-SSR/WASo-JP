"""Rocq のアダプター（docs/waiso-auth/software/languages-rocq.md、変更 H1）。

プロジェクトは _CoqProject で書く。Rocq Platform は make を持たないので、rocq dep -sort の順に rocq compile を呼ぶ。
証明のチェックは、定理ごとの Print Assumptions と rocqchk である。GeoCoq は user-contrib にないので、roots の下の
GeoCoq-*-src/theories を論理パス GeoCoq に追加する。
"""
import json
import re
from pathlib import Path

from waiso_auth import tools
from waiso_for_software.adapters import (
    Adapter,
    Step,
    ToolMissing,
    call,
    locate,
    register,
)
from waiso_for_software.formats import write_sarif

ROCQ = ("rocq", "ROCQ", ["Rocq-Platform-*/bin/rocq.exe", "Rocq-Platform-*/bin/rocq"])
ROCQCHK = ("rocqchk", "ROCQCHK", ["Rocq-Platform-*/bin/rocqchk.exe", "Rocq-Platform-*/bin/rocqchk"])
GEOCOQ = "GeoCoq-*-src/theories"

# 診断は「File "パス", line N, characters a-b:」の行と、次の Error: か Warning: の行の組である
DIAGNOSTIC = re.compile(r'^File "(.+?)", line (\d+), characters [^\n]*\n(Error|Warning):?\s*(.*)$', re.MULTILINE)
# Print Assumptions の「名前 : 型」の行と、チェックを外した宣言の「名前 is assumed to be …」の行
ASSUMED = re.compile(r"^(\S+) is assumed to be ", re.MULTILINE)
AXIOM_LINE = re.compile(r"^(\S+) : ", re.MULTILINE)
CLOSED = "Closed under the global context"
DECLARATION = re.compile(r"^\s*(?:Theorem|Lemma|Fact|Remark|Corollary|Proposition|Example)\s+([^\s:(]+)", re.MULTILINE)
PROOF_END = re.compile(r"\b(Qed|Defined|Admitted)\.")


class Project:
    """_CoqProject を持つディレクトリー。args は rocq compile の -Q と -R、files は .v のファイル。"""

    def __init__(self, root):
        spec = root / "_CoqProject"
        if not spec.is_file():
            raise ToolMissing("プロジェクトのルートに _CoqProject がない。")
        self.root = root
        self.args, self.files, self.bindings = [], [], []
        for line in spec.read_text(encoding="utf-8").splitlines():
            words = line.split()
            if len(words) == 3 and words[0] in ("-Q", "-R"):
                self.args += words
                self.bindings.append((Path(words[1]), words[2]))
            elif len(words) == 1 and words[0].endswith(".v"):
                self.files.append(words[0])
        self.args += _geocoq_args()

    def module(self, file):
        """.v のファイルの論理パス。-Q か -R の束縛のうち、最も深いディレクトリーを使う。"""
        rel = Path(file)
        for directory, prefix in sorted(self.bindings, key=lambda b: len(b[0].parts), reverse=True):
            if directory == Path(".") or directory in rel.parents:
                parts = rel.relative_to(directory).with_suffix("").parts
                return ".".join([prefix, *parts])
        return ".".join(rel.with_suffix("").parts)


def _geocoq_args():
    for root in tools.roots():
        if hit := sorted(root.glob(GEOCOQ)):
            return ["-Q", str(hit[-1]), "GeoCoq"]
    return []


def _compile_all(project, rocq):
    """rocq dep -sort の順に全てのファイルをコンパイルする。戻り値は（終了コード、出力の全文）。"""
    order = call([rocq, "dep", "-f", "_CoqProject", "-sort"], project.root)
    if order.returncode:
        return 1, order.stdout + order.stderr
    code, log = 0, []
    for file in order.stdout.split():
        done = call([rocq, "compile", *project.args, file], project.root)
        code |= done.returncode != 0
        log.append(done.stdout + done.stderr)
    return int(code), "\n".join(log)


def build(root):
    """プロジェクトを依存の順にコンパイルする。戻り値は（Project、rocq の実行ファイル、終了コード、出力）。"""
    project = Project(root)
    rocq = locate(*ROCQ)
    code, log = _compile_all(project, rocq)
    return project, rocq, code, log


def run_build(root, out):
    _, _, code, log = build(root)
    native = out / "rocq-build.txt"
    native.write_text(f"exit {code}\n{log}", encoding="utf-8")
    return native


def _diagnostics(native):
    return [{"rule": "rocq", "file": f, "line": int(n), "level": level.lower(), "message": msg.strip()}
            for f, n, level, msg in DIAGNOSTIC.findall(native.read_text(encoding="utf-8"))]


def conv_lint(native, target):
    return write_sarif(target, "rocq", _diagnostics(native))


def conv_type(native, target):
    return write_sarif(target, "rocq", [d for d in _diagnostics(native) if d["level"] == "error"])


def admitted(project):
    """Adm(δ)：証明を Admitted. で終了する宣言の名前（論理パスを含まない）。"""
    names = set()
    for file in project.files:
        text = (project.root / file).read_text(encoding="utf-8")
        for found in DECLARATION.finditer(text):
            end = PROOF_END.search(text, found.end())
            if end and end.group(1) == "Admitted":
                names.add(found.group(1))
    return names


def assumptions(text):
    """Print Assumptions の出力の（Ax(t)、Uc(t)）。出力がなければ Ax(t) = ⊥ として None を返す。"""
    if text is None:
        return None, set()
    if CLOSED in text:
        return set(), set()
    body = text.split("Axioms:", 1)[-1]
    return set(AXIOM_LINE.findall(body)), set(ASSUMED.findall(text))


def _print_assumptions(project, rocq, out, names):
    """定理ごとに WaisoAx_k.v を作ってコンパイルする。存在しない名前は同じファイルの後の行の実行を停止させるので、1 ファイル 1 定理にする。

    Redirect は Print Assumptions が失敗しても空の t_k.out を作る。コンパイルが失敗した定理は、出力なし（⊥）にする。
    """
    imports = "\n".join(f"Require Import {project.module(f)}." for f in project.files)
    texts = {}
    for k, name in enumerate(names):
        probe = out / f"WaisoAx_{k}.v"
        probe.write_text(f'{imports}\nRedirect "t_{k}" Print Assumptions {name}.\n', encoding="utf-8")
        done = call([rocq, "compile", *project.args, "-output-directory", str(out), str(probe)], project.root)
        result = out / f"t_{k}.out"
        texts[name] = result.read_text(encoding="utf-8") if done.returncode == 0 and result.is_file() else None
    return texts


def run_proof(root, out):
    project = Project(root)
    spec = root / "comparator.json"
    if not spec.is_file():
        raise ToolMissing("プロジェクトのルートに comparator.json（theorem_names、permitted_axioms）がない。")
    names = json.loads(spec.read_text(encoding="utf-8")).get("theorem_names", [])
    rocq = locate(*ROCQ)
    build, _ = _compile_all(project, rocq)
    texts = _print_assumptions(project, rocq, out, names)
    modules = [project.module(f) for f in project.files]
    chk = call([locate(*ROCQCHK), "-silent", "-o", *project.args, *modules], root)
    native = out / "rocq-proof.json"
    native.write_text(json.dumps({"build": build, "chk": chk.returncode, "spec": str(spec), "texts": texts,
                                  "admitted": sorted(admitted(project)), "summary": chk.stdout + chk.stderr},
                                 ensure_ascii=False), encoding="utf-8")
    return native


def _failure(file, message):
    return {"rule": "カーネルのチェックの失敗", "file": file, "line": 1, "level": "error", "message": message}


def conv_proof(native, target):
    data = json.loads(native.read_text(encoding="utf-8"))
    spec = json.loads(Path(data["spec"]).read_text(encoding="utf-8"))
    allowed, adm = set(spec.get("permitted_axioms", [])), set(data["admitted"])
    rows = []
    if data["build"]:
        rows.append(_failure("_CoqProject", "rocq compile が失敗した。"))
    if data["chk"]:
        rows.append(_failure("_CoqProject", f"rocqchk の終了コードが {data['chk']} である。"))
    for name in spec.get("theorem_names", []):
        axioms, unchecked = assumptions(data["texts"].get(name))
        if axioms is None:
            rows.append(_failure(name, f"{name} の Print Assumptions の出力がない（定理がないか、ビルドに失敗した）。"))
            continue
        if used := axioms & adm:
            rows.append({"rule": "Admitted", "file": name, "line": 1, "level": "error",
                         "message": f"{name} は Admitted の宣言に依存する：{'、'.join(sorted(used))}"})
        if extra := axioms - adm - allowed:
            rows.append({"rule": "許可にない公理", "file": name, "line": 1, "level": "error",
                         "message": f"{name} が許可にない公理を使う：{'、'.join(_qualified(sorted(extra), data['summary']))}"})
        if unchecked:
            rows.append({"rule": "チェックを外した宣言", "file": name, "line": 1, "level": "error",
                         "message": f"{name} はチェックを外した宣言に依存する：{'、'.join(sorted(unchecked))}"})
    return write_sarif(target, "rocq", rows)


def _qualified(names, summary):
    """Print Assumptions の名前（論理パスなし）に、rocqchk の要約の論理パスを付ける。要約になければそのまま。"""
    full = set(re.findall(r"[\w.']+", summary))
    return [next((f for f in sorted(full) if f.endswith("." + n)), n) for n in names]


register(Adapter("rocq", frozenset({".v"}), frozenset(), {
    "test": None, "coverage": None, "lint": Step(run_build, conv_lint), "type": Step(run_build, conv_type),
    "complexity": None, "proof": Step(run_proof, conv_proof)}))
