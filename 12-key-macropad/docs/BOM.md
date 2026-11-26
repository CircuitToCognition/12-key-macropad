# Parts list

The diode and controller names are from the supplied PCB export. The encoder exact model is unconfirmed. Mechanical hardware sizes match the latest CAD edition.

| Quantity | Group | Part | Specification | Notes |
|---|---|---|---|---|
| 1 | PCB | Custom two-layer PCB | 61.214 x 99.695 mm; 1.6 mm assumed by case | Original Gerbers supplied |
| 1 | Controller | Waveshare RP2040-Zero | COMM-SMD_RP2040-ZERO; LCSC C5350143 | As named in PCB export; not Pro Micro compatible by pinout |
| 12 | Diodes | 1N4148W | SOD-123; LCSC C2099 | PCB export: CJ; cathode toward row |
| 12 | Switches | MX-compatible mechanical switches | CHERRY MX footprint | Choose physical switches matching footprint and plate |
| 12 | Keycaps | MX-compatible 1U keycaps | Printed standard and looser sets supplied | Print single fit test before full set |
| 1 | Encoder | EC11 with push button | Reported 5.9 mm round knurled shaft; 6.7 mm bushing; 15 mm shoulder-to-tip | Exact manufacturer model not supplied; check guide |
| 1 | Encoder hardware | Washer and panel nut | Matched to encoder | Use encoder-supplied parts |
| 4 | Case screws | M3 x 10 mm | ISO 4762 socket-head | For latest case edition |
| 4 | Case inserts | ruthex RX-M3x5.7 | 4.6 mm OD x 5.7 mm long | CAD pilot 4.0 mm x 6.8 mm; test actual insert |
| 4 | PCB screws | M2 x 6 mm | Pan head | PCB mounting holes are 2.032 mm |
| 4 | PCB inserts | ruthex RX-M2x4 | 3.6 mm OD x 4.0 mm long | CAD pilot 3.2 mm x 5.2 mm; test actual insert |
| 1 | Printed part | Tray | Tray.stl | Print flat on underside |
| 1 | Printed part | Switch plate | Plate.stl | Follow mechanical guide |
| 1 | Printed part | Encoder bezel | Encoder_bezel.stl | Fit washer and nut |
| 1 | Printed part | Volume knob | Volume_knob.stl | Check Shaft_fit_gauge.stl first |
| 1 | USB cable | USB-C data cable | PC-compatible data cable | Charging-only cable will not program or send keys |
| As needed | Feet | Hot glue | Four underside cups | See glue-foot instructions |

For insert installation, shaft dimensions, mounting and printed fit tests, follow [the mechanical guide](../hardware/mechanical/START_HERE.md). Buy an extra insert of each size for the fit coupon.
