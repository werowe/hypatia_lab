#include "wokwi-api.h"
#include <stdbool.h>
#include <stdint.h>
#include <stdlib.h>

typedef struct {
  pin_t pins[15];
} chip_t;

static const char *names[] = {"", "P1", "P2", "P3", "P4", "P5", "P6", "GND", "P8", "P9", "P10", "P11", "P12", "P13", "VCC"};
static const uint8_t gates[][3] = {{1, 2, 3}, {4, 5, 6}, {9, 10, 8}, {12, 13, 11}};
#define COUNT (sizeof(gates) / sizeof(gates[0]))

static void update(chip_t *chip) {
  const bool powered = pin_read(chip->pins[14]) && !pin_read(chip->pins[7]);
  for (size_t i = 0; i < COUNT; i++) {
    const bool a = pin_read(chip->pins[gates[i][0]]);
    const bool b = gates[i][1] && pin_read(chip->pins[gates[i][1]]);
    const bool value = a ^ b;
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
