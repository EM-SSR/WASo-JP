"""LED の表示灯の基板の設計データ（成果物 PCB、LED-IND-PCB の版 B、CDR の成熟度は Baseline）。

KiCad 9 に入っている Python（%ProgramFiles%/KiCad/9.0/bin/python.exe）の pcbnew で、
../kicad/led-indicator.kicad_pcb と、ネットクラスを持つ ../kicad/led-indicator.kicad_pro を作る。
先に led_indicator.py を実行して、回路図とネットリストを作っておく。

- フットプリントは、KiCad 9 の標準のライブラリーから読む。
- 各パッドには、ネットリスト（led-indicator.net）のネットを付ける。
- 外形は、縦 13.0 mm、横 19.0 mm の長方形にする（REQ-10）。板厚は 1.6 mm にする（REQ-11）。
- 参照指定の文字（REQ-9）と、XD1 の極性の文字（REQ-3）を、F.SilkS の層に置く。
- ネットクラスの名前と値は、docs/waiso/rules/pcb.md の WP-14 に合わせる。
- 基板の表題欄に、題名、発行日、改訂の記号、法的所有者、識別番号を書く。
  ガーバーの X2 の属性に、改訂の記号が入る（規則 WP-30）。
"""
import json
import os
import re
from pathlib import Path

import pcbnew

NAME = "led-indicator"
KICAD = Path(__file__).resolve().parent.parent / "kicad"
FP_DIR = Path(os.environ.get("ProgramFiles", r"C:\Program Files")) / "KiCad" / "9.0" / "share" / "kicad" / "footprints"

# 基板の左上の角。KiCad の座標（mm）で置く。
LEFT, TOP = 100.0, 100.0
WIDTH, HEIGHT = 19.0, 13.0
THICKNESS = 1.6

# 参照指定、フットプリント、中心の座標（mm）、回転（度）。
PARTS = [
    ("XD1", "Connector_PinHeader_2.54mm", "PinHeader_1x02_P2.54mm_Vertical", (104.0, 105.0), 0),
    ("RA1", "Resistor_SMD", "R_0603_1608Metric", (110.0, 105.0), 0),
    ("PF1", "LED_SMD", "LED_0805_2012Metric", (115.0, 105.0), 180),
]

# 参照指定の文字の位置（mm）。各部品の外形から 3.0 mm 以内に置く（REQ-9）。
REF_TEXT = {"XD1": (104.0, 102.4), "RA1": (110.0, 103.0), "PF1": (115.0, 103.0)}

# 極性の文字。XD1 の 1 番ピンのランドの左に「+」、2 番ピンのランドの左に「−」を置く（REQ-3）。
MARKS = [("+", (101.7, 105.0)), ("−", (101.7, 107.54))]

# 基板の識別番号と改訂の記号（規則 WP-7）。
REV = "B"
DATE = "2026-11-21"
BOARD_ID = (f"LED-IND-PCB {REV}", (110.0, 111.6))

# ネットクラス（WP-14 の名前）。+5V は PWR15 に入れ、ほかのネットは Default に入れる。
NETCLASSES = [
    {"name": "Default", "clearance": 0.2, "track_width": 0.3},
    {"name": "PWR15", "clearance": 0.2, "track_width": 0.8},
    {"name": "PWR30", "clearance": 0.25, "track_width": 0.8},
    {"name": "PWR50", "clearance": 0.6, "track_width": 0.8},
]
PATTERNS = [{"netclass": "PWR15", "pattern": "+5V"}]

# 配線。ネット、幅（mm）、点の列（mm）。全て F.Cu に置く。
TRACKS = [
    ("+5V", 0.8, [(104.0, 105.0), (109.175, 105.0)]),
    ("LED_A", 0.3, [(110.825, 105.0), (114.0625, 105.0)]),
    ("GND", 0.5, [(115.9375, 105.0), (115.9375, 109.5), (104.0, 109.5), (104.0, 107.54)]),
]


def to_iu(v):
    """mm の値を KiCad の内部の単位にする。"""
    return pcbnew.FromMM(v)


def point(x, y):
    return pcbnew.VECTOR2I(to_iu(x), to_iu(y))


def netlist_nets(path):
    """ネットリストから、{(参照指定, ピン): ネットの名前} を読む。"""
    text = path.read_text(encoding="utf-8")
    out = {}
    for block in re.split(r"\(net\s*\n", text)[1:]:
        name = re.search(r'\(name "([^"]*)"\)', block).group(1)
        for ref, pin in re.findall(r'\(ref "([^"]+)"\)\s*\(pin "([^"]+)"\)', block):
            out[(ref, pin)] = name
    return out


def symbol_uuids(path):
    """回路図から、{参照指定: シンボルの UUID} を読む。DRC の回路図との照合に使う。"""
    text = path.read_text(encoding="utf-8")
    out = {}
    for block in text.split("\n  (symbol\n")[1:]:
        uuid = re.search(r"\(uuid ([0-9a-f-]+)\)", block)
        ref = re.search(r'\(reference "([^"]+)"\)', block)
        if uuid and ref:
            out[ref.group(1)] = uuid.group(1)
    return out


