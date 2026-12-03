"""数学のプロファイル Π_Math。親は SW である（決定 54）。

式は docs/waiso-auth/math/ の formalization.md と checks.md に、設計は design.md に従う。
形式の証明の .lean のファイルは SW の型「ソースコード」を持ち、SW の証明の検査がそのまま適用される。
"""
from waiso_auth import REPO

DOMAIN = "Math"
PARENT = "SW"
# qmd の YAML の type で決まる型（formalization.md「成果物の形式」）
TYPES = ("定式化のドキュメント", "記号表", "定理と証明の対応の記録", "不確かさの評価")
NUMERIC = "数値計算の記録"
Z_SPEC = "Z 仕様"
GRAMMAR = "文法"
MATHML = "数式の MathML"
# Neuralware の評価の記録の共通のキー（waiso_for_neuralware.records.COMMON と同じ値。Math は Neuralware を読み込まない）
RECORD_KEYS = ("recorded", "target", "tool", "tool_version")
PROCESS_MD = REPO / "docs" / "waiso-auth" / "math" / "process.md"
MODEL = "waiso-math"
