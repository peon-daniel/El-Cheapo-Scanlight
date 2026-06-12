from machine import Pin, I2C
import ssd1306
from fakeencoder import FakeEncoder
import time
from menu import Menu

i2c = I2C(0, sda=Pin(5), scl=Pin(6), freq=400000)

display = ssd1306.SSD1306_I2C(72, 40, i2c)

display.fill(0)
display.text("Hello", 0, 0)
display.show()

encoder = FakeEncoder()
menu = Menu()
ITEM_HEIGHT = 10
visible_rows = display.height // ITEM_HEIGHT

top = 0
#items = menu.items
#selected = {menu.selected}

#     "Scan",
#     "Settings",
#     "About",
#     "bli"
# ]
# 
# selected = 0

def print_menu():
    print("\n" * 2)

    for i, item in enumerate(menu.items):
        print(">" if i == menu.selected else " ", item)

def redraw_menu():
    display.fill(0)
    for row in range(visible_rows):
        idx = top + row

        if idx >= len(menu.items):
            break

        prefix = ">" if idx == menu.selected else " "

        display.text(prefix + menu.items[idx], 0, row * ITEM_HEIGHT)
        
#     for i, item in enumerate(menu.items):
#         prefix = ">" if i == menu.selected else " "
#         display.text(prefix + item, 0, i * 8)

    display.show()

#redraw()

while True:
    delta, pushed = encoder.read()

    if delta != 0 :
        menu.selected = max(0, min(len(menu.items)-1, menu.selected + delta))
        if menu.selected < top:
            top = menu.selected

        if menu.selected >= top + visible_rows:
            top = menu.selected - visible_rows + 1
            
    if pushed:
        print("Selected:", menu.items[menu.selected])
        
    print_menu()
        
#     sw = encoder.read_button()
#     if sw:
        
    time.sleep(0.2)
    
    redraw_menu()