"""KiCad の kicad-cli で ERC と DRC を実行し、違反を指摘にする（WAISO の決定 5）。

除外する違反の種類は、理由と組でパラメーターに書く（exclude: {種類: 理由}）。
理由のない除外は受け付けない。除外は判定を変えるので、人間が承認する規則の変更に当たる。
"""
import json
import shutil
import subprocess
import tempfile
from pathlib import Path

from waiso_auth import tools
from waiso_auth.checks import finding


def cli():
    return tools.find("kicad-cli", "KICAD_CLI", ["KiCad*/bin/kicad-cli.exe", "KiCad/*/bin/kicad-cli.exe"])


def _run(args, out):
    proc = subprocess.run([cli(), *args, "--format", "json", "--severity-all", "-o", str(out)],
                          capture_output=True, text=True, encoding="utf-8", errors="replace", check=False)
    if not Path(out).is_file():
        raise RuntimeError(f"kicad-cli が結果を書かなかった：{proc.stderr.strip() or proc.stdout.strip()}")
    return json.loads(Path(out).read_text(encoding="utf-8"))


def _violations(report):
    for sheet in report.get("sheets", [{"violations": report.get("violations", [])}]):
        yield from sheet.get("violations", [])
    yield from report.get("unconnected_items", [])
    yield from report.get("schematic_parity", [])


def _findings(check, path, report, exclude):
    missing = [k for k, why in exclude.items() if not why]
    if missing:
        raise ValueError("除外には理由を書く：" + "、".join(missing))
    out = []
    for v in _violations(report):
        if v.get("type") in exclude:
            continue
        where = "、".join(i.get("description", "") for i in v.get("items", []))
        out.append(finding(check, path, f"{v.get('description', '')}（{v.get('severity')}）", where, v.get("type")))
    return out


PROJECT_FILES = (".kicad_pcb", ".kicad_sch", ".kicad_pro", ".kicad_dru")
LIB_TABLES = ("sym-lib-table", "fp-lib-table")


def _stage(design, tmp):
    """設計のディレクトリーの KiCad のファイルを tmp に写し、写した design のパスを返す。

    ライブラリーの表が設計にないときは、KiCad に付いてくる標準の表を置く。ユーザーの設定に表がない端末
    （KiCad を GUI で一度も起動していない端末）でも、同じ表で検査するためである。kicad-cli は、
    同じ名前の .kicad_pro があるときだけプロジェクトの表を読むので、ないときは空のプロジェクトを置く。
    """
    design, tmp = Path(design), Path(tmp)
    for f in design.parent.iterdir():
        if f.suffix in PROJECT_FILES or f.name in LIB_TABLES:
            shutil.copy(f, tmp)
    template = Path(cli()).parent.parent / "share" / "kicad" / "template"
    for name in LIB_TABLES:
        if not (tmp / name).exists() and (template / name).is_file():
            shutil.copy(template / name, tmp)
    project = (tmp / design.name).with_suffix(".kicad_pro")
    if not project.exists():
        project.write_text("{}", encoding="utf-8")
    return tmp / design.name


def erc(path, params):
    with tempfile.TemporaryDirectory() as tmp:
        report = _run(["sch", "erc", str(_stage(path, tmp))], Path(tmp) / "erc.json")
    return _findings("erc", path, report, params.get("exclude", {}))


def drc(path, params):
    """基板の DRC。基板のディレクトリーの KiCad のファイルを一時的なディレクトリーに写して実行する。

    rules（write_rules の形）は、設計者の .kicad_dru の規則の後ろに足す。元の .kicad_dru は変えない。
    基板と同じ名前の回路図があれば、回路図との照合（schematic parity）もする。
    """
    board = Path(path)
    with tempfile.TemporaryDirectory() as tmp:
        copy = _stage(board, tmp)
        if params.get("rules"):
            dru = copy.with_suffix(".kicad_dru")
            own = dru.read_text(encoding="utf-8") if dru.is_file() else ""
            dru.write_text(merge_rules(own, write_rules(params["rules"])), encoding="utf-8")
        args = ["pcb", "drc", str(copy)]
        if copy.with_suffix(".kicad_sch").is_file():
            args.append("--schematic-parity")
        report = _run(args, Path(tmp) / "drc.json")
    return _findings("drc", path, report, params.get("exclude", {}))


def merge_rules(own, added):
    """設計者の .kicad_dru と WAISO の規則をつなぐ。(version 1) は先頭の 1 行だけにする。"""
    body = [line for line in (own + "\n" + added).splitlines() if line.strip() and line.strip() != "(version 1)"]
    return "\n".join(["(version 1)", *body]) + "\n"


def write_rules(rules):
    """WAISO の規則の値を KiCad のカスタムの規則（.kicad_dru）にする。

    rules は [{"name", "netclass", "constraint", "min"}] で、min は mm の値である。
    """
    lines = ["(version 1)"]
    for r in rules:
        cond = f'(condition "A.NetClass == \'{r["netclass"]}\'")' if r.get("netclass") else ""
        lines.append(f'(rule "{r["name"]}" {cond} (constraint {r["constraint"]} (min {r["min"]}mm)))')
    return "\n".join(lines) + "\n"
