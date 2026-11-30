import time
import board
import digitalio
import usb_hid
from analogio import AnalogIn

# Find the gamepad
gamepad = None

for device in usb_hid.devices:
    if device.usage_page == 0x01 and device.usage == 0x05:
        gamepad = device
        break

if gamepad is None:
    print("Gamepad not found!")
    while True:
        time.sleep(1)

# Guitar buttons
pins = [
    board.GP2,   # 1 Green
    board.GP3,   # 2 Red
    board.GP4,   # 3 Yellow
    board.GP5,   # 4 Blue
    board.GP6,   # 5 Orange
    board.GP7,   # 6 Strum Up
    board.GP8,   # 7 Strum Down
    board.GP9,   # 8 Select
    board.GP10,  # 9 Start
]

buttons = []

for pin in pins:
    button = digitalio.DigitalInOut(pin)
    button.direction = digitalio.Direction.INPUT
    button.pull = digitalio.Pull.UP
    buttons.append(button)

# Whammy bar
whammy = AnalogIn(board.GP26)

# Your measured whammy range
WHAMMY_MIN = 270
WHAMMY_MAX = 46000


def whammy_value():
    value = whammy.value

    # Clamp to our measured range
    value = max(WHAMMY_MIN, min(WHAMMY_MAX, value))

    # Convert 270-46000 to -127 to +127
    result = ((value - WHAMMY_MIN) * 254) // (WHAMMY_MAX - WHAMMY_MIN)
    result -= 127

    return result


while True:
    button_bits = 0

    for i, button in enumerate(buttons):
        if not button.value:
            button_bits |= (1 << i)

    # 16 button bits = 2 bytes
    # 4 axes = 4 bytes
    #
    # X = 0
    # Y = 0
    # Z = whammy
    # Rz = 0

    whammy_axis = whammy_value()

    report = bytes((
        button_bits & 0xFF,
        (button_bits >> 8) & 0xFF,
        0,                  # X
        0,                  # Y
        whammy_axis & 0xFF, # Z / whammy
        0,                  # Rz
    ))

    gamepad.send_report(report, 4)

    time.sleep(0.01)
