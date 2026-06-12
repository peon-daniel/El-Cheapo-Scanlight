""" class Menu:
    ITEMS=["RED","GREEN","BLUE","MASTER","PRESET"]
    def __init__(self):
        self.selected=0
        self.presets=["AeroColor","Portra","Ektar","Custom1","Custom2"]
        self.preset_selected=0

 """
# menu.py

class Menu:

    def __init__(self):

        self.items = [
            "RED",
            "GREEN",
            "BLUE",
            "MASTER",
            "PRESET",
            "Custom 1",
            "Custom 2"
        ]

        self.selected = 0

        self.presets = [
            "AeroColor",
            "Portra",
            "Ektar",
            "Custom 1",
            "Custom 2"
        ]

        self.preset_selected = 0

    # ------------------------
    # Main Menu
    # ------------------------

    def next_item(self):

        self.selected += 1

        if self.selected >= len(self.items):
            self.selected = 0

    def current_item(self):

        return self.items[self.selected]

    # ------------------------
    # Presets
    # ------------------------

    def preset_up(self):

        self.preset_selected += 1

        if self.preset_selected >= len(self.presets):
            self.preset_selected = 0

    def preset_down(self):

        self.preset_selected -= 1

        if self.preset_selected < 0:
            self.preset_selected = len(self.presets)-1

    def current_preset(self):

        return self.presets[self.preset_selected]

    # ------------------------
    # Actions
    # ------------------------

    def short_press(self):

        item = self.current_item()

        if item == "PRESET":

            return (
                "LOAD_PRESET",
                self.current_preset()
            )

        self.next_item()

        return (
            "SELECT",
            self.current_item()
        )

    def long_press(self):

        item = self.current_item()

        if item == "PRESET":

            return (
                "SAVE_PRESET",
                self.current_preset()
            )

        return (
            "NONE",
            None
        )