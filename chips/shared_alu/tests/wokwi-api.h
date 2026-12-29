#ifndef TEST_WOKWI_API_H
#define TEST_WOKWI_API_H
#include <stdbool.h>
#include <stdint.h>
typedef uint32_t pin_t;
enum { INPUT, OUTPUT_LOW, BOTH, LOW = 0, HIGH = 1 };
typedef struct {
  uint32_t edge;
  void (*pin_change)(void *, pin_t, uint32_t);
  void *user_data;
} pin_watch_config_t;
pin_t pin_init(const char *, uint32_t);
uint32_t pin_read(pin_t);
void pin_write(pin_t, uint32_t);
bool pin_watch(pin_t, pin_watch_config_t *);
#endif
