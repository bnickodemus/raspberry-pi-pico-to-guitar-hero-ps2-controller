import usb_hid

GAMEPAD_REPORT_DESCRIPTOR = bytes((
    0x05, 0x01,        # Usage Page (Generic Desktop)
    0x09, 0x05,        # Usage (Game Pad)
    0xA1, 0x01,        # Collection (Application)
    0x85, 0x04,        # Report ID 4

    0x05, 0x09,        # Usage Page (Button)
    0x19, 0x01,        # Button 1
    0x29, 0x10,        # Button 16
    0x15, 0x00,
    0x25, 0x01,
    0x75, 0x01,
    0x95, 0x10,        # 16 buttons
    0x81, 0x02,

    0x05, 0x01,        # Generic Desktop
    0x15, 0x81,        # -127
    0x25, 0x7F,        # +127

    0x09, 0x30,        # X
    0x09, 0x31,        # Y
    0x09, 0x32,        # Z
    0x09, 0x35,        # Rz

    0x75, 0x08,
    0x95, 0x04,        # 4 axes
    0x81, 0x02,

    0xC0
))

gamepad = usb_hid.Device(
    report_descriptor=GAMEPAD_REPORT_DESCRIPTOR,
    usage_page=0x01,
    usage=0x05,
    report_ids=(4,),
    in_report_lengths=(6,),
    out_report_lengths=(0,),
)

usb_hid.enable((
    usb_hid.Device.KEYBOARD,
    usb_hid.Device.MOUSE,
    usb_hid.Device.CONSUMER_CONTROL,
    gamepad,
))
