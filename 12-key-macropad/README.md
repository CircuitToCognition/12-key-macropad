# DIY 12-Key Macropad

A custom USB macropad with 12 mechanical keys, a rotary encoder, a custom PCB, and a rounded, slanted 3D-printed enclosure. Use it as a number pad or a programmable application launcher.

**Design and build: Adam Hammouri · CircuitToCognition**

![CAD preview of the macropad, rear USB opening, and recessed feet](images/case-preview.png)

*CAD preview. Print and fit-test your own hardware before the full assembly.*

## Features

- 12 MX-compatible mechanical switches
- Two separate firmware profiles: number pad and programmable shortcuts
- Rotary volume control
- Custom EasyEDA PCB with a diode matrix
- Rounded enclosure with a 6° typing angle
- Printable case, keycaps, and knob; editable STEP models and CAD generators
- M2 PCB mounts and M3 case screws with heat-set inserts
- Four recessed pockets for hot-glue feet
- Configurable Windows application launching through AutoHotkey v2

## Files and downloads

Use GitHub's **Code → Download ZIP**, or download a published package from **Releases**.

| Folder | Contents |
|---|---|
| [firmware/launcher](firmware/launcher) | Shortcut firmware, ready to copy as `code.py` |
| [firmware/numpad](firmware/numpad) | Number-pad firmware, ready to copy as `code.py` |
| [windows](windows) | AutoHotkey v2 launcher |
| [hardware/pcb/source](hardware/pcb/source) | Original EasyEDA PCB-layout JSON export |
| [hardware/pcb/fabrication](hardware/pcb/fabrication) | Original Gerber and drill ZIP |
| [hardware/mechanical](hardware/mechanical) | CAD, printable models, CAD generators, assembly guide |
| [docs](docs) | Wiring, parts list, setup, and publication notes |

**Available design files:** the PCB layout export and Gerbers dated 18 November 2026. The original schematic source/PDF and a complete native EasyEDA project archive were not supplied. The [wiring guide](docs/WIRING.md) documents the connections used by this PCB and firmware.

## Components

- RP2040-Zero controller, custom PCB, and USB-C data cable
- 12 MX-compatible switches and 12 keycaps
- 12 × 1N4148W SOD-123 diodes
- EC11 rotary encoder with push button, washer, and nut
- Printed case, encoder bezel, and knob
- 4 M2 screws/inserts for PCB mounting and 4 M3 screws/inserts for the case

See the [parts list](docs/BOM.md) and [mechanical assembly guide](hardware/mechanical/START_HERE.md) for exact hardware sizes and fit assumptions. The files target the **Waveshare RP2040-Zero footprint**, not a Pro Micro pinout. Verify alternate modules before substituting them.

## First-time CircuitPython installation

