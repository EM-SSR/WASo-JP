from skidl import (
                 KICAD9,
                 Net,
                 Part,
                 generate_netlist,
                 generate_schematic,
                 set_default_tool,
)

set_default_tool(KICAD9)
vcc, gnd = Net("VCC"), Net("GND")
resistor = Part("Device", "R", ref="RA1", value="330", footprint="Resistor_SMD:R_0603_1608Metric")
led = Part("Device", "LED", ref="PG1", value="LED", footprint="LED_SMD:LED_0603_1608Metric")
connector = Part("Connector_Generic", "Conn_01x02", ref="XD1",
                 footprint="Connector_PinHeader_2.54mm:PinHeader_1x02_P2.54mm_Vertical")
vcc += connector[1], resistor[1]
resistor[2] & led["A"]
led["K"] += gnd
gnd += connector[2]
generate_netlist(file_="led.net")
generate_schematic(filepath=".", title="led", top_name="led")
