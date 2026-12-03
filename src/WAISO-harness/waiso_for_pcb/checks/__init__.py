"""PCB の強いルールの検査 K'_PCB と、成果物の型 Y_PCB。読み込むと waiso_auth に登録する。"""
from waiso_auth import artifact
from waiso_auth.checks import register
from waiso_for_pcb.checks import conductor, kicad, refdes

register({"erc": kicad.erc, "drc": kicad.drc, "conductor": conductor.check, "refdes": refdes.check}, "PCB")
artifact.register({".kicad_sch": {"回路図"}, ".net": {"ネットリスト"}, ".kicad_pcb": {"基板"}}, "PCB")
# 部品表と製造データは、qmd の YAML の type で決まる型である（docs/waiso-auth/pcb/formalization.md の Y_PCB）
artifact.register_types({"部品表", "製造データ"}, "PCB")