1. Download the stable UF2 for the [Waveshare RP2040-Zero](https://circuitpython.org/board/waveshare_rp2040_zero/).
2. Unplug the controller; hold its **BOOT** button while reconnecting USB.
3. Release BOOT when **RPI-RP2** appears in File Explorer.
4. Drag the UF2 onto RPI-RP2. The controller restarts and should show **CIRCUITPY**.
5. Copy **one** of the firmware profiles below onto CIRCUITPY as `code.py`.

For normal use, connect USB without holding BOOT. Both profiles use built-in CircuitPython modules; no external libraries are required.

## Mode 1 — Number pad

Copy [firmware/numpad/code.py](firmware/numpad/code.py) onto CIRCUITPY, replacing the existing `code.py`.

With USB at the back, rows run from top to bottom:

| Left | Middle | Right |
|---|---|---|
| **7** | **8** | **9** |
| **4** | **5** | **6** |
| **1** | **2** | **3** |
| **Minus (-)** | **0** | **Period (.)** |

- **Turn knob:** volume.
- **Press knob:** comma.
- Enable **Num Lock** on the computer for keypad digits.
- No AutoHotkey software is needed.

The separate comma/period positions are intended for US/German keyboard layouts. Other operating-system layouts can interpret punctuation differently. Set `USE_KEYPAD_DIGITS = False` in this profile to send number-row digits instead of keypad digits; those then work independently of Num Lock.

## Mode 2 — Programmable shortcuts

Copy [firmware/launcher/code.py](firmware/launcher/code.py) onto CIRCUITPY, replacing the existing `code.py`.

Each button sends **Ctrl + Alt + Shift + F1 through F12**, top-left to bottom-right. These are function-key combinations, not plain F1–F12. Other software may already use a combination; adjust its binding if needed.

### Windows launcher

1. Install [AutoHotkey v2](https://www.autohotkey.com/).
2. Keep the extracted project in a permanent writable folder on your PC.
3. Exit older macropad AutoHotkey scripts to avoid duplicate hotkeys.
4. Double-click [windows/macropad_launcher.ahk](windows/macropad_launcher.ahk).
5. Press and release a key to launch its assigned application.

| Left | Middle | Right |
|---|---|---|
| **Chrome** | **Discord** | **Steam** |
| **OBS** | **ChatGPT** | **File Explorer** |
| **YouTube in Chrome** | **Task Manager** | **Unassigned** |
| **Unassigned** | **Unassigned** | **Unassigned** |

- **Turn knob:** volume.
- **Press knob:** mute/unmute.
- Existing application windows are brought forward when found.
- YouTube opens in Chrome, regardless of the default browser.
- ChatGPT uses the installed Windows app if found; otherwise its website opens in Chrome.
- Missing application paths prompt for an executable/shortcut. Manually selected paths are saved in `windows/launcher.ini` on your PC. The applications must already be installed.

**Only `code.py` goes on CIRCUITPY. The `.ahk` script stays on Windows.** Keep the script running for application launching. See the [Windows guide](docs/WINDOWS_SETUP.md) for details.

### Start automatically with Windows

Press **Windows + R**, enter `shell:startup`, and add a shortcut to `windows/macropad_launcher.ahk`. Remove any startup shortcut for the older script. Keep the original script in its permanent folder afterward.

## Switching modes and customization

To switch modes, replace CIRCUITPY's `code.py` with the other profile. The supplied profiles do not switch modes with a button.

Edit `windows/macropad_launcher.ahk` to change the shortcut actions. Save and run it again to load changes. Application-specific shortcuts can also be assigned in applications that accept the emitted key combinations.

## Mechanical assembly

Start with the [mechanical guide](hardware/mechanical/START_HERE.md). Print the fit tests before the complete enclosure or all 12 keycaps. Use the supplied STL files at **100% scale in millimeters**.

The files include the tray, switch plate, encoder bezel, volume knob, standard and looser keycaps, and fit coupons. Import the STEP assembly into Onshape for editing. The Python CAD generators require CadQuery 2.7; the firmware does not.

**Fit assumptions:** the USB opening follows the RP2040-Zero socket rim with zero added CAD clearance and assumes direct underside mounting. The EC11 shaft and bushing dimensions are documented in the mechanical guide; its exact supplier model is unconfirmed. Printed tolerances and insert sizes must be checked against the actual parts.

## Troubleshooting

| Problem | Check |
|---|---|
| Launcher still types numbers | Install the launcher profile as CIRCUITPY's `code.py` |
| Application keys do nothing | Confirm AutoHotkey v2 and the launcher script are running |
| Wrong application/action | Exit older scripts using the same hotkeys |
| App cannot be found | Select its executable; clear an obsolete path from `windows/launcher.ini` |
| Numpad moves the cursor | Enable Num Lock |
| No CIRCUITPY drive | Check the data cable and CircuitPython installation |
| A single key fails | Inspect its switch, diode orientation, solder joints, and traces |
| Volume direction reversed | Change `DIAL_DIRECTION` from `1` to `-1` in `code.py` |

## Status

A physical keyboard has been built. The included firmware and launcher have been checked for their paired key assignments; real Windows application launches and the complete printed mechanical assembly still need verification with the builder's actual hardware. No live compatibility claim is made for every Windows installation or EC11 variant.

## Credits

Design and build: **Adam Hammouri**  
YouTube: **CircuitToCognition**
