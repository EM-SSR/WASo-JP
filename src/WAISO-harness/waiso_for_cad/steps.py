"""解析の報告書の FDA 2023 の 9 段の手順。ν(δ, k) と ν̂(δ)（docs/waiso-auth/cad/formalization.md「工程と成果物」）。

ν̂ は、報告書の YAML の steps の欄（手順の番号 → 記録の節の名前）のうち、手順 1 から続けて記録がある最大の番号である。
"""
import re
from pathlib import Path

import yaml

from waiso_auth import REPO

# 決定 22：手順 1〜3 は SRR までに、4〜6 は PDR までに、7〜9 は CDR までに終える
DUE = {"SRR": 3, "PDR": 6, "CDR": 9, "QR": 9, "AR": 9, "ORR": 9}
REPORT_CODE = "ANA"


def required(code, review):
    return DUE.get(review, 0) if code == REPORT_CODE else 0


def done(path):
    if not path:
        return 0
    file = Path(path) if Path(path).is_absolute() else REPO / path
    if not file.is_file():
        return 0
    m = re.match(r"^\ufeff?---\n(.*?)\n---", file.read_text(encoding="utf-8"), re.DOTALL)
    recorded = (yaml.load(m.group(1), Loader=yaml.BaseLoader) or {}).get("steps", {}) if m else {}
    n = 0
    while str(n + 1) in recorded and str(recorded[str(n + 1)]).strip():
        n += 1
    return n
