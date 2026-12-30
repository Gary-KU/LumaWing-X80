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

Keep the battery disconnected and propellers off during assembly. Step 7 shows reserved space for the receiver. The actual mounting method still needs to be designed and tested.

These CAD views show the proposed assembly sequence. Some parts are hidden, moved apart or highlighted to show the fit. Orange arrows indicate motion. Select an image to see the full-size drawing.

[01 Gauges](#step-01) · [02 Wiring](#step-02) · [03 Motors](#step-03) · [04 Clips](#step-04) · [05 SWD](#step-05) · [06 Flow](#step-06) · [07 Receiver](#step-07) · [08 Guards](#step-08) · [09 Battery](#step-09) · [10 Checks](#step-10)

<a name="step-01"></a>

### 01 · Test the fit before printing four arms

[![A motor beside the clamp gauge, and the three pieces for testing a short clip.](assembly/a01.png)](assembly/a01.png)

Disconnect the battery and leave the propellers off. Measure the board thickness, hole diameter and spacing, motor can and wire exit. Print the [four fit samples](M2/A1-FirstFit.3mf) and test the short clip with the sample post and plate. The 8.1 mm opening assumes an 8.5 mm can. Try the 8.4 mm gauge if tight or 7.8 mm if loose. Stop if the arms crack, turn white or let the motor spin. Use the matching mount file at 100% scale. Test one complete arm before printing the others.

<a name="step-02"></a>

### 02 · Prepare the board and leads

[![B13 from above with the debug, receiver, flow and battery pads identified. The separate underside view shows the live contacts.](assembly/a02.png)](assembly/a02.png)

Populate and inspect the board first. Use the [pad audit](B13/B13-215脚核对.csv) and [harness drawing](M2/SH-接线图.png) to prewire the battery lead, SWD, receiver and flow connections. Leave about 40 mm per SWD lead and 30 mm per flow lead for trial routing. Insulate the shared J6.2 ground splice. J5 takes a soldered lead. **Cover all three J8 contacts** before fitting the pack. The center pad stays live when the switch is off.

<a name="step-03"></a>

### 03 · Feed the leads and seat each motor

[![An 8520 can above a split mount and the underside route of its two wires along one arm.](assembly/a03.png)](assembly/a03.png)

Feed both wires through the bottom of the mount before seating the motor. Push on the can, keeping force off the shaft. Route the pair through the 2.64 mm recess, split them around the beam and bring them to the top of the PCB. Start with at least 40 mm of lead for the nominal 31.6 mm path. Position the mount before soldering J1–J4. Check polarity and strain relief. Keep both wires clear of the clips, rotating parts and ground.

<a name="step-04"></a>

### 04 · Stack the tray, board and motor mounts

[![Exploded stack above one arm and the two clip positions with the long clip nearest the center.](assembly/a04.png)](assembly/a04.png)

Thread both 4 × 0.5 mm battery straps and a separate 1.5 × 0.3 mm debug keeper through the tray first. Hold the SWD plug outside the tray path. Place the four mounts underneath the PCB and lower the tray from above. Insert the clips from below. Use a short clip at each outer hole and a long clip at each inner hole. Check that every hook opens fully, then tug gently. Save the four other short clips for the guards.

<a name="step-05"></a>

### 05 · Secure the five-pin debug lead

[![SWD cable route from J7 around the tray and a close-up of the removable keeper.](assembly/a05.png)](assembly/a05.png)

Once the tray is locked, place the five-pin plug on the left tab. Fasten the independent keeper around the plug body and leave the contacts and wires free. To debug, disconnect power, remove the propellers and release the keeper before mating the cable. J7.1 is a 3.0 V target reference. Do not feed 5 V into it. Re-secure the lead after unplugging the debugger.

<a name="step-06"></a>

### 06 · Fit the optical-flow bracket

[![Exploded underside stack with a sensor below the orange bracket and a bottom view of the lens and trial harness.](assembly/a06.png)](assembly/a06.png)

Center the bracket under the board with the lens facing the ground. Trial-fit two 2 × 14 × 0.3 mm insulating strips, 14 mm apart center-to-center, at each interface. Route the three-pin lead around the nose. The adapter and 16 × 16 × 1 mm module are examples. Check connector orientation, bottom components, lens protrusion and unobstructed field of view against the real module. Verify the supply and signal levels before connection.

<a name="step-07"></a>

### 07 · Check the receiver envelope

[![Purple receiver placeholder under the right edge of B13. A side view shows the unsupported outer edge.](assembly/a07.png)](assembly/a07.png)

The purple block reserves **12 × 18 × 4 mm** on the right underside. The two small pads are simulated supports. The 7.35 mm overhang needs a retention solution designed for the actual receiver. Check the antenna, solder joints, cable exits, center of gravity, switch access and barometer opening. Keep everything outside all four propeller disks. Confirm J6 power, logic levels and protocol before connecting. **Independent retention is unresolved. Do not rely on the illustrated pads for flight.**

<a name="step-08"></a>

### 08 · Twist and pin each guard

[![Clockwise lock direction viewed from above, and a separate view of the short pin entering from below.](assembly/a08.png)](assembly/a08.png)

Align the slots with the two tabs, lower the ring and turn it about 40° clockwise as seen from above. Push a short retaining pin upward from below using a narrow tool. Check engagement on each arm. The modeled insertion path clears the PCB edge by only about 0.59 mm. To remove a guard, disconnect power, remove the propeller, release the pin, reverse the turn and lift.

<a name="step-09"></a>

### 09 · Trial-fit the battery and straps

[![Two pads on the empty tray, followed by the pack held by both straps with the tail lead visible.](assembly/a09.png)](assembly/a09.png)

Fit two 18 × 4 × 0.5 mm pads. Lower a 42 × 20 × 8 mm dummy pack vertically first. Nominal room is only 0.39 mm per side and 0.54 mm per end. Check the seams, any protection board and cable exit before trying the real pack. Secure both straps without compressing the pouch. Leave it unplugged. To remove it, disconnect the tail plug, release both straps and lift straight up.

<a name="step-10"></a>

### 10 · Check the drive system before fitting props

[![Complete propeller-free assembly for bench checks, then a close-up of the unpowered blade clearance check.](assembly/a10.png)](assembly/a10.png)

Restrain the frame for current-limited bench checks with **all propellers removed**. Verify insulation, motor direction, heat, vibration, wire clearance and switch operation. Receiver, failsafe and motor shutdown tests need working firmware and a compatible link. These tests are pending. Only after passing them, disconnect power, fit matched propellers and turn each by hand to check the full disk. Do not print propellers from the display model. The rings cannot contain blade fragments.

## 4. Interpret the checks

The [fit report](M2/检查/配合.json) records the intended clamp interference and the illustrated wire entries into the battery. It also records a deliberately misaligned guard as a collision control. The simulated 55 mm propeller has about 2.99 mm radial clearance. With a larger 57 × 5 mm swept envelope, the closest retaining pin is only 0.80 mm away at the assumed blade height.

Measure actual hub height, shaft runout, guard flex and clip retention before powered testing. Confirm the motor leads clear the ground under load. The model estimates 1.71 mm under the leads and 2.25 mm under the lens on a flat surface. No drop, fatigue, propulsion or flight tests have been performed.
