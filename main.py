from machine import Pin, PWM
from time import sleep_ms, ticks_ms
import json
from menu import Menu

SETTINGS_FILE="rgb.json"
PRESETS_FILE="presets.json"
GAMMA=2.8
PWM_FREQ=1000
# Encoder pins
ENC_CLK = 0
ENC_DT  = 1
ENC_SW  = 2
# PWM output pins
PIN_RED   = 3
PIN_GREEN = 4
PIN_BLUE  = 5
SAVE_DELAY=5000

# ==================================================
# Utility Functions
# ==================================================

def clamp(v): return max(0,min(255,int(v)))
# ==================================================
# Load / Save Settings
# ==================================================
def load_settings():
    defaults = {
        "red": 128,
        "green": 128,
        "blue": 128,
        "master": 255,
        "gamma": 2.8,
        "freq": 1000
    }
    try:
        with open(SETTINGS_FILE,"r") as f: defaults.update(json.load(f))
    except: pass
    return defaults

def save_settings():

    data = {
        "red": base_rgb[0],
        "green": base_rgb[1],
        "blue": base_rgb[2],
        "master": master,
        "gamma": GAMMA,
        "freq": PWM_FREQ
    }

    try:
        with open(SETTINGS_FILE, "w") as f:
            json.dump(data, f)

        print("Saved:", data)

    except Exception as e:
        print("Save error:", e)

settings=load_settings()
base_rgb = [
    clamp(settings["red"]),
    clamp(settings["green"]),
    clamp(settings["blue"])
]

master = clamp(settings["master"])

# ==================================================
# Gamma Table
# ==================================================

gamma_table=[int(((i/255)**GAMMA)*65535) for i in range(256)]
# ==================================================
# PWM Setup
# ==================================================

pwm_r=PWM(Pin(3),freq=PWM_FREQ)
pwm_g=PWM(Pin(4),freq=PWM_FREQ)
pwm_b=PWM(Pin(5),freq=PWM_FREQ)

def update_pwm():

    r = base_rgb[0] * master // 255
    g = base_rgb[1] * master // 255
    b = base_rgb[2] * master // 255

    pwm_r.duty_u16(gamma_table[r])
    pwm_g.duty_u16(gamma_table[g])
    pwm_b.duty_u16(gamma_table[b])


# ==================================================
# Encoder Setup
# ==================================================

clk = Pin(ENC_CLK, Pin.IN, Pin.PULL_UP)
dt  = Pin(ENC_DT, Pin.IN, Pin.PULL_UP)
sw  = Pin(ENC_SW, Pin.IN, Pin.PULL_UP)

last_clk = clk.value()

# ==================================================
# UI State
# ==================================================

selected = 0
#all_mode = False

channels = [
    "RED",
    "GREEN",
    "BLUE",
    "MASTER"
]

dirty = False
last_change = 0




# ==================================================
# fade in
# ==================================================

def startup_fade(duration_ms=3000,steps=150):
    tr=gamma_table[base_rgb[0]*master//255]
    tg=gamma_table[base_rgb[1]*master//255]
    tb=gamma_table[base_rgb[2]*master//255]
    pwm_r.duty_u16(0); pwm_g.duty_u16(0); pwm_b.duty_u16(0)
    for i in range(steps+1):
        x=i/steps
        fade=x**2.2
        pwm_r.duty_u16(int(tr*fade))
        pwm_g.duty_u16(int(tg*fade))
        pwm_b.duty_u16(int(tb*fade))
        sleep_ms(duration_ms//steps)

# Alternative func fade

# def startup_fade(duration_ms=3000, steps=150):

#     target_r = gamma_table[rgb[0]]
#     target_g = gamma_table[rgb[1]]
#     target_b = gamma_table[rgb[2]]

#     pwm_r.duty_u16(0)
#     pwm_g.duty_u16(0)
#     pwm_b.duty_u16(0)

#     delay = duration_ms // steps

#     for i in range(steps + 1):

#         x = i / steps

#         fade = x ** 2.2

#         pwm_r.duty_u16(int(target_r * fade))
#         pwm_g.duty_u16(int(target_g * fade))
#         pwm_b.duty_u16(int(target_b * fade))

#         sleep_ms(delay)


# TODO display loading
# ? update_pwm = False
startup_fade(duration_ms=3000)
print("Controller started")

# ==================================================
# Startup
# ==================================================


print()
print("RGB Scan Light Controller")
print("-------------------------")
print("RGB =", rgb)
print("Gamma =", GAMMA)
print("PWM =", PWM_FREQ, "Hz")
print("Selected =", channels[selected])
print()

# ==================================================
# Main Loop
# ==================================================

while True:

    # ----------------------------------------------
    # Encoder Rotation
    # ----------------------------------------------

    current_clk = clk.value()

    if current_clk != last_clk and current_clk == 1:

        step = 1 if dt.value() != current_clk else -1

        if all_mode:

            rgb[0] = clamp(rgb[0] + step)
            rgb[1] = clamp(rgb[1] + step)
            rgb[2] = clamp(rgb[2] + step)

            print("ALL:", rgb)

        else:

            rgb[selected] = clamp(
                rgb[selected] + step
            )

            print(
                channels[selected],
                "=",
                rgb[selected],
                "RGB:",
                rgb
            )

        update_pwm()

        dirty = True
        last_change = ticks_ms()

    last_clk = current_clk

    # ----------------------------------------------
    # Button
    # ----------------------------------------------

    if sw.value() == 0:

        press_start = ticks_ms()

        while sw.value() == 0:
            sleep_ms(10)

        press_time = ticks_ms() - press_start

        # Long press

        if press_time > 1000:

            all_mode = not all_mode

            if all_mode:
                print()
                print("*** ALL MODE ***")
            else:
                print()
                print("*** CHANNEL MODE ***")
                print(
                    "Selected:",
                    channels[selected]
                )

        # Short press

        else:

            if not all_mode:

                selected = (
                    selected + 1
                ) % 3

                print()
                print(
                    "Selected:",
                    channels[selected]
                )

    # ----------------------------------------------
    # Delayed Save
    # ----------------------------------------------

    if dirty:

        if ticks_ms() - last_change > SAVE_DELAY:

            save_settings()

            dirty = False

    sleep_ms(1)

# TODO integrate the menu handler

# menu handler

menu = Menu()

print(menu.current_item())

action = menu.short_press()

print(action)

#When button pressed:

if menu.current_item() == "PRESET":

    if step > 0:
        menu.preset_up()
    else:
        menu.preset_down()

    print(
        "Preset:",
        menu.current_preset()
    )

#Long press:

action, value = menu.short_press()

if action == "LOAD_PRESET":

    load_preset(value)