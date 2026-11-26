# Macro 12 | Tilted keyboard case
Mechanical kit for the 12-key EasyEDA board and its 18 November 2026 fabrication files. Dimensions are in millimeters. The typing surface tilts **6°**. The front edge is the low end, nearest you; the volume knob and USB-C port are at the rear.

## Open the files
Import **CAD/Macro_12_Wedge.step** into Onshape with **+ → Import** to inspect or modify individual solids. Use the STL files at **100% scale, in millimeters**, in Bambu Studio. Use all enclosure parts from this revision together. Print **Tray.stl** flat on its desk-facing underside; the four foot pockets are recessed and do not need supports inside them. The other enclosure parts are **Plate.stl, Encoder_bezel.stl** and **Volume_knob.stl**. Supply the switches, PCB, encoder, hardware and USB cable.

## Case dimensions

- Maximum footprint of the assembled printed body: **84.01 mm wide × 116.21 mm front to back**.
- With 0.8 mm glue feet fitted, the nominal top of the deck stands **19.63** above the desk at the front and **31.54** at the rear. Keys and knob rise above the deck.
- The twelve switch openings are **14.0 × 14.0** on a **19.05** pitch. The clip surface is **1.50** thick, with its top **5.00** above the PCB.

## Hardware

| Location | Brass insert | Fit in the print |
| --- | --- | --- |
| Case, 4 × M3 × 10 mm ISO 4762 socket-head screws | 4 × ruthex RX-M3x5.7, Ø4.6 outside × 5.7 long | Ø4.0 pilot × 6.8 deep |
| PCB, 4 × M2 × 6 mm pan-head screws | 4 × ruthex RX-M2x4, Ø3.6 outside × 4.0 long | Ø3.2 pilot × 5.2 deep in Ø6.6 posts |
| Encoder | Original EC11 washer and panel nut | The washer seats on the panel/bezel, and the nut threads onto the stationary bushing |

Buy an extra insert of each size for testing. An M2/M3 label specifies the internal screw thread; measure the outside diameter and length before using a different insert. The PCB has Ø2.032 mounting holes: pass **M2 screws**, never inserts or M3 screws, through the board.

