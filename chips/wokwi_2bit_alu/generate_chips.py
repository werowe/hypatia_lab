"""Generate self-contained copies for Wokwi's per-chip editor tabs."""
import json
from generate_diagram import CHIPS, INV, QUAD, ROOT, chip_pin

TEMPLATE = '''#include "wokwi-api.h"
#include <stdbool.h>
#include <stdint.h>
#include <stdlib.h>

typedef struct {
  pin_t pins[15];
} chip_t;

static const char *names[] = {NAMES};
static const uint8_t gates[][3] = {GATES};
#define COUNT (sizeof(gates) / sizeof(gates[0]))

static void update(chip_t *chip) {
  const bool powered = pin_read(chip->pins[14]) && !pin_read(chip->pins[7]);
  for (size_t i = 0; i < COUNT; i++) {
    const bool a = pin_read(chip->pins[gates[i][0]]);
    const bool b = gates[i][1] && pin_read(chip->pins[gates[i][1]]);
    const bool value = EXPRESSION;
    const pin_t output = chip->pins[gates[i][2]];
    pin_write(output, powered && value ? HIGH : LOW);
  }
}

static void changed(void *user, pin_t pin, uint32_t value) {
  (void)pin;
  (void)value;
  update(user);
}

void chip_init(void) {
  chip_t *chip = calloc(1, sizeof(chip_t));
  if (!chip) return;
  bool output[15] = {false};
  for (size_t i = 0; i < COUNT; i++) output[gates[i][2]] = true;
  for (size_t p = 1; p <= 14; p++) {
    chip->pins[p] = pin_init(names[p], output[p] ? OUTPUT_LOW : INPUT);
  }
  pin_watch_config_t watch = {.edge = BOTH, .pin_change = changed, .user_data = chip};
  for (size_t p = 1; p <= 14; p++) {
    if (!output[p]) pin_watch(chip->pins[p], &watch);
  }
  update(chip);
}
'''

def main():
    pins = [chip_pin(i) for i in range(1,15)]
    for name, op in CHIPS.items():
        gates = [(a,0,out) for a,out in INV] if op=="!" else QUAD
        code = (TEMPLATE.replace("NAMES",", ".join(json.dumps(p) for p in ["",*pins]))
                .replace("GATES",", ".join("{"+", ".join(map(str,g))+"}" for g in gates))
                .replace("EXPRESSION","!a" if op=="!" else f"a {op} b"))
        if op == "!":
            code=code.replace("    const bool b = gates[i][1] && pin_read(chip->pins[gates[i][1]]);\n","")
        (ROOT/f"{name.lower()}.chip.c").write_text(code)
        (ROOT/f"{name.lower()}.chip.json").write_text(json.dumps(
            dict(name=name,author="Hypatia Academy",pins=pins),indent=2)+"\n")

if __name__=="__main__":
    main()
