# X80 aircraft · B13 electronics and M2 frame

[Project home](../README.md) · [Bill of materials](B13/B13-BOM.csv) · [Wiring](M2/SH-接线图.png) · [Original build notes in Chinese](M2/先读我.md)

The B13 PCB carries the motors, electronics and battery tray. M2 changes the printed parts while keeping the board outline, eight 3.10 mm mounting holes and original pin assignments. Fit checks use a 0.8 mm board. Check the finished board thickness before pressing the clips into place.

<details>
<summary>View the exploded assembly</summary>

<img src="M2/exploded.png" alt="Exploded assembly showing the four motors, guards, clips, flight board, battery tray and underside sensor" width="680">

</details>

## 1. Review the board

Open the [editable JLCEDA project](B13/MicroFC-X80-B13.epro2), [schematic PDF](B13/B13-原理图.pdf) and [pin audit](B13/B13-215脚核对.csv). The trial Gerber export includes the original via-in-pad design. Confirm the fabrication and soldering process for the 11 vias at U1 before ordering.

| Connection | Pin order on the PCB | Purpose |
|---|---|---|
| J1–J4 | 1 VBAT, 2 switched motor return | One brushed motor per arm |
| J5 | 1 CELL_P, 2 GND | Hand-soldered aircraft battery lead. Disconnect the pack to charge it externally. |
| J6 | 1 VBAT, 2 GND, 3 FC_TX, 4 FC_RX | Receiver connection. Check receiver supply range, serial levels and inversion before using SBUS. |
| J7 | 1 V3P0, 2 SWDIO, 3 SWCLK, 4 NRST, 5 GND | Prewired debug lead. Pin 1 senses the target voltage. |
| J8 | 1 GND, 2 CELL_P, 3 GND | Underside contact pads. Insulate them because the center contact remains connected to the pack with the switch off. |
| J9 | 1 POS_RX, 2 VBAT | One-way optical-flow UART input. Take ground from J6.2. |

The aircraft uses soldered pigtails. The mechanical model shows the plug ends after assembly. For the three-pin flow harness, route **J9.2 → pin 1, J6.2 → pin 2, J9.1 → pin 3**. Pin 3 receives the module's TX signal. VBAT follows the switched 1S supply and can reach 4.2 V. Verify both the power input and UART output of the chosen module.

## 2. Choose the print sequence

Use PETG, a 0.4 mm nozzle, 0.16 mm layers, a 0.20 mm first layer, Arachne walls, three wall loops and 15% infill. The test slice used normal automatic supports from the bed only, a 25° threshold and no brim. Import these geometry-only 3MFs as individual objects at 100% scale. Preserve the orientation and select your local printer and filament profiles.

| Plate | Parts | Estimated filament including supports | Time |
|---|---:|---:|---:|
| [First fit](M2/A1-FirstFit.3mf) | 4 | 1.36 g | 26 min 31 s |
| [One arm, tray and optical-flow bracket](M2/A1-M2-OneArm.3mf) | 7 | 6.91 g | 52 min 14 s |
| [Three remaining arms](M2/A1-M2-ThreeArms.3mf) | 15 | 10.69 g | 1 h 11 min 22 s |
| [Whole frame](M2/A1-M2.3mf) | 22 | 17.42 g | 1 h 42 min 53 s |

Start with the fit gauges. Then print one arm followed by three arms, **or** print the whole frame. The fit gauges cover the clamp and short clip only. Test the wire channel, long clip and twist lock on a full arm. See the [individual STL files](M2/STL) and [rebuild script](M2/结构源文件/build.py).

## 3. Assemble without propellers

1. **Fit the motors.** The default 8.1 mm clamp assumes an 8.5 mm can. Try the 8.4 mm opening if tight or 7.8 mm if loose. Avoid scaling the complete mount because that changes hole alignment. Feed the leads through first and press on the motor body.
2. **Route the wires.** Each modeled lead follows about 31.6 mm of free path. Start with at least 40 mm for fitting. Route both wires through the 2.64 mm recess, split them around the frame and secure them before soldering. Check for pinching and rubbing.
3. **Fit the tray.** Thread the two battery straps and the separate five-pin keeper through their slots first. Move the debug plug out of the way, lower the tray, then insert short clips through the outer holes and long clips through the inner holes from below. Verify that the hooks spring open.
4. **Stow the debug plug.** Strap it to the left tab only after the tray is locked. Release it before mating a debugger. The keeper is a storage point. The board and guard limit access to a plug left in that position.
5. **Check the underside.** The flow bracket assumes a 16 × 16 × 1 mm module. Use two strips of 2 × 14 × 0.3 mm insulating tape at each interface for a trial fit. The purple 12 × 18 × 4 mm receiver block reserves space only. Confirm the real receiver, antenna, retention, lens clearance and cable routing.
6. **Lock the guards.** Align the slots with the tabs, lower each ring and turn it clockwise by about 40° when viewed from above. Insert a short retaining clip from below. The ring needs this clip to stay locked.
7. **Check pack removal.** Use a 42 × 20 × 8 mm dummy pack first. The modeled tray has 0.39 mm per side and 0.54 mm per end. Release the plug and both straps, then lift vertically. Verify the real pack including seams, protection board and cable exit.

## 4. Interpret the checks

The [fit report](M2/检查/配合.json) records the intended clamp interference and the illustrated wire entries into the battery. It also records a deliberately misaligned guard as a collision control. The simulated 55 mm propeller has about 2.99 mm radial clearance. With a larger 57 × 5 mm swept envelope, the closest retaining pin is only 0.80 mm away at the assumed blade height.

Measure actual hub height, shaft runout, guard flex and clip retention before powered testing. Confirm the motor leads clear the ground under load. The model estimates 1.71 mm under the leads and 2.25 mm under the lens on a flat surface. No drop, fatigue, propulsion or flight tests have been performed.
