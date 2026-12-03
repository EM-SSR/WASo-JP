"""LED の表示灯の回路（成果物 SCH、LED-IND-SCH）。

SKiDL 3.0.0 で回路を書き、KiCad 9 の回路図とネットリストを ../kicad/ に作る。
参照指定は IEC 81346-2 のクラスのコードで付ける（docs/arch.qmd）。
部品の値は、要求仕様（docs/syrs.qmd）の「9.5.19.2 部品の値の求め方」の値である。
型番は、部品表（docs/bom.qmd）の値である。

実行するときは、環境変数 KICAD9_SYMBOL_DIR に KiCad 9 の symbols のディレクトリーを入れる。
KiCad のファイルは UTF-8 で書くので、Python を UTF-8 のモードで動かし直す。
"""
import glob
import logging
import os
import re
import subprocess
import sys
from pathlib import Path

if not sys.flags.utf8_mode:
    sys.exit(subprocess.run([sys.executable, "-X", "utf8", *sys.argv]).returncode)

NAME = "led-indicator"
REV = "B"
DATE = "2026-11-21"
OUT = Path(__file__).resolve().parent.parent / "kicad"

# SKiDL は、読み込んだときの作業ディレクトリーにログを書く。ログを ../kicad/ に書かせて、最後に消す。
OUT.mkdir(exist_ok=True)
os.chdir(OUT)

import skidl  # noqa: E402
from skidl import KICAD9, Net, Part, generate_netlist, generate_schematic, set_default_tool  # noqa: E402

set_default_tool(KICAD9)

# 電源の印（参照指定が # で始まる部品）は基板に載せないので、フットプリントを持たない。
_default_handler = skidl.empty_footprint_handler
skidl.empty_footprint_handler = lambda part: None if part.ref.startswith("#") else _default_handler(part)

vin, gnd, led_a = Net("+5V"), Net("GND"), Net("LED_A")

xd1 = Part("Connector_Generic", "Conn_01x02", ref="XD1", tag="xd1", value="Conn_01x02",
           footprint="Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical")
ra1 = Part("Device", "R", ref="RA1", tag="ra1", value="300Ω",
           footprint="Resistor_SMD:R_0603_1608Metric")
pf1 = Part("Device", "LED", ref="PF1", tag="pf1", value="Green",
           footprint="LED_SMD:LED_0805_2012Metric")

for part, maker, mpn in ((xd1, "Würth Elektronik", "61300211121"),
                         (ra1, "YAGEO", "RC0603FR-07300RL"),
                         (pf1, "Würth Elektronik", "150080VS75000")):
    part.fields["Manufacturer"] = maker
    part.fields["MPN"] = mpn

# XD1 の 1 番のピンが正、2 番のピンが GND（REQ-7）。
vin += xd1[1], ra1[1]
led_a += ra1[2], pf1["A"]
gnd += pf1["K"], xd1[2]

# 電源の印。XD1 のピンは受動のピンなので、印がないと ERC が power_pin_not_driven を出す。
flag_vin = Part("power", "PWR_FLAG", ref="#FLG01", tag="flg01")
flag_gnd = Part("power", "PWR_FLAG", ref="#FLG02", tag="flg02")
vin += flag_vin[1]
gnd += flag_gnd[1]

generate_netlist(file_=f"{NAME}.net")
generate_schematic(filepath=".", title="LED の表示灯の回路図", top_name=NAME)

# 表題欄に、改訂の記号、法的所有者、識別番号を書く（規則 WD-11）。SKiDL はこの 3 個を空で書く。
sch = Path(f"{NAME}.kicad_sch")
text = sch.read_text(encoding="utf-8")
text = re.sub(r'\(date "[^"]*"\)', f'(date "{DATE}")\n    (rev "{REV}")', text, count=1)
text = text.replace('(company "")', '(company "WASo-JP")', 1)
text = re.sub(r'\(comment 1 "[^"]*"\)', '(comment 1 "LED-IND-SCH")', text, count=1)
# 電源の印（PWR_FLAG）は基板に載せないので、部品表の書き出し（kicad-cli sch export bom）から除く。
text, n_flags = re.subn(r'(\(lib_id "power:PWR_FLAG"\)\n(?:[ ]+\([^\n]*\n){0,4}?[ ]+)\(in_bom yes\)',
                        r'\1(in_bom no)', text)
assert n_flags == 2, n_flags
sch.write_text(text, encoding="utf-8", newline="\n")

# SKiDL が書くログとライブラリーの写し（skidl_REPL.*、led_indicator.*、led_indicator_sklib.py）は残さない。
# ログのファイルは開いたままなので、先に logging の出力先を閉じる。
logging.shutdown()
for leftover in glob.glob("skidl_REPL.*") + glob.glob("led_indicator*"):
    os.remove(leftover)
