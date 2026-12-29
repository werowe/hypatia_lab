"""Generate and validate the four-package Wokwi project."""
import csv
import ctypes
import itertools
import json
import subprocess
import tempfile
from collections import defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parent
# List position is the physical DIP pin number minus one. A dash is an open output.
CHIPS = {
    "74hc86": ("B0 S0 Bp0 B1 S0 Bp1 GND X0 A0 B0 X1 A1 B1 VCC").split(),
    "74hc08": ("A0 B0 D0 A1 B1 D1 GND - GND GND - GND GND VCC").split(),
    "74hc283": ("T1 Bp1 A1 T0 A0 Bp0 S0 GND - - GND GND C2 GND GND VCC").split(),
    "74hc153": ("GND S1 X0 D0 T0 T0 Y0 GND Y1 T1 T1 D1 X1 S0 GND VCC").split(),
}
OUTPUTS = {"74hc283": (1, 4, 9, 10, 13), "74hc153": (7, 9)}
CIRCUITS = {
    "74hc283": """
  unsigned c = read(p, 7);
  const unsigned a[] = {5, 3, 14, 12}, b[] = {6, 2, 15, 11}, s[] = {4, 1, 13, 10};
  for (unsigned i = 0; i < 4; i++) {
    unsigned total = read(p, a[i]) + read(p, b[i]) + c;
    write(p, s[i], enabled && (total & 1));
    c = total >> 1;
  }
  write(p, 9, enabled && c);""",
    "74hc153": """
  unsigned select = read(p, 14) + 2 * read(p, 2);
  write(p, 7, enabled && !read(p, 1) && read(p, 6 - select));
  write(p, 9, enabled && !read(p, 15) && read(p, 10 + select));""",
}
INPUTS = ("A0", "A1", "B0", "B1", "S0", "S1")
LEDS = ("Y0", "Y1", "C2")


