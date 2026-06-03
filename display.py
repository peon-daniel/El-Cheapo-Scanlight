# # SSD1306 rendering helper
# def render(oled, sel, r,g,b,m,preset):
#     oled.fill(0)
#     rows=[("R",r),("G",g),("B",b),("M",m)]
#     for i,(n,v) in enumerate(rows):
#         oled.text((">" if i==sel else " ")+f"{n} {v}",0,i*12)
#     oled.text("P "+preset,0,52)
#     oled.show()


# display.py

from ssd1306 import SSD1306_I2C


class Display:

    def __init__(self, oled):

        self.oled = oled

    # -----------------------------------
    # Clear
    # -----------------------------------

    def clear(self):

        self.oled.fill(0)

    # -----------------------------------
    # Startup Screen
    # -----------------------------------

    def startup(self, percent):

        self.oled.fill(0)

        self.oled.text("Starting...", 0, 0)

        width = int(percent * 128)

        self.oled.rect(0, 20, 128, 12, 1)
        self.oled.fill_rect(2, 22, max(0, width - 4), 8, 1)

        self.oled.show()

    # -----------------------------------
    # Main Screen
    # -----------------------------------

    def main_screen(
        self,
        selected,
        red,
        green,
        blue,
        master,
        preset
    ):

        self.oled.fill(0)

        rows = [
            ("R", red),
            ("G", green),
            ("B", blue),
            ("M", master)
        ]

        for i, (label, value) in enumerate(rows):

            y = i * 12

            if selected == i:
                self.oled.text(">", 0, y)
            else:
                self.oled.text(" ", 0, y)

            self.oled.text(label, 8, y)

            self.draw_bar(
                20,
                y + 1,
                72,
                8,
                value
            )

            self.oled.text(
                "{:3d}".format(value),
                96,
                y
            )

        if selected == 4:
            self.oled.text(">", 0, 52)

        self.oled.text(
            "P",
            8,
            52
        )

        self.oled.text(
            preset[:10],
            20,
            52
        )

        self.oled.show()

    # -----------------------------------
    # Preset Browser
    # -----------------------------------

    def preset_screen(
        self,
        preset_name,
        mode="LOAD"
    ):

        self.oled.fill(0)

        self.oled.text(
            mode + " PRESET",
            0,
            0
        )

        self.oled.text(
            "> " + preset_name,
            0,
            24
        )

        self.oled.show()

    # -----------------------------------
    # Saved Message
    # -----------------------------------

    def saved(self):

        self.oled.fill(0)

        self.oled.text(
            "Saved",
            40,
            24
        )

        self.oled.text(
            "[OK]",
            40,
            40
        )

        self.oled.show()

    # -----------------------------------
    # Loaded Message
    # -----------------------------------

    def loaded(self, preset):

        self.oled.fill(0)

        self.oled.text(
            "Loaded",
            32,
            16
        )

        self.oled.text(
            preset,
            0,
            36
        )

        self.oled.show()

    # -----------------------------------
    # Generic Message
    # -----------------------------------

    def message(self, line1, line2=""):

        self.oled.fill(0)

        self.oled.text(
            line1,
            0,
            16
        )

        self.oled.text(
            line2,
            0,
            36
        )

        self.oled.show()

    # -----------------------------------
    # Exposure Timer (future)
    # -----------------------------------

    def exposure(
        self,
        remaining_ms
    ):

        self.oled.fill(0)

        self.oled.text(
            "Exposure",
            0,
            0
        )

        self.oled.text(
            "{:.3f}s".format(
                remaining_ms / 1000
            ),
            0,
            24
        )

        self.oled.show()
    # -----------------------------------
    # Bar Graph
    # -----------------------------------

    def draw_bar(
        self,
        x,
        y,
        width,
        height,
        value
    ):

        filled = int(
            width * value / 255
        )

        self.oled.rect(
            x,
            y,
            width,
            height,
            1
        )

        self.oled.fill_rect(
            x + 1,
            y + 1,
            max(0, filled - 2),
            height - 2,
            1
        )