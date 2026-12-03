"""プリント基板（PCB）のプロファイル Π_PCB。KiCad の検査と、PCB の工程の表を waiso_auth に登録する。

式は docs/waiso-auth/pcb/formalization.md に従う。
"""
from waiso_auth import REPO

PROCESS_MD = REPO / "docs" / "waiso-auth" / "pcb" / "process.md"
# organize の工程のモデルの名前。分ける前の WAISO と同じ名前にし、登録済みのプロジェクトの状態を保つ。
MODEL = "waiso"
DOMAIN = "PCB"
# 親の分野（決定 53）。Docs の検査、型、規則も、この分野の審査に使う
PARENT = "Docs"
