"""SMT のソルバーのアダプター z3 と cvc5（docs/waiso-auth/software/languages-smt.md、変更 H3）。

定理 t の入力は、ルートの t.smt2（主張の否定の 1 個の assert と check-sat）である。unsat が証明である。
z3 は nlqsat で決定し、証明書を持たない。cvc5 は CPC の証明を出力し、Ethos が別にチェックする。
"""
import json
from pathlib import Path

from waiso_for_software.adapters import (
    Adapter,
    Step,
    ToolMissing,
    call,
    locate,
    register,
)
from waiso_for_software.formats import write_sarif

Z3_SOLVER = ("z3", "Z3", ["z3/bin/z3.exe", "z3/bin/z3"])
CVC5_SOLVER = ("cvc5", "CVC5", ["cvc5-*/cvc5-*/bin/cvc5.exe", "cvc5-*/cvc5-*/bin/cvc5"])
ETHOS = ("ethos", "ETHOS", ["ethos-*/ethos.exe", "ethos-*/ethos"])
CPC = ("Cpc.eo", "CPC_SIGNATURE", ["cvc5-*/cpc-signature/Cpc.eo"])
RESPONSES = {"sat", "unsat", "unknown"}
VERDICTS = {"correct", "incomplete"}
SECONDS = 600


def _theorems(root):
    spec = root / "comparator.json"
    if not spec.is_file():
        raise ToolMissing("プロジェクトのルートに comparator.json（theorem_names）がない。")
    return json.loads(spec.read_text(encoding="utf-8")).get("theorem_names", [])


def response(stdout):
    """r(t)：出力の最初の行。応答の集合にないときは None（⊥）。"""
    first = stdout.strip().splitlines()[0].strip() if stdout.strip() else ""
    return first if first in RESPONSES else None


def run_z3(root, out):
    z3 = locate(*Z3_SOLVER)
    found = {}
    for name in _theorems(root):
        source = root / f"{name}.smt2"
        if not source.is_file():
            found[name] = {"input": False}
            continue
        probe = out / f"{name}.z3.smt2"
        probe.write_text(source.read_text(encoding="utf-8").replace("(check-sat)", "(check-sat-using nlqsat)"),
                         encoding="utf-8")
        done = call([z3, "-smt2", f"-T:{SECONDS}", str(probe)], root)
        found[name] = {"input": True, "response": response(done.stdout)}
    native = out / "z3-proof.json"
    native.write_text(json.dumps(found, ensure_ascii=False), encoding="utf-8")
    return native


def proof_body(stdout):
    """cvc5 の出力の 2 行目から後の証明。外側の括弧の行を除き、Ethos が読むコマンドの列にする。"""
    lines = stdout.strip().splitlines()[1:]
    if lines and lines[0].strip() == "(" and lines[-1].strip() == ")":
        lines = lines[1:-1]
    return "\n".join(lines)


def _ethos(root, out, name, stdout):
    certificate = out / f"{name}.cpc"
    signature = Path(locate(*CPC)).as_posix()
    certificate.write_text(f'(include "{signature}")\n{proof_body(stdout)}\n', encoding="utf-8")
    done = call([locate(*ETHOS), str(certificate)], root)
    verdict = done.stdout.strip().splitlines()[-1].strip() if done.stdout.strip() else ""
    return verdict if verdict in VERDICTS else None


def run_cvc5(root, out):
    cvc5 = locate(*CVC5_SOLVER)
    locate(*ETHOS)
    found = {}
    for name in _theorems(root):
        source = root / f"{name}.smt2"
        if not source.is_file():
            found[name] = {"input": False}
            continue
        done = call([cvc5, f"--tlimit={SECONDS * 1000}", "--dump-proofs", "--proof-format-mode=cpc", str(source)], root)
        answer = response(done.stdout)
        check = _ethos(root, out, name, done.stdout) if answer == "unsat" else None
        found[name] = {"input": True, "response": answer, "ethos": check}
    native = out / "cvc5-proof.json"
    native.write_text(json.dumps(found, ensure_ascii=False), encoding="utf-8")
    return native


def _row(rule, name, message, level="error"):
    return {"rule": rule, "file": name, "line": 1, "level": level, "message": message}


def _solver_rows(name, item):
    if not item["input"]:
        return [_row("入力がない", name, f"{name}.smt2 がない。")]
    if item["response"] == "sat":
        return [_row("反例", name, f"{name} の否定は充足可能（sat）である。主張は偽である。")]
    if item["response"] != "unsat":
        return [_row("決定できない", name, f"{name} の応答は {item['response'] or '応答の集合の外'} である。")]
    return []


def conv_z3(native, target):
    found = json.loads(native.read_text(encoding="utf-8"))
    return write_sarif(target, "z3", [row for name, item in found.items() for row in _solver_rows(name, item)])


def conv_cvc5(native, target):
    rows = []
    for name, item in json.loads(native.read_text(encoding="utf-8")).items():
        rows += _solver_rows(name, item)
        if item.get("response") != "unsat":
            continue
        if item["ethos"] is None:
            rows.append(_row("証明書のチェックの失敗", name, f"Ethos が {name} の CPC の証明を受理しなかった。"))
        elif item["ethos"] == "incomplete":
            rows.append(_row("trust のステップ", name, f"{name} の証明は trust のステップを含む。cvc5 を信頼する部品にする。", "warning"))
    return write_sarif(target, "cvc5", rows)


def _adapter(name, run, conv):
    return Adapter(name, frozenset({".smt2"}), frozenset(), {
        "test": None, "coverage": None, "lint": None, "type": None, "complexity": None, "proof": Step(run, conv)})


register(_adapter("z3", run_z3, conv_z3))
register(_adapter("cvc5", run_cvc5, conv_cvc5))
