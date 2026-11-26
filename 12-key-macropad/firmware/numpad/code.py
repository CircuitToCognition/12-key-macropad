# Macro 12 | Number pad | Waveshare RP2040-Zero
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

# USB at the back; rows run top to bottom, left to right:
# 7 8 9
# 4 5 6
# 1 2 3
# - 0 .
# Press the knob for comma. Turning the knob still controls volume.
# Enable Num Lock on the computer to type keypad digits.
# Set False to use number-row digits instead (US/German layouts, Num Lock independent).
USE_KEYPAD_DIGITS = True
LAYOUT = ("7", "8", "9", "4", "5", "6", "1", "2", "3", "-", "0", ".")
if USE_KEYPAD_DIGITS:
    names = {str(i): 0x58+i for i in range(1, 10)}
    names["0"] = 0x62
else:
    names = {str(i): 0x1D+i for i in range(1, 10)}
    names["0"] = 0x27
# Keypad minus, but separate ordinary punctuation positions for "." and ",".
# Using the keypad decimal key here would depend on the OS decimal separator.
names.update({"-": 0x56, ".": 0x37, ",": 0x36})
mapping = [names[k] for k in LAYOUT] + [names[","]]
keyboard = next(d for d in usb_hid.devices if (d.usage_page,d.usage)==(1,6))
media = next(d for d in usb_hid.devices if (d.usage_page,d.usage)==(12,1))
held = set()
def send_keys():
    report = bytearray(8)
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
    while event is not None:
        if event.pressed:
            held.add(12)
        else:
            held.discard(12)
        send_keys()
        event = click.events.get()
    pos = dial.position
    pending += (pos-previous)*DIAL_DIRECTION
    previous = pos
    if pending:
        media_tap(0xE9 if pending>0 else 0xEA)
        pending += -1 if pending>0 else 1
    time.sleep(0.002)
