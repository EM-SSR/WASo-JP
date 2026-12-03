"""Lean の独立なカーネルのアダプター nanoda と lean4lean（docs/waiso-auth/software/languages-lean.md「独立なカーネル」、変更 H5）。

2 本のブランチは、C++ のカーネルのブランチと同じ環境を、別のカーネルでチェックする。leanexport は、定理ごとに依存の閉包だけを出力する
（`leanexport M… -- t`）。プロジェクトの全てのモジュールを出力すると、標準のライブラリーだけで 600 万行を超えるからである。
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
from waiso_for_software.adapters.lean import STANDARD_AXIOMS, _modules
from waiso_for_software.formats import write_sarif

# ツールチェーンに付属する lean4lean は .olean を読めない（incompatible header）。ソースからビルドしたものを使う
LEAN4LEAN = ("lean4lean", "LEAN4LEAN", ["lean4lean-src/.lake/build/bin/lean4lean.exe", "lean4lean-src/.lake/build/bin/lean4lean"])


def _spec(root):
    spec = root / "comparator.json"
    if not spec.is_file():
        raise ToolMissing("プロジェクトのルートに comparator.json（theorem_names、permitted_axioms）がない。")
    return json.loads(spec.read_text(encoding="utf-8"))


def names(export_lines):
    """NDJSON の名前の行（キー in）から、番号 → 名前の文字列。"""
    table = {0: ""}
    for row in export_lines:
        if "in" not in row:
            continue
        part = row.get("str") or row.get("num")
        prefix = table.get(part["pre"], "")
        piece = str(part.get("str", part.get("i")))
        table[row["in"]] = f"{prefix}.{piece}" if prefix else piece
    return table


def exported(path):
    """エクスポートの（宣言の名前の集合、公理の名前の集合）。"""
    rows = [json.loads(line) for line in Path(path).read_text(encoding="utf-8").splitlines() if line.strip()]
    table = names(rows)
    declared, axioms = set(), set()
    for row in rows:
        for kind in ("thm", "def", "opaque", "axiom", "quot"):
            if kind in row:
                declared.add(table[row[kind]["name"]])
                if kind == "axiom":
                    axioms.add(table[row[kind]["name"]])
    return declared, axioms


def _export(root, out, modules, name):
    """定理の依存の閉包のエクスポート。失敗したら None。"""
    target = out / f"export-{name}.ndjson"
    done = call(["lake", "env", "leanexport", *modules, "--", name], root)
    if done.returncode != 0 or not done.stdout.strip():
        return None
    target.write_text(done.stdout, encoding="utf-8")
    return target


def _closures(root, out):
    """lake build の終了コードと、定理ごとの（エクスポートのパス、Ax_E(t)、宣言）。"""
    spec = _spec(root)
    build = call(["lake", "build"], root).returncode
    modules = _modules(root)
    found = {}
    for name in spec.get("theorem_names", []):
        path = _export(root, out, modules, name)
        if path is None:
            found[name] = None
            continue
        declared, axioms = exported(path)
        # leanexport は、存在しない名前を指定しても meta の 1 行を出力して 0 で終了する。宣言がなければエクスポートの失敗にする
        found[name] = None if name not in declared else {"export": str(path), "axioms": sorted(axioms), "declared": True}
    return spec, build, modules, found


def run_nanoda(root, out):
    spec, build, _, found = _closures(root, out)
    permitted = sorted(STANDARD_AXIOMS | set(spec.get("permitted_axioms", [])))
    for name, item in found.items():
        if item is None:
            continue
        config = out / f"nanoda-{name}.json"
        config.write_text(json.dumps({
            "export_file_path": item["export"], "permitted_axioms": permitted, "unpermitted_axiom_hard_error": False,
            "nat_extension": True, "string_extension": True, "print_success_message": True}), encoding="utf-8")
        done = call(["lake", "env", "nanoda_bin", str(config)], root)
        item["kernel"] = done.returncode
    native = out / "nanoda-proof.json"
    native.write_text(json.dumps({"build": build, "spec": spec, "theorems": found}, ensure_ascii=False), encoding="utf-8")
    return native


def leaves(modules):
    """他のモジュールの接頭辞でないモジュール。lean4lean は名前 W を W と W.A の一覧に展開し、--fresh はそれを拒むからである。"""
    return [m for m in modules if not any(other.startswith(m + ".") for other in modules)]


def run_lean4lean(root, out):
    spec, build, modules, found = _closures(root, out)
    lean4lean = locate(*LEAN4LEAN)
    checked, failed = set(), []
    for module in leaves(modules):
        done = call(["lake", "env", lean4lean, "--fresh", "--verbose", module], root)
        if done.returncode != 0:
            failed.append(module)
        checked |= {line.split()[-1] for line in done.stdout.splitlines() if line.startswith("adding ")}
    for name, item in found.items():
        if item is not None:
            item["declared"] = name in checked
    native = out / "lean4lean-proof.json"
    native.write_text(json.dumps({"build": build, "spec": spec, "theorems": found, "failed_modules": failed},
                                 ensure_ascii=False), encoding="utf-8")
    return native


def _row(rule, file, message):
    return {"rule": rule, "file": file, "line": 1, "level": "error", "message": message}


def _theorem_rows(name, item, allowed, tool):
    if item is None:
        return [_row("エクスポートの失敗", name, f"leanexport が {name} の依存の閉包を出力できなかった（定理がないか、ビルドに失敗した）。")]
    rows = []
    if not item["declared"]:
        rows.append(_row("カーネルのチェックの失敗", name, f"{tool} が {name} をチェックしなかった。"))
    if item.get("kernel"):
        rows.append(_row("カーネルのチェックの失敗", name, f"{tool} の終了コードが {item['kernel']} である。"))
    axioms = set(item["axioms"])
    if "sorryAx" in axioms:
        rows.append(_row("sorryAx", name, f"{name} は sorry を使う。"))
    if extra := axioms - allowed - {"sorryAx"}:
        rows.append(_row("許可にない公理", name, f"{name} が許可にない公理を使う：{'、'.join(sorted(extra))}"))
    return rows


def _conv(native, target, tool):
    data = json.loads(native.read_text(encoding="utf-8"))
    allowed = STANDARD_AXIOMS | set(data["spec"].get("permitted_axioms", []))
    rows = []
    if data["build"]:
        rows.append(_row("カーネルのチェックの失敗", "lakefile", "lake build が失敗した。"))
    for module in data.get("failed_modules", []):
        rows.append(_row("カーネルのチェックの失敗", module, f"{tool} がモジュール {module} の問題を報告した。"))
    for name, item in data["theorems"].items():
        rows += _theorem_rows(name, item, allowed, tool)
    return write_sarif(target, tool, rows)


def conv_nanoda(native, target):
    return _conv(native, target, "nanoda")


def conv_lean4lean(native, target):
    return _conv(native, target, "lean4lean")


def _adapter(name, run, conv):
    return Adapter(name, frozenset({".lean"}), frozenset(), {
        "test": None, "coverage": None, "lint": None, "type": None, "complexity": None, "proof": Step(run, conv)})


register(_adapter("nanoda", run_nanoda, conv_nanoda))
register(_adapter("lean4lean", run_lean4lean, conv_lean4lean))
