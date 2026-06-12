from machine import Pin

class Encoder:

    def __init__(self, pin_a, pin_b, pin_sw):
        self.a = Pin(pin_a, Pin.IN, Pin.PULL_UP)
        self.b = Pin(pin_b, Pin.IN, Pin.PULL_UP)
        self.sw = Pin(pin_sw, Pin.IN, Pin.PULL_UP)
        self.button_pressed = False
        self.position = 0
        self.delta = 0

        self.a.irq(
            trigger=Pin.IRQ_RISING | Pin.IRQ_FALLING,
            handler=self._irq
        )

        # self.b.irq(
        #     trigger=Pin.IRQ_RISING | Pin.IRQ_FALLING,
        #     handler=self._irq
        # )

        self.sw.irq(
            trigger=Pin.IRQ_FALLING,
            handler=self._button_irq
        )

    def _irq(self, pin):
        if self.a.value() == self.b.value():
            self.position += 1
            self.delta += 1
        else:
            self.position -= 1
            self.delta -= 1

    def _button_irq(self, pin):
        self.button_pressed = True

    def read(self):
        d = self.delta
        self.delta = 0
        p = self.button_pressed
        self.button_pressed = False


        return d, p