def silk_text(board, text, xy, size=1.0):
    t = pcbnew.PCB_TEXT(board)
    t.SetText(text)
    t.SetPosition(point(*xy))
    t.SetLayer(pcbnew.F_SilkS)
    t.SetTextSize(pcbnew.VECTOR2I(to_iu(size), to_iu(size)))
    t.SetTextThickness(to_iu(size * 0.15))
    board.Add(t)


def write_project(path):
    classes = []
    for c in NETCLASSES:
        classes.append({
            "name": c["name"], "clearance": c["clearance"], "track_width": c["track_width"],
            "via_diameter": 0.6, "via_drill": 0.3, "microvia_diameter": 0.3, "microvia_drill": 0.1,
            "diff_pair_width": 0.2, "diff_pair_gap": 0.25, "diff_pair_via_gap": 0.25,
            "wire_width": 6, "bus_width": 12, "line_style": 0, "pcb_color": "rgba(0, 0, 0, 0.000)",
            "schematic_color": "rgba(0, 0, 0, 0.000)", "priority": 2147483647 if c["name"] == "Default" else 0,
        })
    project = json.loads(path.read_text(encoding="utf-8")) if path.is_file() else {}
    project.setdefault("meta", {"filename": path.name, "version": 3})
    project["net_settings"] = {"classes": classes, "meta": {"version": 4}, "net_colors": None,
                               "netclass_assignments": None, "netclass_patterns": PATTERNS}
    path.write_text(json.dumps(project, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")


def main():
    nets_of = netlist_nets(KICAD / f"{NAME}.net")
    uuids = symbol_uuids(KICAD / f"{NAME}.kicad_sch")
    board = pcbnew.BOARD()
    board.GetDesignSettings().SetBoardThickness(to_iu(THICKNESS))
    board.SetCopperLayerCount(2)
    tb = board.GetTitleBlock()
    tb.SetTitle("基板の設計データ（LED の表示灯）")
    tb.SetDate(DATE)
    tb.SetRevision(REV)
    tb.SetCompany("WASo-JP")
    tb.SetComment(0, "LED-IND-PCB")

    for name in sorted(set(nets_of.values())):
        board.Add(pcbnew.NETINFO_ITEM(board, name))

    for ref, lib, fp_name, (x, y), rot in PARTS:
        fp = pcbnew.FootprintLoad(str(FP_DIR / f"{lib}.pretty"), fp_name)
        fp.SetReference(ref)
        fp.SetFPID(pcbnew.LIB_ID(lib, fp_name))
        fp.SetPath(pcbnew.KIID_PATH("/" + uuids[ref]))
        board.Add(fp)
        fp.SetPosition(point(x, y))
        fp.SetOrientationDegrees(rot)
        ref_field = fp.Reference()
        ref_field.SetPosition(point(*REF_TEXT[ref]))
        ref_field.SetTextAngleDegrees(0)
        for pad in fp.Pads():
            net = nets_of.get((ref, pad.GetNumber()))
            if net:
                pad.SetNet(board.FindNet(net))

    for ref, lib, fp_name, _, _ in PARTS:
        fp = board.FindFootprintByReference(ref)
        values = {"XD1": "Conn_01x02", "RA1": "300Ω", "PF1": "Green"}
        fp.SetValue(values[ref])

    corners = [(LEFT, TOP), (LEFT + WIDTH, TOP), (LEFT + WIDTH, TOP + HEIGHT), (LEFT, TOP + HEIGHT)]
    for a, b in zip(corners, corners[1:] + corners[:1]):
        seg = pcbnew.PCB_SHAPE(board, pcbnew.SHAPE_T_SEGMENT)
        seg.SetStart(point(*a))
        seg.SetEnd(point(*b))
        seg.SetLayer(pcbnew.Edge_Cuts)
        seg.SetWidth(to_iu(0.05))
        board.Add(seg)

    for text, xy in MARKS:
        silk_text(board, text, xy, 1.2)
    silk_text(board, BOARD_ID[0], BOARD_ID[1], 0.8)

    for net, width, pts in TRACKS:
        for a, b in zip(pts, pts[1:]):
            t = pcbnew.PCB_TRACK(board)
            t.SetStart(point(*a))
            t.SetEnd(point(*b))
            t.SetWidth(to_iu(width))
            t.SetLayer(pcbnew.F_Cu)
            t.SetNet(board.FindNet(net))
            board.Add(t)

    out = KICAD / f"{NAME}.kicad_pcb"
    pcbnew.SaveBoard(str(out), board)
    write_project(KICAD / f"{NAME}.kicad_pro")
    # .kicad_prl は、KiCad を使う人ごとの表示の設定なので残さない。
    (KICAD / f"{NAME}.kicad_prl").unlink(missing_ok=True)
    print(f"wrote {out}")


if __name__ == "__main__":
    main()
