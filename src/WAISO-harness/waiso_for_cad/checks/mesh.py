"""メッシュと結果のファイルの検査 mesh-count と mesh-quality（docs/waiso-auth/cad/formalization.md「メッシュ」）。

ファイルは、アドオン FreeCAD-WAISO の mesh_reader で読む。mesh_reader は、addon.md の R_fmt と O(δ) を JSON で返す。
"""
import json
import math
import os
import subprocess
import sys
from functools import lru_cache
from pathlib import Path

import yaml

from waiso_auth.checks import MissingData, finding
from waiso_for_cad.checks import shape

# 環境変数 WAISO_ADDON で、アドオンのルートを指定できる。既定は、このリポジトリーの src/FreeCAD-WAISO である
ADDON = Path(os.environ.get("WAISO_ADDON") or Path(__file__).resolve().parents[3] / "FreeCAD-WAISO")


@lru_cache(maxsize=16)
def _read(path, mtime):
    proc = subprocess.run([sys.executable, "-m", "mesh_reader", path, "--freecad-cmd", shape.freecad_cmd()],
                          cwd=ADDON, capture_output=True, text=True, encoding="utf-8", errors="replace", check=False)
    if proc.returncode != 0:
        raise RuntimeError(proc.stderr.strip() or "mesh_reader が失敗した")
    return json.loads(proc.stdout.strip().splitlines()[-1])


def read(path):
    return _read(str(Path(path).resolve()), Path(path).stat().st_mtime)


def reported(path):
    """報告書の YAML の欄 mesh が挙げる、このファイルの節点と要素の数。

    mesh は nodes、elements、files を持つ。files の項目は、パスか、{path, nodes, elements} である。
    ccx がシェルとはりの要素を frd で立体の要素に展開するときは、frd の項目に、その数を書く。
    """
    path = Path(path).resolve()
    for folder in (path.parent, path.parent.parent):
        for qmd in sorted(folder.glob("*.qmd")):
            text = qmd.read_text(encoding="utf-8")
            if not text.startswith("---"):
                continue
            mesh = (yaml.load(text.split("---", 2)[1], Loader=yaml.BaseLoader) or {}).get("mesh")
            for item in (mesh or {}).get("files") or []:
                item = {"path": item} if isinstance(item, str) else item
                if (qmd.parent / item["path"]).resolve() == path:
                    return {k: int(item.get(k, mesh.get(k))) for k in ("nodes", "elements")}
    raise MissingData("このファイルを挙げる解析の報告書（qmd の YAML の欄 mesh）がない。")


def mesh_count(path, params):
    got, rep, out = read(path), reported(path), []
    for key in ("nodes", "elements"):
        if got[key] != rep[key]:
            out.append(finding("mesh-count", path, f"{key}：ファイル {got[key]}、報告書 {rep[key]}", key, key))
    for name, count in got["fields"].items():
        if count != got["nodes"]:
            out.append(finding("mesh-count", path, f"結果の欄 {name} の値を持つ節点は {count} 個、節点は {got['nodes']} 個",
                               name, "field"))
    return out


def mesh_quality(path, params):
    """params の bounds：{要素の種類: {測度: [下限, 上限]}}。null の端は無限とみなす。

    negative が真なら、j_min か mapdl_jacobian_ratio が負の要素も違反にする（ψ_neg）。
    vtkMeshQuality は、quad8 の測度で NaN を返す。NaN の組は判定しない。
    """
    # 出典に値のない族の規則は bounds が空で、述語は常に偽である（docs/waiso-auth/cad/formalization.md「メッシュ」）
    if not any(params.get("bounds", {}).values()) and not params.get("negative"):
        return []
    rows = {(k, m): (lo, hi) for k, m, lo, hi in read(path)["quality"]}
    out, judged = [], 0
    for kappa, measures in params.get("bounds", {}).items():
        for measure, (lo, hi) in measures.items():
            if (kappa, measure) not in rows or any(map(math.isnan, rows[kappa, measure])):
                continue
            judged += 1
            got_lo, got_hi = rows[kappa, measure]
            if (lo is not None and got_lo < float(lo)) or (hi is not None and got_hi > float(hi)):
                out.append(finding("mesh-quality", path, f"{kappa} の {measure}：[{got_lo:.6g}, {got_hi:.6g}]、"
                                    f"許す範囲 [{lo}, {hi}]", f"{kappa} {measure}", measure))
    if params.get("negative"):
        for (kappa, measure), (got_lo, _) in rows.items():
            if measure in ("j_min", "mapdl_jacobian_ratio") and not math.isnan(got_lo):
                judged += 1
                if got_lo < 0:
                    out.append(finding("mesh-quality", path, f"{kappa} の {measure} の最小が負：{got_lo:.6g}",
                                       f"{kappa} {measure}", "negative"))
    if not judged:
        raise MissingData("規則のしきい値に当たる、値のある要素の種類と測度の組がない。")
    return out