def pin_name(pin, count):
    if count == 16:
        return f"P{pin}"
    return {count // 2: "GND", count: "VCC"}.get(pin, f"P{pin}")


def generate_models():
    for name, outputs in OUTPUTS.items():
        pins = [pin_name(pin, 16) for pin in range(1, 17)]
        write_json(f"{name}.chip.json", dict(name=name.upper(), author="Hypatia Academy", pins=pins))
        pin_strings = ", ".join(json.dumps(pin) for pin in ["", *pins])
        (ROOT / f"{name}.chip.c").write_text(f'''#include "wokwi-api.h"
#include <stdbool.h>
#include <stdlib.h>

static bool read(pin_t *pins, unsigned pin) {{
  return pin_read(pins[pin]);
}}

static void write(pin_t *pins, unsigned pin, bool value) {{
  pin_write(pins[pin], value ? HIGH : LOW);
}}

static void update(pin_t *p) {{
  const bool enabled = read(p, 16) && !read(p, 8);{CIRCUITS[name]}
}}

static void changed(void *user, pin_t pin, uint32_t value) {{
  (void)pin;
  (void)value;
  update(user);
}}

void chip_init(void) {{
  pin_t *pins = calloc(17, sizeof(*pins));
  if (!pins) return;
  const char *names[] = {{{pin_strings}}};
  const bool output[17] = {{{", ".join(f"[{pin}] = true" for pin in outputs)}}};
  pin_watch_config_t watch = {{.edge = BOTH, .pin_change = changed, .user_data = pins}};
  for (unsigned i = 1; i <= 16; i++) {{
    pins[i] = pin_init(names[i], output[i] ? OUTPUT_LOW : INPUT);
    if (!output[i]) pin_watch(pins[i], &watch);
  }}
  update(pins);
}}
''')


def write_json(name, data):
    (ROOT / name).write_text(json.dumps(data, indent=2) + "\n")


def diagram():
    parts, connections, rows = [], [], []
    terminals = defaultdict(list)

    def part(kind, id, x, y, attrs=None, **extra):
        parts.append(dict(type=kind, id=id, left=x, top=y, attrs=attrs or {}, **extra))

    def wire(a, b, net):
        color = {"VCC": "red", "GND": "black", "C2": "purple", "S0": "blue", "S1": "blue"}.get(net, "orange")
        connections.append([a, b, color, ["v0"]])
        rows.append((net, a, b, color))

    def strip(port, column, side, net):
        letters = "edc" if side == "t" else "fgh"
        sockets = [f"bb:{column}{side}.{row}" for row in letters]
        wire(port, sockets[0], net)
        terminals[net].append(sockets[1:])

    part("wokwi-breadboard", "bb", 0, 0)
    part("wokwi-vcc", "power", -60, 10)
    part("wokwi-gnd", "ground", -60, 160)
    for i, ((name, nets), column) in enumerate(zip(CHIPS.items(), (3, 17, 31, 47)), 1):
        id = f"U{i}"
        x = round((column - 1) * 9.6 + 12, 1)
        part("chip-" + name, id, x, -165, rotate=270)
        part("wokwi-text", "label_" + id, x, -203, {"text": f"{id} {name.upper()}"})
        count = len(nets)
        for pin, net in enumerate(nets, 1):
            if net == "-":
                continue
            bottom = pin <= count // 2
            offset = pin - 1 if bottom else count - pin
            strip(f"{id}:{pin_name(pin, count)}", column + offset, "b" if bottom else "t", net)

    for i, net in enumerate(INPUTS):
        column = (10, 13, 24, 27, 39, 42)[i]
        x = round((column - 1) * 9.6 + 12, 1)
        part("wokwi-slide-switch", net, x, -40, {"bounce": "0", "value": "1"})
        part("wokwi-text", "label_" + net, x, -63, {"text": net})
        for offset, signal in enumerate(("VCC", net, "GND")):
            # Switch leads use upper strips reserved independently of IC pins.
            strip(f"{net}:{offset+1}", column + offset, "t", signal)

    for i, net in enumerate(LEDS):
        part("wokwi-led", net, 400 + 60 * i, 183, {"color": "yellow" if net == "C2" else "green"})
        part("wokwi-resistor", f"R{i}", 350 + 60 * i, 158, {"value": "1000"})
        part("wokwi-text", "label_" + net, 417 + 60 * i, 182, {"text": net})
        strip(f"R{i}:1", 56 + 2 * i, "b", net)
        wire(f"R{i}:2", f"{net}:A", f"{net}_anode")
        strip(f"{net}:C", 57 + 2 * i, "b", "GND")

    terminals["VCC"].insert(0, ["power:VCC"] * 2)
    terminals["GND"].insert(0, ["ground:GND"] * 2)
    for net, pairs in terminals.items():
        for left, right in zip(pairs, pairs[1:]):
            wire(left[-1], right[0], net)

    with (ROOT / "wiring.csv").open("w", newline="") as file:
        writer = csv.writer(file, lineterminator="\n")
        writer.writerow(("net", "from", "to", "color"))
        writer.writerows(rows)
    return dict(version=1, author="Hypatia Academy", editor="wokwi",
                parts=parts, connections=connections, dependencies={})


def validate(data):
    parent = {}
    holes = set()

    def root(port):
        key = port.split(".")[0] if port.startswith("bb:") else port
        while key in parent:
            key = parent[key]
        return key

    for a, b, *_ in data["connections"]:
        for end in (a, b):
            if end.startswith("bb:"):
                assert end not in holes, end
                holes.add(end)
        left, right = root(a), root(b)
        if left != right:
            parent[left] = right

    anchors = {name: root(f"{name}:2") for name in INPUTS}
    anchors.update(VCC=root("power:VCC"), GND=root("ground:GND"))
    for i, (name, nets) in enumerate(CHIPS.items(), 1):
        for pin, net in enumerate(nets, 1):
            port = f"U{i}:{pin_name(pin, len(nets))}"
            if net != "-":
                assert anchors.setdefault(net, root(port)) == root(port), (port, net)
    assert len(set(anchors.values())) == len(anchors), "shorted signals"
    for name in INPUTS:
        assert root(f"{name}:1") == anchors["VCC"]
        assert root(f"{name}:3") == anchors["GND"]
    for i, name in enumerate(LEDS):
        assert root(f"R{i}:1") == anchors[name]
        assert root(f"{name}:C") == anchors["GND"]
        assert root(f"R{i}:2") == root(f"{name}:A") not in anchors.values()

    with tempfile.TemporaryDirectory() as temp:
        path = Path(temp)
        objects = []
        for name in CHIPS:
            obj = path / (name + ".o")
            subprocess.run(["cc", "-Wall", "-Wextra", "-Werror", "-fPIC", "-c",
                            "-I", str(ROOT / "tests"), "-Dchip_init=init_" + name,
                            str(ROOT / (name + ".chip.c")), "-o", str(obj)], check=True)
            objects.append(str(obj))
        libpath = path / "alu.so"
        subprocess.run(["cc", "-shared", *objects, str(ROOT / "tests/mock_gpio.c"),
                        "-o", str(libpath)], check=True)
        lib = ctypes.CDLL(str(libpath))
        net_ids = {key: i for i, key in enumerate(anchors.values())}
        ids = {net: net_ids[key] for net, key in anchors.items()}
        lib.drive_net(ids["VCC"], 1)
        for i, (name, nets) in enumerate(CHIPS.items(), 1):
            for pin, net in enumerate(nets, 1):
                port = f"U{i}:{pin_name(pin, len(nets))}"
                lib.bind_pin(pin, net_ids.get(root(port), 80 + i * 16 + pin))
            getattr(lib, "init_" + name)()
        with (ROOT / "test_vectors.csv").open("w", newline="") as file:
            writer = csv.writer(file, lineterminator="\n")
            writer.writerow(("A", "B", "selection", "expected Y", "observed Y", "expected C2", "observed C2"))
            for a, b, select in itertools.product(range(4), repeat=3):
                for prefix, value in (("A", a), ("B", b), ("S", select)):
                    for bit in (0, 1):
                        lib.drive_net(ids[f"{prefix}{bit}"], (value >> bit) & 1)
                result = lib.read_net(ids["Y0"]) + 2 * lib.read_net(ids["Y1"])
                carry = lib.read_net(ids["C2"])
                expected = ((a + b) & 3, (a - b) & 3, a & b, a ^ b)[select]
                expected_carry = int(a >= b) if select & 1 else int(a + b >= 4)
                assert (result, carry) == (expected, expected_carry), (a, b, select, result, carry)
                writer.writerow((f"{a:02b}", f"{b:02b}", f"{select:02b}", f"{expected:02b}",
                                 f"{result:02b}", expected_carry, carry))
    print("Breadboard connectivity and 64/64 cases passed using the actual custom-chip C models.")


if __name__ == "__main__":
    generate_models()
    generated = diagram()
    validate(generated)
    write_json("diagram.json", generated)
