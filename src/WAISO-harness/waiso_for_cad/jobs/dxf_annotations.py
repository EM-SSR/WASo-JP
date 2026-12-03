"""ezdxf で DXF のモデル空間を読み、寸法の値と文字列を JSON で標準出力に書く。

waiso_for_cad/checks/drawing.py が、ezdxf を入れた uv の環境で走らせる。
寸法の値は、DIMENSION の実体の測った値である。文字列は、寸法の上書きの文字列と、TEXT と MTEXT の文字列である。
"""
import json
import sys

import ezdxf


def main(path):
    doc = ezdxf.readfile(path)
    values, strings = [], []
    for entity in doc.modelspace():
        kind = entity.dxftype()
        if kind == "DIMENSION":
            values.append(float(entity.get_measurement()))
            if entity.dxf.get("text", "") not in ("", "<>"):
                strings.append(entity.dxf.text)
        elif kind == "TEXT":
            strings.append(entity.dxf.text)
        elif kind == "MTEXT":
            strings.append(entity.plain_text())
    json.dump({"values": values, "strings": strings}, sys.stdout, ensure_ascii=False)


if __name__ == "__main__":
    main(sys.argv[1])
