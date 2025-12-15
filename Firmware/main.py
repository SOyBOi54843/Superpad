import board
from kmk.kmk_keyboard import KMKKeyboard
from kmk.keys import KC
from kmk.scanners import DiodeOrientation

keyboard = KMKKeyboard()

# Append the KMK StatusDisplay extension
keyboard.extensions.append(StatusDisplay())

# --- OLED Setup ---

displayio.release_displays()

# Initialize the I2C bus using the correct pins from your schematic:
# board.GP7 for SCL (Pin 6), board.GP6 for SDA (Pin 5)
i2c = busio.I2C(board.GP7, board.GP6)

# Create the SSD1306 display object (0.91" OLED is typically 128x32)
display_bus = displayio.I2CDisplay(i2c, device_address=0x3C)
display = adafruit_displayio_ssd1306.SSD1306(display_bus, width=128, height=32)

# Make the display object available to the KMK StatusDisplay extension
keyboard.display = display

# RP2040 pins used for a 4x3 matrix
# Connect your rows to these 4 pins
keyboard.row_pins = (board.GP26, board.GP27, board.GP28)

# Connect your columns to these 3 pins
keyboard.col_pins = (board.GP3, board.GP4, board.GP2, board.GP1)

keyboard.diode_orientation = DiodeOrientation.COL2ROW # Check your wiring

# A keymap using entirely non-traditional keys (media controls, mouse keys, etc.)
keyboard.keymap = [
    [
        KC.F13,   KC.F14,  KC.F15,
        KC.F16,  KC.F17,   KC.F18,
        KC.F19,  KC.F20,   KC.F21,
        KC.F22,  KC.F23,   KC.F24
    ]
]

# Run the keyboard
if __name__ == '__main__':
    keyboard.go()
