"""Math の検査 K'_Math と、成果物の型 Y_Math。読み込むと waiso_auth に登録する（design.md「登録」）。

.json の関数は、最上位にキー computations を持ち、Neuralware の評価の記録の共通のキー RECORD_KEYS のどれかを
持たない JSON に、数値計算の記録の型を返す。Neuralware の評価の記録と、型が重ならない。
"""
import json
from pathlib import Path

from waiso_auth import artifact
from waiso_auth.checks import register
from waiso_for_math import DOMAIN, GRAMMAR, MATHML, NUMERIC, RECORD_KEYS, TYPES, Z_SPEC
from waiso_for_math.checks import formal, numbers, symbols, theorems

register({"math-symbols": symbols.check_symbols, "math-log": symbols.check_log,
          "math-uncertainty": numbers.check_uncertainty, "math-recompute": numbers.check_recompute,
          "math-z": formal.check_z, "math-ebnf": formal.check_ebnf, "math-mathml": formal.check_mathml,
          "math-theorems": theorems.check}, DOMAIN)


def _json(path):
    try:
        data = json.loads(Path(path).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return set()
    if isinstance(data, dict) and "computations" in data and not all(k in data for k in RECORD_KEYS):
        return {NUMERIC}
    return set()



artifact.register({".zed": {Z_SPEC}, ".ebnf": {GRAMMAR}, ".mml": {MATHML}, ".json": artifact.Detector(_json, {NUMERIC})}, DOMAIN)
artifact.register_types(set(TYPES), DOMAIN)
