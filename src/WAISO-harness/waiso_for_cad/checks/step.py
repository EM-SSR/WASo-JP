"""STEP のファイルのヘッダーと、検証用のプロパティー（GVP）の読み取り。

GVP は、CAx-IF の推奨手順の形（'volume measure'、'surface area measure'、'centre point' の表現の要素）で読む。
値の単位は mm 系である前提で読む。FreeCAD とアドオンは mm で書く。
"""
import re
from pathlib import Path

AP242 = "AP242_MANAGED_MODEL_BASED_3D_ENGINEERING_MIM_LF"
NUMBER = r"([-+]?\d+(?:\.\d*)?(?:[Ee][-+]?\d+)?)"


def text(path):
    return Path(path).read_text(encoding="latin-1")


def schema(path):
    m = re.search(r"FILE_SCHEMA\s*\(\s*\(\s*'([^']+)'", text(path)[:20000])
    return m.group(1).split()[0] if m else ""


def has_saved_views(path):
    """保存したビューは、AP242 で CAMERA_MODEL_D3 の実体になる（CAx-IF の PMI の推奨手順）。"""
    return "CAMERA_MODEL_D3" in text(path).upper()


def types(path):
    """型の集合（docs/waiso-auth/cad/formalization.md「成果物の形式」）。"""
    if schema(path).upper().startswith(AP242) and has_saved_views(path):
        return {"3D モデル", "2D 図面（AP242）"}
    return {"3D モデル"}


# 関数が返しうる型。waiso_auth.artifact が、型の分野を CAD として登録するのに使う。
TYPES = ("3D モデル", "2D 図面（AP242）")


def gvp(path):
    """送り手の GVP（体積、表面積、重心）。ないものは None にする。"""
    body = text(path)
    volume = re.search(r"'volume measure'\s*,\s*VOLUME_MEASURE\s*\(\s*" + NUMBER, body, re.IGNORECASE)
    area = re.search(r"'surface area measure'\s*,\s*AREA_MEASURE\s*\(\s*" + NUMBER, body, re.IGNORECASE)
    centre = re.search(r"CARTESIAN_POINT\s*\(\s*'centre point'\s*,\s*\(\s*" + ",\\s*".join([NUMBER] * 3), body, re.IGNORECASE)
    return {"volume": float(volume.group(1)) if volume else None,
            "area": float(area.group(1)) if area else None,
            "centroid": [float(centre.group(i)) for i in (1, 2, 3)] if centre else None}
