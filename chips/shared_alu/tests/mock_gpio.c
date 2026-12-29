#include "wokwi-api.h"
#include <assert.h>

typedef struct {
  uint32_t net;
  pin_watch_config_t watch;
} port_t;

static port_t ports[512];
static uint32_t values[512];
static uint32_t bindings[17];
static uint32_t count;

void bind_pin(uint32_t pin, uint32_t net) {
  assert(pin > 0 && pin < 17 && net < 512);
  bindings[pin] = net;
}

pin_t pin_init(const char *name, uint32_t mode) {
  (void)mode;
  uint32_t pin;
  if (name[0] == 'G') pin = 7;
  else if (name[0] == 'V') pin = 14;
  else {
    pin = (uint32_t)(name[1] - '0');
    if (name[2]) pin = 10 * pin + (uint32_t)(name[2] - '0');
  }
  assert(count < 512 && pin > 0 && pin < 17);
  ports[count] = (port_t){.net = bindings[pin]};
  return count++;
}

uint32_t read_net(uint32_t net) { return values[net]; }

void drive_net(uint32_t net, uint32_t value) {
  if (values[net] == value) return;
  values[net] = value;
  for (uint32_t p = 0; p < count; p++) {
    if (ports[p].net == net && ports[p].watch.pin_change)
      ports[p].watch.pin_change(ports[p].watch.user_data, p, value);
  }
}

uint32_t pin_read(pin_t p) { return read_net(ports[p].net); }
void pin_write(pin_t p, uint32_t value) { drive_net(ports[p].net, value); }

bool pin_watch(pin_t p, pin_watch_config_t *watch) {
  ports[p].watch = *watch;
  return true;
}
