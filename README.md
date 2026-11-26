# DIY 12-Key Macropad

A custom USB macropad with 12 mechanical keys, a rotary encoder, a custom PCB, and a 3D-printed enclosure.

Use it as a compact number pad or as a programmable shortcut pad for launching applications and controlling software.

Designed and built by Adam Hammouri for CircuitToCognition.

## Features

- 12 MX-compatible mechanical switches
- Two firmware profiles: number pad and programmable shortcuts
- Rotary knob for volume control
- Custom PCB designed in EasyEDA
- Rounded enclosure with a slanted typing surface
- 3D-printed case, keycaps, and knob
- M2 and M3 heat-set inserts for assembly
- Recessed pockets for hot-glue feet
- Configurable Windows application launcher using AutoHotkey v2

## Downloads

Download the project files from the repository or the Releases section.

Project files include:

- CircuitPython firmware profile
- EasyEDA PCB source
- Schematic and Gerber files
- Printable STL models
- Editable STEP models

## Components

- 1 × RP2040-Zero controller
- 1 × custom PCB
- 12 × MX-compatible mechanical switches
- 12 × keycaps
- 12 × switch diodes
- 1 × EC11 rotary encoder with push button
- Encoder washer and nut
- 3D-printed enclosure and knob
- M2 and M3 screws with matching heat-set inserts
- USB-C data cable

Check footprints, dimensions, and mounting arrangements before substituting components. An M2 or M3 insert's outside dimensions depend on its manufacturer.

## Two Operating Modes

The supplied firmware profiles operate separately. Choose a profile by copying its firmware onto CIRCUITPY as `code.py`.

### 1. Number Pad Mode

A compact number pad for calculations and entering values.

With USB at the back:

| Left | Middle | Right |
|---|---|---|
| 7 | 8 | 9 |
| 4 | 5 | 6 |
| 1 | 2 | 3 |
| Minus (-) | 0 | Period (.) |

**Knob controls:**

- Turn: adjust volume
- Press: type a comma

Enable Num Lock on the computer when using keypad digits.

**Installation:**

1. Download `code_numpad.py`.
2. Rename it to `code.py`.
3. Copy it directly onto CIRCUITPY.
4. Replace the existing file.
5. Test the keys in a text editor.

This mode does not require AutoHotkey.

### 2. Programmable Shortcut Mode

Each button sends Ctrl + Alt + Shift plus a function key, from F1 through F12.

These combinations can be assigned to application shortcuts or handled by AutoHotkey to launch programs, websites, folders, and files.

#### Included Windows Launcher Layout

With USB at the back:

| Left | Middle | Right |
|---|---|---|
| Chrome | Discord | Steam |
| OBS | ChatGPT | File Explorer |
| YouTube in Chrome | Task Manager | Unassigned |
| Unassigned | Unassigned | Unassigned |

- Chrome, Discord, Steam, and OBS are opened or brought forward when found.
- YouTube opens in Chrome.
- ChatGPT opens the desktop app if found, otherwise the website.
- Four buttons are available for additional assignments.

**Knob controls:**

- Turn: adjust volume
- Press: toggle mute

#### Installation

1. Extract `Macropad_App_Launcher.zip` into a permanent folder on your PC.
2. Copy its `code.py` onto CIRCUITPY, replacing the existing firmware.
3. Install AutoHotkey v2 from https://www.autohotkey.com/.
4. Exit any older macropad AutoHotkey scripts.
5. Run `macropad_launcher.ahk`.
6. Press and release a button to launch its application.

The script checks common installation locations. If an application is not found, select its executable or Windows shortcut when prompted.

The applications must already be installed.

**Only `code.py` goes onto CIRCUITPY. The AutoHotkey script stays on the Windows PC.**

## Installing CircuitPython

The supplied firmware uses the RP2040-Zero wiring.

1. Download the stable CircuitPython UF2 for the Waveshare RP2040-Zero:
   https://circuitpython.org/board/waveshare_rp2040_zero/
2. Unplug the macropad.
3. Hold the controller's BOOT button while reconnecting USB.
4. Release BOOT when the RPI-RP2 drive appears.
5. Copy the UF2 onto RPI-RP2.
6. After the controller restarts, open CIRCUITPY.
7. Copy your chosen firmware onto it as `code.py`.

For normal use, plug the macropad in without holding BOOT.

Different controller boards may require a different CircuitPython build and GPIO assignments.

## Start the Windows Launcher Automatically

1. Press Windows + R.
2. Enter `shell:startup`.
3. Add a shortcut to `macropad_launcher.ahk`.
4. Remove any startup shortcut for an older macropad script.

The launcher runs when you sign in to Windows. Keep the original script in its permanent folder.

## Customization

### Number Pad

Edit the layout and settings in `code_numpad.py`, then save the updated file onto CIRCUITPY as `code.py`.

### Application Launcher

Edit `macropad_launcher.ahk` to change application assignments.

The buttons correspond to Ctrl + Alt + Shift + F1–F12, in physical order from the top-left button to the bottom-right button.

After editing the script, save it and run it again to load the changes.

## Troubleshooting

### The keypad still types numbers

Replace the number pad firmware with the launcher version of `code.py`.

### Application buttons do nothing

- Confirm AutoHotkey v2 is installed.
- Confirm `macropad_launcher.ahk` is running.
- Check that the matching launcher firmware is installed on the keypad.
- Exit older scripts using the same shortcuts.

### An application cannot be found

Select its executable when prompted. Manually selected paths are saved in `launcher.ini` beside the script.

### No CIRCUITPY drive appears

Check the USB data cable and CircuitPython installation. RPI-RP2 is the bootloader drive; CIRCUITPY is where `code.py` belongs.

### A button does not register

Check its switch solder joints, diode orientation, and diode connections.

### Volume turns the wrong way

Change `DIAL_DIRECTION` from `1` to `-1` in `code.py`.

## Mechanical Build Notes

- Test switch, keycap, insert, encoder, and USB-port fit before printing the full enclosure.
- Actual fit depends on the components, filament, and printer settings.
- Install heat-set inserts before fitting the electronics.
- Check that every key completes its full travel and returns freely.
- Keep hot glue clear of screw access holes when forming the feet.

## Credits

Design and build: Adam Hammouri  
YouTube: CircuitToCognition
