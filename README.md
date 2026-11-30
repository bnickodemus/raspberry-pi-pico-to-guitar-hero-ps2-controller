PS2 Guitar Hero Controller to USB PC Gamepad

Convert a PlayStation 2 (PS2) Guitar Hero controller into a USB HID gamepad using a Raspberry Pi Pico and CircuitPython.

This project reads the guitar's fret buttons, strum bar, Start/Select buttons, and whammy bar, then sends their states to a PC as a standard USB HID gamepad.

The goal is to make the original PS2 Guitar Hero controller usable on a PC without requiring additional controller drivers.

Software Prerequisites
CircuitPython 10.3.1: Installed on the Raspberry Pi Pico.
Python: No separate Python installation is required on the Pico. CircuitPython runs the project code.

Download the appropriate CircuitPython UF2 firmware for your Raspberry Pi Pico from:
https://circuitpython.org/board/raspberry_pi_pico/

Installation:

Disconnect the Pico from USB.
Hold the BOOTSEL button.
Connect the Pico to your computer while holding BOOTSEL.
Release BOOTSEL.
The Pico should appear as a USB storage device named RPI-RP2.
Copy the downloaded UF2 firmware onto the device.
Wait for the Pico to reboot.

After installation, a drive named CIRCUITPY should appear.

2. Copy the Project Files

Copy both Python files to the root of the CIRCUITPY drive:

text
CIRCUITPY/
├── boot.py
└── code.py


Important: boot.py configures the USB HID descriptors. Changes to USB HID configuration require a reboot to take effect.

3. Connect the Guitar Controller

Connect the PS2 guitar controller to the Raspberry Pi Pico according to the GPIO mapping.

4. Connect to Your PC

Connect the Raspberry Pi Pico to your PC using a USB data cable.

The Pico should enumerate as a USB HID gamepad.

Testing - Once connected:

Open Windows Game Controllers by running joy.cpl from the Windows Run dialog.


