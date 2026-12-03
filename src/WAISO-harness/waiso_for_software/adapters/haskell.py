"""Haskell のアダプター。プロジェクトは cabal で書く。ビルドの出力は出力のディレクトリーの下に置き、プロジェクトを汚さない。

網羅は hpc の式の網羅を命令に、真偽の値を取る式（booleans）を判定に当てる（languages.md の仮説）。MC/DC はない。
型の誤りは GHC 9.10 からの -fdiagnostics-as-json の診断、lint は hlint の --sarif、証明は LiquidHaskell のプラグインである。
LiquidHaskell は SMT ソルバーの z3 を PATH から呼ぶ。z3 は waiso_auth.tools で探し、PATH の先頭に足す。
"""
import json
import os
import re
import xml.etree.ElementTree as ET
from pathlib import Path

from waiso_auth import tools
from waiso_for_software.adapters import (
    OUTPUTS,
    Adapter,
    Step,
    ToolMissing,
    call,
    register,
)
from waiso_for_software.formats import Case, write_junit, write_sarif

SUITE_LINE = re.compile(r"^Test suite (\S+): (PASS|FAIL)", re.MULTILINE)


def run_test(project, out):
    done = call(["cabal", "test", "--enable-coverage", f"--builddir={out / 'dist-cov'}", "--test-show-details=direct"],
                project)
    native = out / "cabal-test.txt"
    native.write_text(done.stdout + done.stderr, encoding="utf-8")
    return native


def conv_test(native, target):
    """cabal は試験のスイートごとの結果だけを共通に出すので、スイートを 1 個の testcase にする。"""
    cases = [Case("cabal", name, result == "FAIL", "FAIL" if result == "FAIL" else "")
             for name, result in SUITE_LINE.findall(native.read_text(encoding="utf-8"))]
    return write_junit(target, "cabal test", cases)


def run_coverage(project, out):
    dist = out / "dist-cov"
    tix = sorted(dist.rglob("*.tix"))
    if not tix:
        raise ToolMissing("hpc の tix がない。先に test の段を走らせる。")
    # mix は「mix/パッケージ/モジュール.mix」に置かれ、hpc は --hpcdir に mix のディレクトリーを求める
    mix = [f"--hpcdir={d}" for d in {p.parent.parent for p in dist.rglob("*.mix")}]
    done = call(["hpc", "report", str(tix[0]), "--per-module", "--xml-output", *mix], project)
    native = out / "hpc.xml"
    native.write_text(done.stdout, encoding="utf-8")
    return native


def _source_of(project, module):
    tail = module.replace(".", "/")
    return next((p for p in project.rglob("*.hs") if p.with_suffix("").as_posix().endswith(tail)
                 and "dist" not in p.parts), None)


def conv_coverage(native, target):
    """hpc report の module ごとの値を LCOV の記録にする。LF/LH は式の箱と通った箱、BRF/BRH は真偽の 2 方向である。

    booleans の count は評価された式の数、true と false は片方の値しか取らなかった式の数である。両方の値を取った式の数は
    count − true − false で、通った方向の数は 2 × 両方 + true + false になる（2026-11-25 に hpc 0.7.0.2 の出力で確認した）。
    """
    project = native.parent.parent
    lines = []
    for module in ET.fromstring(native.read_text(encoding="utf-8")).iter("module"):
        exprs, booleans = module.find("exprs"), module.find("booleans")
        # hpc のモジュールの名前は「パッケージ/モジュール」である
        source = _source_of(project, module.get("name", "").rpartition("/")[2])
        if source is None or exprs is None or booleans is None:
            continue
        true, false, count = (int(booleans.get(k, 0)) for k in ("true", "false", "count"))
        taken = 2 * (count - true - false) + true + false
        lines += [f"SF:{source.as_posix()}", f"LF:{exprs.get('boxes')}", f"LH:{exprs.get('count')}",
                  f"BRF:{2 * int(booleans.get('boxes', 0))}", f"BRH:{taken}", "end_of_record"]
    target.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return target


def run_lint(project, out):
    """hlint は cabal install の導入先（cabal の設定の installdir）にあり、PATH にないことがある。"""
    try:
        hlint = tools.find("hlint", "HLINT", ["cabal/bin/hlint.exe", "cabal/bin/hlint"])
    except FileNotFoundError as e:
        raise ToolMissing(str(e))
    done = call([hlint, ".", "--sarif"], project)
    target = out / OUTPUTS["lint"]
    target.write_text(done.stdout, encoding="utf-8")
    return target


def run_type(project, out):
    done = call(["cabal", "build", f"--builddir={out / 'dist-type'}", "--ghc-options=-fdiagnostics-as-json"], project)
    native = out / "ghc.jsonl"
    native.write_text(done.stdout + done.stderr, encoding="utf-8")
    return native


def conv_type(native, target):
    rows = []
    for line in native.read_text(encoding="utf-8").splitlines():
        if not line.startswith("{"):
            continue
        d = json.loads(line)
        if d.get("severity") == "Error" and d.get("span"):
            text = d.get("message")
            rows.append({"rule": str(d.get("code") or "ghc"), "file": d["span"]["file"], "level": "error",
                         "line": d["span"]["start"]["line"], "message": " ".join(text) if isinstance(text, list) else str(text)})
    return write_sarif(target, "ghc", rows)


def run_proof(project, out):
    """LiquidHaskell は、プロジェクトの cabal が build-depends に liquidhaskell を、ghc-options に -fplugin=LiquidHaskell を
    書いて使う。cabal が liquidhaskell を使わないプロジェクトは、証明する定理を持たない（Thm(δ) = ∅）。"""
    native = out / "liquid.txt"
    if not any("liquidhaskell" in f.read_text(encoding="utf-8") for f in project.glob("*.cabal")):
        native.write_text("", encoding="utf-8")
        return native
    try:
        z3 = Path(tools.find("z3", "Z3", ["z3*/bin/z3.exe", "z3*/bin/z3"])).parent
    except FileNotFoundError as e:
        raise ToolMissing(str(e))
    env = dict(os.environ, PATH=f"{z3}{os.pathsep}{os.environ.get('PATH', '')}")
    done = call(["cabal", "build", f"--builddir={out / 'dist-lh'}"], project, env)
    native.write_text(done.stdout + done.stderr, encoding="utf-8")
    return native


def conv_proof(native, target):
    """LiquidHaskell の「path:line:col: error:」の後に「Liquid Type Mismatch」などが続く診断を、result にする。"""
    rows = [{"rule": "liquid", "file": f, "line": int(n), "level": "error", "message": "LiquidHaskell の検査に失敗した。"}
            for f, n in re.findall(r"^(.+?\.l?hs):(\d+):\d+: error:", native.read_text(encoding="utf-8"), re.MULTILINE)]
    return write_sarif(target, "liquidhaskell", rows)


register(Adapter("haskell", frozenset({".hs", ".lhs"}), frozenset({"stmt", "dec"}), {
    "test": Step(run_test, conv_test), "coverage": Step(run_coverage, conv_coverage), "lint": Step(run_lint),
    "type": Step(run_type, conv_type), "complexity": None, "proof": Step(run_proof, conv_proof)}))
