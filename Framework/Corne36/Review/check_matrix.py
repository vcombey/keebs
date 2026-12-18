"""Check the KiCad XML netlist against the OKM bridges and the QMK sources."""
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

if not __debug__:
    raise SystemExit("Run without -O to enable assertions")

firmware = Path(__file__).resolve().parents[1] / "Firmware"
kb = json.loads((firmware / "keyboard.json").read_text())
keymap = json.loads((firmware / "keymaps/default/keymap.json").read_text())
layout = kb["layouts"][keymap["layout"]]["layout"]
leds = kb["led_matrix"]["layout"]
channels = re.findall(r"\{0, (SW\d+_CS\d+)\}", (firmware / "corne36.c").read_text())
pins = {}
drivers = {}
for net in ET.parse(sys.argv[1]).findall("./nets/net"):
    name = net.attrib["name"]
    for node in net.findall("node"):
        ref = node.attrib["ref"]
        pins[ref, int(node.attrib["pin"])] = name
        if ref in ("U1", "U3"):
            drivers[ref, name] = node.get("pinfunction", "").split("_")[0]

# The OKM carries these contacts across its body. The diode and LED are
# directional devices, so never merge a row with a column.
parents = {n: n for n in pins.values()}


def root(n):
    while parents[n] != n:
        n = parents[n]
    return n


expected = {
    f"SW_R{row}C{col}"
    for row in (1, 2, 3, 5)
    for col in ((4, 5, 6, 8, 9, 10) if row == 5 else (2, 3, 4, 5, 6, 8, 9, 10, 11, 12))
}
assert {r for r, k in pins if r.startswith("SW_R")} == expected
assert {key["label"] for key in layout} == expected
assert len(layout) == len(leds) == len(set(channels)) == len(channels) == 36
assert len(keymap["layers"]) == 4
assert all(len(layer) == 36 for layer in keymap["layers"])
assert kb["diode_direction"] == "ROW2COL"
assert kb["bootmagic"]["matrix"] == layout[0]["matrix"] == [0, 1]
for r in expected:
    for a, b in [(1, 9), (3, 4), (5, 6), (7, 8), (2, 10)]:
        parents[root(pins[r, b])] = root(pins[r, a])

config = (firmware / "config.h").read_text()
for macro, pin in [("I2C1_SDA_PIN", 41), ("I2C1_SCL_PIN", 42), ("IS31FL3733_SDB_PIN", 46)]:
    function = drivers["U1", pins["U3", pin]].split("/")[0]
    assert re.search(rf"^#define {macro} {function.replace('GPIO', 'GP')}$", config, re.M)
assert pins["U1", 2] == pins["J2", 6] == "/~{SLEEP}"
assert "gpio_read_pin(GP0)" in (firmware / "power.inc").read_text()

signals = set()
for key, led, channel in zip(layout, leds, channels):
    ref = key["label"]
    row, col = map(int, re.findall(r"\d+", ref))
    assert key["matrix"] == led["matrix"] == [row - 1, col - 1]
    for axis, idx, bank in [("ROW", row, "rows"), ("COL", col, "cols")]:
        pin = drivers["U1", f"/{axis}{idx}"].replace("GPIO", "GP")
        assert kb["matrix_pins"][bank][idx - 1] == pin, ref
    sw = drivers["U3", f"/LED_ROW{row}"]
    cs = drivers["U3", f"/LED_COL{col}"]
    assert channel == f"{sw}_{cs}", ref
    for pair, name in [
        ((1, 9), f"/COL{col}"), ((3, 4), f"/ROW{row}"),
        ((5, 6), f"/LED_COL{col}"), ((7, 8), f"/LED_ROW{row}"),
        ((2, 10), "GND"),
    ]:
        assert all(root(pins[ref, pin]) == root(name) for pin in pair), (ref, name)
        signals.add(root(name))
assert len(signals) == 29
for row in (1, 2, 3):
    assert pins[f"SW_R{row}C2", 3] == f"/ROW{row}"
    assert pins[f"SW_R{row}C2", 8] == f"/LED_ROW{row}"
print("36 keys, 360 contacts, 29 independent nets, 36 GPIO pairs and LED channels verified.")
