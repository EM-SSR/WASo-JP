"""Isabelle のアダプター（docs/waiso-auth/software/languages-isabelle.md、変更 H2）。

Windows では、Isabelle に付属する Cygwin の bash で isabelle を実行する。PATH の bash（Git Bash など）は使わない。
証明のチェックは、定理ごとの理論 Check_k の thm_oracles と、ROOT と .thy の走査である。
"""
import json
import os
import re
import uuid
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

ISABELLE = ("isabelle", "ISABELLE", ["Isabelle20*/bin/isabelle"])
AFP = "afp-*/thys"
# build_log はセッションの名前で最後のビルドの記録を読む。名前を実行ごとに変えないと、ビルドに失敗した回に前の回の記録を読む
CHECK_PREFIX = "WAISO_Check_"

# build_log の見出し「Error (line 2 of "パス"):」。本文は次の見出しまで続く
HEADING = re.compile(r'^(Error|Warning|Output) \(line (\d+) of "(.+?)"\):\s*$', re.MULTILINE)
SKIPPING_OPTIONS = re.compile(r"\b(quick_and_dirty|skip_proofs|condition_proofs)\b")
AXIOMATIZATION = re.compile(r"^\s*(?:axiomatization\b.*?\bwhere\s+|oracle\s+)(\w+)", re.MULTILINE | re.DOTALL)
OOPS = re.compile(r"\boops\b")


def cygwin(path):
    """D:\\x\\y → /cygdrive/d/x/y"""
    p = Path(path).resolve()
    return f"/cygdrive/{p.drive[0].lower()}{p.as_posix()[2:]}"


class Isabelle:
    """Isabelle のホームと、Cygwin の bash で isabelle のサブコマンドを実行する関数。"""

    def __init__(self):
        script = Path(locate(*ISABELLE))
        self.home = script.parent.parent
        self.bash = self.home / "contrib" / "cygwin" / "bin" / "bash.exe"
        if not self.bash.is_file():
            raise ToolMissing(f"Isabelle の Cygwin の bash がない：{self.bash}")
        self.script = cygwin(script)
        self.afp = _afp_root()

    def run(self, args, cwd):
        env = {**os.environ, "HOME": os.environ.get("USERPROFILE", str(Path.home())), "LANG": "en_US.UTF-8",
               "CHERE_INVOKING": "true"}
        line = " ".join([self.script, *(f'"{a}"' for a in args)])
        return call([str(self.bash), "--login", "-c", line], cwd, env=env)

    def build(self, session, dirs, cwd):
        """isabelle build と build_log -v の出力。戻り値は（終了コード、ログ）。"""
        args = ["build", "-o", "quick_and_dirty=false"]
        if self.afp:
            args += ["-A", cygwin(self.afp)]
        for d in dirs:
            args += ["-d", cygwin(d)]
        done = self.run([*args, session], cwd)
        log = self.run(["build_log", "-v", session], cwd)
        return done.returncode, done.stdout + done.stderr + "\n" + log.stdout + log.stderr


def _afp_root():
    for root in tools.roots():
        if hit := sorted(root.glob(AFP)):
            return hit[-1].parent
    return None


def session_of(root):
    """プロジェクトのセッションの名前（comparator.json の session）。"""
    return _spec(root)["session"]


def _spec(root):
    spec = root / "comparator.json"
    if not spec.is_file():
        raise ToolMissing("プロジェクトのルートに comparator.json（session、theorem_names、permitted_axioms）がない。")
    return json.loads(spec.read_text(encoding="utf-8"))


def messages(log):
    """build_log の見出しごとの（種類、パス、行、本文）。"""
    found = list(HEADING.finditer(log))
    out = []
    for k, m in enumerate(found):
        end = found[k + 1].start() if k + 1 < len(found) else len(log)
        out.append((m.group(1), m.group(3), int(m.group(2)), log[m.end():end].strip()))
    return out


def run_build(root, out):
    code, log = Isabelle().build(_spec(root)["session"], [root], root)
    native = out / "isabelle-build.json"
    native.write_text(json.dumps({"exit": code, "log": log, "root": str(root)}, ensure_ascii=False), encoding="utf-8")
    return native


def _oops_rows(root):
    rows = []
    for thy in sorted(root.rglob("*.thy")):
        text = thy.read_text(encoding="utf-8")
        for m in OOPS.finditer(text):
            rows.append({"rule": "oops", "file": str(thy), "line": text.count("\n", 0, m.start()) + 1,
                         "level": "warning", "message": "証明を oops で中止した。定理は作られない。"})
    return rows


def conv_lint(native, target):
    data = json.loads(native.read_text(encoding="utf-8"))
    rows = [{"rule": "isabelle", "file": path, "line": line, "level": kind.lower(), "message": body[:500]}
            for kind, path, line, body in messages(data["log"]) if kind in ("Error", "Warning")]
    return write_sarif(target, "isabelle", rows + _oops_rows(Path(data["root"])))


