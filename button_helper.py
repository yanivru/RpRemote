from machine import Pin
import utime


class Button:
    """Simple debounced button helper for MicroPython."""

    def __init__(self, pin, pull=Pin.PULL_UP, debounce_ms=50):
        self.pin = Pin(pin, Pin.IN, pull)
        self.debounce_ms = debounce_ms
        self.last_time = 0
        self.callback = None
        # self.pin.irq(trigger=Pin.IRQ_FALLING, handler=self._irq)

    def is_pressed(self):
        return self.pin.value() == 0

    # def _irq(self, pin):
    #     now = utime.ticks_ms()
    #     if utime.ticks_diff(now, self.last_time) > self.debounce_ms:
    #         self.last_time = now
    #         if self.callback is not None:
    #             self.callback(pin)

    # def on_press(self, callback):
    #     self.callback = callback