Insert dimensions: [ruthex RX series manufacturer datasheet, metric table on page 1](https://www.igo3d.com/mediafiles/Sonstiges/Ruthex/ruthex_Datenblatt_RX-Serie.pdf) · [Waveshare RP2040-Zero STEP under Documents](https://www.waveshare.com/wiki/RP2040-Zero).

## Before the full print

1. Print **Rear_fit_test_and_MX_sample.stl**, **Insert_fit_test.stl**, the shaft fit gauge, and **Encoder_bezel.stl** in the **same filament**, orientation and slicer profile as the finished case. Use four walls around insert posts. With a 0.4 mm nozzle, a 0.15 mm layer height gives ten layers across the 1.50 mm MX clip surface.
2. Try one switch and one of your keycaps. The switch should clip into the plate, and the keycap should return freely after a full press. Check the outer rows at full travel when the actual case is available. Do not rescale the enclosure to compensate for a single hole that prints tight.
3. Test an insert of **each** size in the fit coupon. Insert the smaller end first and heat-set straight along the bore. Stop flush, then let it cool before threading a screw in by hand. The screw should turn without moving the insert. Use the same approach on the empty final parts, with the PCB well away from the tool.
4. Check the real RP2040-Zero and cable before tightening the case. The rear opening follows the **metal socket rim** (8.94 × 3.16, nominal zero extra clearance); direct soldering flat to the underside of the main PCB is assumed. Headers, solder thickness, placement or print shrinkage can shift the fit. The metal rim should sit flush and the cable should click all the way in. Relieve a rubbing printed edge rather than loading the controller with the screws.
5. Fit the encoder with its actual washer and nut. The design is for an EC11 footprint with a reported Ø6.7 threaded bushing, Ø5.9 round ridged shaft and 15 mm from bushing shoulder to shaft tip. **6.50 mm from PCB top to bushing shoulder is assumed.** Check the washer lies flat, the nut engages securely, and the knob can turn and complete its push stroke without hitting the nut, panel or nearest keycap.

## Print the twelve keycaps

The kit includes a blank 1U MX cap **17.8 mm square × 7.55 mm tall**. The female cross starts **0.8 mm inside the skirt**. Its first **2.62 mm** grips the switch stem; relieved space above gives **4.05 mm total socket depth**. The standard cross is 4.22 mm overall with 1.27 mm arms; the looser coupon adds 0.08 mm to each of those dimensions.

- Start with **Print/MX_1U_single_test.stl** at 100%, with the flat rear side on the bed as supplied. Try 0.12 or 0.16 mm layers and a ~3 mm brim; keep support out of the cross socket. Use a real switch, press the cap on straight and check that it stays on while typing. Compare the capped stroke with a bare switch to catch an early hard stop. Check that the cap returns normally and clears its neighbors. Do this before soldering all the switches.
- If the fit is too tight, try **Print/MX_1U_single_looser.stl**. Do not force the standard one onto the switch. If you prefer that fit, print **Print/MX_1U_12_keys_looser.stl** for the full set.
- If the standard fit works, print **Print/MX_1U_12_keys.stl** for the full set. Use the same profile and filament as for the test. The 12-key file has 12 caps in one job; one already printed standard test cap can be kept as a spare. The standalone cap solid is **CAD/MX_1U_keycap.step** and its parametric source is **Source/make_keycaps.py**.

## Assembly

1. Dry-fit the empty enclosure and check the screw/recess alignment. Install all inserts before the PCB, switches or encoder are in the case. Keep insertion tools parallel to their holes; the key surface and the desk surface need not be parallel.
2. Clip the switches into the switch plate **before soldering**. Bring the PCB to the switch pins without bending them, and check all 12 switch housings seat evenly. If the switches have already been soldered, this style of mounting plate usually requires desoldering them for installation.
3. Lower the electronics onto the mounting posts along the direction **perpendicular to the tilted plate**, with the socket rim entering the open rear wall, leaving keycaps and knob off for screwdriver access. Start the PCB screws loosely, check alignment and seat them gently. The board should stay flat; no force should be needed to close a gap.
4. Close the case with the metal USB rim aligned with the opening. Start all case screws by hand before tightening evenly; the screw shoulders should not force the shells or USB connector into position.
5. Fit the EC11 washer first and nut second, then install the knob. Avoid pushing the shaft hard against its end stop. Check the removable knob rotates and clicks freely. Fit the keycaps last; confirm every cap clears the high sides through its full stroke.

## Form the hot-glue feet

Use the four integral, rounded and undercut pockets on the underside as molds for hot glue. Each has a Ø12.0 opening and a maximum depth of 2.2. Leave the hardware access holes clear. Practice on scrap first: some glues adhere poorly to smooth prints, and a hot nozzle can mark or soften the shell.

1. Set **release paper** flat on a rigid, level board (release side up). Cut three or four **removable 0.8 mm shims**. Place the shims under solid areas of the case bottom, outside the foot pockets. Their thickness sets how far the feet project below the hard shell.
2. With the empty tray underside up, fill each pocket and add a small proud bead. Turn the tray over and lower it straight onto the release paper until the case rests on the shims. All four soft pads should touch the paper. Keep the warm glue off the shims and away from the screw heads.
3. Leave the tray still until the adhesive has set throughout (hot glue must cool completely). Lift the tray, peel away the release paper, **remove the shims**, and trim any thin overflow. Check on a flat desk: only the four feet should touch, and alternating pressure on the corners should not rock the case.

## Rebuild the CAD

With Python and CadQuery 2.7 installed, open the **Source** directory and run `python make_knob.py`, then `python make_keycaps.py`, then `python make_case.py`. The last script builds the assembled STEP in **Source/build/kit/CAD/** and exports the enclosure meshes in **Source/build/kit/Print/**. The knob and keycap generators also write their standalone models beside the scripts.
