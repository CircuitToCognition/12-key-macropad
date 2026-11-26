# Macro 12 | App launcher shortcut profile | Waveshare RP2040-Zero
# Save as CIRCUITPY/code.py. No external libraries.
import time
import keypad
import microcontroller
import rotaryio
import usb_hid

p = microcontroller.pin
matrix = keypad.KeyMatrix(row_pins=(p.GPIO0, p.GPIO1, p.GPIO2, p.GPIO3),
                          column_pins=(p.GPIO4, p.GPIO5, p.GPIO6),
                          columns_to_anodes=True, interval=0.005, debounce_threshold=2)
dial = rotaryio.IncrementalEncoder(p.GPIO7, p.GPIO8, divisor=4)
click = keypad.Keys((p.GPIO9,), value_when_pressed=False, pull=True,
                    interval=0.005, debounce_threshold=2)
DIAL_DIRECTION = 1  # Change to -1 if clockwise turns volume down.

# Physical order: USB at the back; top row first, left to right.
# Assignments in macropad_launcher.ahk:
# Chrome | Discord | Steam
# OBS | ChatGPT | File Explorer
# YouTube in Chrome | Task Manager | unused
# unused | unused | unused
# Each button sends Ctrl+Alt+Shift plus its F key.
CHORD_MODIFIERS = 0x07  # USB HID: left Ctrl (1) | Shift (2) | Alt (4)
LAYOUT = (
    "F1", "F2", "F3",
    "F4", "F5", "F6",
    "F7", "F8", "F9",
    "F10", "F11", "F12",
)
names = {chr(65+i): 4+i for i in range(26)}
names.update({"F"+str(i): 57+i for i in range(1, 13)})
names.update({"F"+str(i): 104+i-13 for i in range(13, 25)})
names.update({"SPACE": 44, "ENTER": 40, "ESC": 41, "TAB": 43})
mapping = [names[k] for k in LAYOUT]
keyboard = next(d for d in usb_hid.devices if (d.usage_page,d.usage)==(1,6))
media = next(d for d in usb_hid.devices if (d.usage_page,d.usage)==(12,1))
held = set()
def send_keys():
    report = bytearray(8)
    report[0] = CHORD_MODIFIERS if held else 0
    codes = sorted({mapping[i] for i in held})
    for j, code in enumerate(codes[:6]):
        report[2+j] = code
    keyboard.send_report(report)

def media_tap(code):
    media.send_report(bytes((code,0)))
    media.send_report(bytes(2))

previous = dial.position
pending = 0
send_keys()
while True:
    e = matrix.events.get()
    while e is not None:
        row,col = divmod(e.key_number,3)
        key = (3-row)*3+col
        if e.pressed:
            held.add(key)
        else:
            held.discard(key)
        send_keys()
        e = matrix.events.get()
    event = click.events.get()
    if event and event.pressed:
        media_tap(0xE2)
    pos = dial.position
    pending += (pos-previous)*DIAL_DIRECTION
    previous = pos
    if pending:
        media_tap(0xE9 if pending>0 else 0xEA)
        pending += -1 if pending>0 else 1
    time.sleep(0.002)
