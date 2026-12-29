#include "wokwi-api.h"
#include <stdbool.h>
#include <stdlib.h>

static bool read(pin_t *pins, unsigned pin) {
  return pin_read(pins[pin]);
}

static void write(pin_t *pins, unsigned pin, bool value) {
  pin_write(pins[pin], value ? HIGH : LOW);
}

static void update(pin_t *p) {
  const bool enabled = read(p, 16) && !read(p, 8);
  unsigned c = read(p, 7);
  const unsigned a[] = {5, 3, 14, 12}, b[] = {6, 2, 15, 11}, s[] = {4, 1, 13, 10};
  for (unsigned i = 0; i < 4; i++) {
    unsigned total = read(p, a[i]) + read(p, b[i]) + c;
    write(p, s[i], enabled && (total & 1));
    c = total >> 1;
  }
  write(p, 9, enabled && c);
}

static void changed(void *user, pin_t pin, uint32_t value) {
  (void)pin;
  (void)value;
  update(user);
}

void chip_init(void) {
  pin_t *pins = calloc(17, sizeof(*pins));
  if (!pins) return;
  const char *names[] = {"", "P1", "P2", "P3", "P4", "P5", "P6", "P7", "P8", "P9", "P10", "P11", "P12", "P13", "P14", "P15", "P16"};
  const bool output[17] = {[1] = true, [4] = true, [9] = true, [10] = true, [13] = true};
  pin_watch_config_t watch = {.edge = BOTH, .pin_change = changed, .user_data = pins};
  for (unsigned i = 1; i <= 16; i++) {
    pins[i] = pin_init(names[i], output[i] ? OUTPUT_LOW : INPUT);
    if (!output[i]) pin_watch(pins[i], &watch);
  }
  update(pins);
}
