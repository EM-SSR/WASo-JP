"""Rust のアダプター。試験は cargo test の出力、診断は cargo clippy の JSON のメッセージから共通の形式に変える。

網羅は cargo-llvm-cov が LCOV で書く。安定版のツールチェーンでは命令の網羅だけを測るので、cap は stmt である。
証明は Kani の cargo kani で、Windows では WSL の中で走らせる。どちらのツールも、なければ ToolMissing になる。
"""
import json
import re
import shutil

from waiso_for_software import formats
from waiso_for_software.adapters import (
    OUTPUTS,
    Adapter,
    Step,
    ToolMissing,
    call,
    lizard,
    register,
    require,
)
from waiso_for_software.formats import Case, write_junit, write_sarif

# libtest の 1 行：「test 経路::名前 ... ok」。結果は ok、FAILED、ignored のどれかである
TEST_LINE = re.compile(r"^test (\S+) \.\.\. (ok|FAILED|ignored)", re.MULTILINE)


def run_test(project, out):
    done = call(["cargo", "test", "--no-fail-fast"], project)
    native = out / "cargo-test.txt"
    native.write_text(done.stdout, encoding="utf-8")
    return native


def conv_test(native, target):
    cases = [Case(name.rpartition("::")[0], name, result == "FAILED", "FAILED" if result == "FAILED" else "")
             for name, result in TEST_LINE.findall(native.read_text(encoding="utf-8")) if result != "ignored"]
    return write_junit(target, "cargo test", cases)


def run_coverage(project, out):
    """網羅率は、通った試験だけで測る。test の段の JUnit XML の失敗した試験を --skip で除く。

    Windows の MSVC のツールチェーンでは、試験が 1 件でも失敗すると、試験のプロセスが profraw を書かず、
    cargo llvm-cov は報告を書けない（2026-11-25 に rustc 1.95、cargo-llvm-cov 0.9.2 で確認した）。
    """
    require("cargo-llvm-cov")
    target = out / OUTPUTS["coverage"]
    junit = out / OUTPUTS["test"]
    failed = [c.name for c in formats.junit(junit) if c.failed] if junit.is_file() else []
    skips = ["--", "--exact", *[a for name in failed for a in ("--skip", name)]] if failed else []
    done = call(["cargo", "llvm-cov", "--lcov", "--output-path", str(target), *skips], project)
    if not target.is_file():
        raise ToolMissing(f"cargo llvm-cov が網羅率を書かなかった：{done.stderr.strip()[-400:]}")
    return target


def run_clippy(project, out):
    done = call(["cargo", "clippy", "--all-targets", "--message-format=json"], project)
    native = out / "clippy.jsonl"
    native.write_text(done.stdout, encoding="utf-8")
    return native


def _messages(native):
    """compiler-message の行の、主の span を持つ診断。level が error の診断のうち、clippy の lint でないものを型の誤りとする。

    cargo は lib と test のターゲットで同じファイルを 2 回コンパイルするので、同じ診断を 1 回にする。
    """
    seen = set()
    for msg in _compiler_messages(native):
        key = (msg["rule"], msg["file"], msg["line"], msg["message"])
        if key not in seen:
            seen.add(key)
            yield msg


def _compiler_messages(native):
    for line in native.read_text(encoding="utf-8").splitlines():
        if not line.startswith("{"):
            continue
        msg = json.loads(line)
        diag = msg.get("message") or {}
        span = next((s for s in diag.get("spans", []) if s.get("is_primary")), None)
        if msg.get("reason") == "compiler-message" and span:
            code = (diag.get("code") or {}).get("code") or diag.get("level", "")
            yield {"rule": code, "file": span["file_name"], "line": span["line_start"], "message": diag["message"],
                   "level": "error" if diag.get("level") == "error" else "warning"}


def conv_lint(native, target):
    return write_sarif(target, "clippy", list(_messages(native)))


def conv_type(native, target):
    return write_sarif(target, "rustc", [m for m in _messages(native)
                                         if m["level"] == "error" and not m["rule"].startswith("clippy::")])


def _wsl_path(path):
    # wsl は引数の「\」を消すので、「/」の形で渡す
    found = call(["wsl", "--", "wslpath", "-u", path.as_posix()], path.parent).stdout.strip()
    if not found:
        raise ToolMissing(f"WSL のパスに変換できない：{path}")
    return found


def run_proof(project, out):
    """Kani は Linux と macOS のツールで、Windows の版はない。Windows では WSL の既定のディストリビューションの cargo kani を呼ぶ。
    WSL のビルドの生成物は、Windows の target と混ざらないように、出力のディレクトリーの kani-target に置く。"""
    native = out / "kani.txt"
    if shutil.which("cargo-kani"):
        done = call(["cargo", "kani"], project)
    else:
        require("wsl")
        target = out / "kani-target"
        target.mkdir(exist_ok=True)
        script = f"cd '{_wsl_path(project)}' && CARGO_TARGET_DIR='{_wsl_path(target)}' cargo kani"
        done = call(["wsl", "--", "bash", "-lc", script], project)
        if "no such command" in done.stderr or "cargo: command not found" in done.stderr:
            raise ToolMissing("WSL に cargo kani がない。")
    native.write_text(done.stdout, encoding="utf-8")
    return native


def conv_proof(native, target):
    """Kani の最後の要約の「Verification failed for - 名前」を、失敗したハーネスの result にする。

    要約がない出力（コンパイルの失敗など）は、ハーネスを検査できなかったので、1 件の result にする。
    """
    text = native.read_text(encoding="utf-8")
    failed = re.findall(r"^Verification failed for - (\S+)", text, re.MULTILINE)
    rows = [{"rule": "proof-harness", "file": h, "line": 1, "level": "error", "message": f"証明のハーネス {h} が失敗した。"}
            for h in failed]
    if not re.search(r"^Complete - \d+ successfully verified harnesses", text, re.MULTILINE):
        rows.append({"rule": "proof-harness", "file": "Cargo.toml", "line": 1, "level": "error",
                     "message": "Kani がハーネスの検査を終えなかった：" + text.strip()[-300:]})
    return write_sarif(target, "kani", rows)


register(Adapter("rust", frozenset({".rs"}), frozenset({"stmt"}), {
    "test": Step(run_test, conv_test), "coverage": Step(run_coverage), "lint": Step(run_clippy, conv_lint),
    "type": Step(run_clippy, conv_type), "complexity": Step(lizard.run, lizard.conv),
    "proof": Step(run_proof, conv_proof)}))
