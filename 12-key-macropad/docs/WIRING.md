# Wiring and firmware pin map

This guide is derived from the included PCB-layout JSON and the firmware. It is not an original schematic export. Use **GPIO names**, not physical module pad numbers, when changing code.

| Signal | RP2040 GPIO | Function |
|---|---|---|
| ROW0 | GP0 | Front key row |
| ROW1 | GP1 | Second row from front |
| ROW2 | GP2 | Third row from front |
| ROW3 | GP3 | Back key row, nearest USB |
| COL0 | GP4 | Left column |
| COL1 | GP5 | Middle column |
| COL2 | GP6 | Right column |
| Encoder A | GP7 | Rotary contact, EC11 footprint pad 3 |
| Encoder B | GP8 | Rotary contact, EC11 footprint pad 4 |
| Encoder push | GP9 | Push-switch contact, EC11 footprint pad 1 |
| Ground | GND | EC11 footprint pads 2 and 5 |

Each key is a series path from its column, through the switch, through its own diode, to its row. The diode **cathode/stripe is toward the row**; firmware uses `columns_to_anodes=True`. Keys are scanned as a matrix, so their switch terminals are not separately wired to GND.

The PCB footprint pad numbers are not the same as GPIO numbers: for example module pad 3 is GP2 and module pad 22 is GND. EC11 suppliers can use different pin numbering, so match the actual contact functions to the footprint.

## Physical key reference map

View from the top with USB at the back:

| Left | Middle | Right | Electrical row |
|---|---|---|---|
| K10 | K11 | K12 | ROW3 / GP3 |
| K7 | K8 | K9 | ROW2 / GP2 |
| K4 | K5 | K6 | ROW1 / GP1 |
| K1 | K2 | K3 | ROW0 / GP0 |

## PCB source and fabrication

The original `PCB_PCB_Custome-keyboard_2026-11-18.json` is an EasyEDA PCB-layout export, not a full native project or schematic. Import/open it as EasyEDA PCB source using the editor's supported source-import workflow.

`../hardware/pcb/fabrication/Gerbers.zip` contains the original copper, mask, silkscreen, outline and drill files. The board was designed as a two-layer PCB, with 1.6 mm thickness assumed by the enclosure. Inspect the uploaded fabrication preview before ordering; the files alone do not set manufacturing options.
