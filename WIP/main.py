import machine
import time

# GPIO 8 is the onboard LED pin on the ESP32-C3 SuperMini
led = machine.Pin(8, machine.Pin.OUT)

while True:
    led.value(1)  # Turn LED on
    time.sleep(1)
    led.value(0)  # Turn LED off
    time.sleep(1)