def conv_type(native, target):
    data = json.loads(native.read_text(encoding="utf-8"))
    rows = [{"rule": "isabelle", "file": path, "line": line, "level": "error", "message": body[:500]}
            for kind, path, line, body in messages(data["log"]) if kind == "Error"]
    return write_sarif(target, "isabelle", rows)


def skipping_options(root):
    """Opt(δ)：ROOT のファイルで、証明を省くオプションを記載した行の（パス、行番号）。"""
    out = []
    for spec in sorted(root.rglob("ROOT")):
        for n, line in enumerate(spec.read_text(encoding="utf-8").splitlines(), 1):
            if SKIPPING_OPTIONS.search(line):
                out.append((str(spec), n))
    return out


def declared_axioms(root):
    """Axz(δ)：.thy の axiomatization と oracle の名前と、その（パス、行番号）。"""
    out = {}
    for thy in sorted(root.rglob("*.thy")):
        text = thy.read_text(encoding="utf-8")
        for m in AXIOMATIZATION.finditer(text):
            out[m.group(1)] = (str(thy), text.count("\n", 0, m.start()) + 1)
    return out


def _write_check_session(root, out, session, names, check_session):
    """定理ごとに理論 Check_k を 1 個作る。誤りは同じ理論の後のコマンドの実行を停止させるからである。"""
    check = out / check_session
    check.mkdir(parents=True, exist_ok=True)
    imports = " ".join(f'"{session}.{p.stem}"' for p in sorted(root.glob("*.thy")))
    theories = []
    for k, name in enumerate(names):
        theory = f"Check_{k}"
        (check / f"{theory}.thy").write_text(
            f"theory {theory}\n  imports {imports}\nbegin\nthm_oracles {name}\nend\n", encoding="utf-8")
        theories.append(theory)
    (check / "ROOT").write_text(f"session {check_session} = {session} +\n  theories\n    "
                                + "\n    ".join(theories) + "\n", encoding="utf-8")
    return check


def oracles(log, k):
    """Orc(t_k)：Check_k が出力した「oracles:」の後の名前。出力がなければ None（⊥）。"""
    for kind, path, _, body in messages(log):
        if kind == "Output" and Path(path).stem == f"Check_{k}" and body.startswith("oracles:"):
            return {w.strip(",") for w in body[len("oracles:"):].split()}
    return None


def run_proof(root, out):
    spec = _spec(root)
    isabelle = Isabelle()
    names = spec.get("theorem_names", [])
    build, _ = isabelle.build(spec["session"], [root], root)
    check_session = CHECK_PREFIX + uuid.uuid4().hex[:12]
    check = _write_check_session(root, out, spec["session"], names, check_session)
    _, log = isabelle.build(check_session, [root, check], root)
    native = out / "isabelle-proof.json"
    native.write_text(json.dumps({
        "build": build, "spec": spec, "options": skipping_options(root), "axioms": declared_axioms(root),
        "oracles": {name: _as_list(oracles(log, k)) for k, name in enumerate(names)}}, ensure_ascii=False),
        encoding="utf-8")
    return native


def _as_list(found):
    return None if found is None else sorted(found)


def _row(rule, file, message, line=1):
    return {"rule": rule, "file": file, "line": line, "level": "error", "message": message}


def conv_proof(native, target):
    data = json.loads(native.read_text(encoding="utf-8"))
    allowed = set(data["spec"].get("permitted_axioms", []))
    rows = []
    if data["build"]:
        rows.append(_row("カーネルのチェックの失敗", "ROOT", "isabelle build が失敗した。"))
    for path, line in data["options"]:
        rows.append(_row("証明を省く設定", path, "ROOT のオプションが証明を省く。", line))
    for name, (path, line) in data["axioms"].items():
        if name not in allowed:
            rows.append(_row("許可にない公理", path, f"許可にない公理 {name} を宣言した。", line))
    for name, found in data["oracles"].items():
        if found is None:
            rows.append(_row("定理がない", name, f"{name} の thm_oracles の出力がない（定理がないか、ビルドに失敗した）。"))
            continue
        if "skip_proof" in found:
            rows.append(_row("sorry", name, f"{name} は sorry に依存する。"))
        if other := sorted(set(found) - {"skip_proof"}):
            rows.append(_row("オラクル", name, f"{name} はオラクルに依存する：{'、'.join(other)}"))
    return write_sarif(target, "isabelle", rows)


register(Adapter("isabelle", frozenset({".thy"}), frozenset(), {
    "test": None, "coverage": None, "lint": Step(run_build, conv_lint), "type": Step(run_build, conv_type),
    "complexity": None, "proof": Step(run_proof, conv_proof)}))
