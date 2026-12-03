"""FreeCAD 側が書いた交換のファイル（JSON）を読む。

交換のファイルの形は、freecad_waiso/export/payload.py が決める。
"""

import json
from pathlib import Path

from freecad_waiso.pmi.vocabulary import PAYLOAD_VERSION


class PayloadError(ValueError):
    """交換のファイルの中身が、この版の形に合わない。"""


def load_payload(path):
    """交換のファイルを読み、BREP のパスを絶対のパスにして返す。

    BREP のパスは、交換のファイルがあるディレクトリーからの相対のパスである。
    """
    payload_path = Path(path).resolve()
    payload = json.loads(payload_path.read_text(encoding="utf-8"))
    if payload.get("version") != PAYLOAD_VERSION:
        raise PayloadError(
            f"交換のファイルの版が {payload.get('version')} である。"
            f"この xcaf_writer は版 {PAYLOAD_VERSION} を読む。"
        )
    for solid in payload["solids"]:
        solid["brep"] = str(payload_path.parent / solid["brep"])
    return payload
