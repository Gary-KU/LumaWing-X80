# B9 wrist controller

[Project home](../../README.md) · [中文说明](README.zh-CN.md) · [Schematic](Wrist-B9.pdf) · [PCB](PCB.png) · [JLCEDA source](X80-Wrist-B9.epro2) · [Purchasing workbook](X80-B9.xlsx)

B9 is a single-stick controller for a 20 mm wrist strap. The board combines a PY32F030F28U6TR, a directly soldered CC2500-A1 radio module, a TP4054 charger and a switched vibration motor. The design includes a 70 mAh protected 1S pack. The [bench firmware](Keil/README.md) checks the local electronics only. Radio transmission, binding and aircraft control remain open work.

| Assembly | Under the cover | Exploded view |
|:---:|:---:|:---:|
| [![Assembled controller](Wrist.png)](Wrist.png) | [![Internal layout](Interior.png)](Interior.png) | [<img src="Exploded.png" width="235" alt="Separated case, controls, board, battery and lower tray">](Exploded.png) |

## Design files

- Open [Wrist-3D.html](Wrist-3D.html) locally after extracting the archive. Use the [STEP assembly](CAD/WristB9.step) for dimensional checks.
- The [placement BOM](BOM.csv) lists the board side, coordinates and pad nets for 57 references. The [EDA readback](eda-check/acceptance.json) records 162 pads and zero DRC groups. See the [routing comparison](verification.json) and [copper view](copper-check.png).
- The board outline and mounting holes match B8. B9 moves J3, J6 and J7 for connector access. Use the B9 case pair for the larger SWD opening and lower USB-C sill.
- The [sourcing guide](../../procurement/README.md) links the workbook, price references and suppliers. Download [SMT.html](SMT.html) to explore assembly cost assumptions.

## Wiring

**Label both ends of every two-pin harness before installation.** J2, J3, J6 and J7 accept the same plug. Connecting the USB input to the battery port would bypass the charger. Check each wire against the [board drawings](Wiring1440.png) with power disconnected.

| Ref | Pins in board order | Connection |
|---|---|---|
| J1 | GND, JOY_Y, JOY_X, 3V3 | Four-pin joystick |
| J2 | GND, VBAT | Protected 1S battery |
| J3 | GND, VBUS | 5 V input from the USB-C breakout |
| J4 | 3V3, GND, SI, SCLK, SO, GDO2, GDO0, CSN | Soldered CC2500-A1 module. GDO2 and GDO0 are unused. |
| J5 | GND, NRST, SWCLK, SWDIO, 3V3 | Side-access SWD. Use pin 5 for target voltage sensing. |
| J6 | VBAT, VSW | Slide switch. Neither wire goes to ground. |
| J7 | VSW, VIB_N | Vibration motor. Q1 switches the negative terminal. |

The radio footprint assumes a 16.6 × 20.5 mm module with eight castellations on 2.00 mm centers. Verify the 14.00 mm span, pin 1, pad geometry and underside insulation against a physical sample. The final 5.65 mm of the module projects beyond the PCB inside the housing. Keep wires, metal and supports away from the antenna. Verify performance both on and off the wrist.

## Print and assemble

Start with an unpowered dry fit. The battery, USB input, switch and motor share the same two-pin plug shape. Label both ends of each cable and check the wiring table before fitting the cell.

These CAD views show the proposed assembly sequence. Some parts are hidden, moved apart or highlighted to show the fit. Orange arrows indicate motion. Select an image to see the full-size drawing.

[01 Gauges](#step-01) · [02 Radio](#step-02) · [03 Lid](#step-03) · [04 Stick](#step-04) · [05 USB-C](#step-05) · [06 Harnesses](#step-06) · [07 Battery](#step-07) · [08 Screws](#step-08) · [09 Checks](#step-09)

<a name="step-01"></a>

### 01 · Check the purchased parts and print gauges

[![A USB-C fit coupon and a cap gauge with 3.0, 3.1 and 3.2 mm posts arranged from the chamfered end.](assembly/w01.png)](assembly/w01.png)

Check the actual joystick, buttons, switch, caps, RF board and connectors against the [STEP model](CAD/WristB9.step). Print the [USB-C gauge](CAD/USBC-trial.stl) and [A63 gauge](CAD/A63-trial.stl) first. Check the 9 × 8.8 mm USB board, cable exit and underside resistors. Test the silicone caps gently. Then load the [13-piece plate](CAD/A1-plate.3mf) or [individual STLs](CAD/A1) at 100% scale. Check bridges and print a trial plunger and light pipe before committing to the full set.

<a name="step-02"></a>

### 02 · Populate the board and solder the radio

[![The board front with switch row and debug socket, then the rear with the CC2500 module antenna overhanging.](assembly/w02.png)](assembly/w02.png)

Solder the surface-mount parts and sockets, then check the through-pins and four mounting holes. Verify pin 1, insulation and castellation spacing on the actual CC2500-A1 before soldering it directly to J4 on the back. Keep the antenna end free. Label both ends of the BAT, USB, SW and MOT harnesses. Check continuity by pin, including the switch and USB breakout. The four two-pin plugs fit each other.

<a name="step-03"></a>

### 03 · Assemble the controls in the lid

[![Switch, four light pipes, button plungers and caps shown above the lid and in their seated positions.](assembly/w03.png)](assembly/w03.png)

Feed the slide-switch plug inward from outside. Seat the switch on its shoulder, check travel and secure the retainer before adding the optional sleeve. Fit the four light pipes from inside and keep adhesive away from LEDs and sliding parts. Attach the bezel and button guard. With the cover inverted, place the three plungers and fit the A63 caps from the outside. Check return after pressing the red button off-center.

<a name="step-04"></a>

### 04 · Connect J1 before securing the joystick

[![J1 plug first, with an insertion arrow. A second view shows the installed joystick blocking straight withdrawal.](assembly/w04.png)](assembly/w04.png)

Plug the four-wire harness into J1 while the joystick is still loose. Route it through the center opening of the cradle. Center the cradle and joystick, and bond only the structural shoulders. Check full circular travel and return to center. For service, lift the joystick **before** unplugging J1. In the model the plug hits the joystick after only about 0.75 mm of withdrawal.

<a name="step-05"></a>

### 05 · Fit the USB-C board and vibration motor

[![USB-C breakout entering from the right and a top view of the lower tray with the motor cup and radio supports.](assembly/w05.png)](assembly/w05.png)

Thread the J3 lead through the right-hand window first. Slide the breakout inward horizontally, check plug access, then secure it on the two ledges. Fit the 0830 motor in the cup with adhesive beneath and insulation above. Choose a longer prewired lead. A 10 mm lead falls short of the modeled 11.45 mm path even before allowing for crimping and opening the case. Place two insulating cushions under the non-antenna section of the RF board.

<a name="step-06"></a>

### 06 · Connect the switch, motor and USB leads

[![Rear view of the two-pin headers in two stages, leaving the battery input free and routing USB on the PCB side of the pack.](assembly/w06.png)](assembly/w06.png)

Offer the PCB to the lid, keeping the rear accessible. Connect **J6 switch**, then **J7 motor** and **J3 USB input**. J6 joins VBAT to VSW and has no ground pin. Follow the [pin drawing](Wiring1440.png) and check both ends of each harness. Keep J2 empty. Route the USB lead between the PCB and battery and leave enough slack to lift the board during service.

<a name="step-07"></a>

### 07 · Fit the cell and connect J2 last

[![Pack in the lower tray and an exploded side view showing the order of the board, wires and cell.](assembly/w07.png)](assembly/w07.png)

Try a dummy cell first. Check the full 23 × 19 × 4 mm envelope including protection, seams and wire exit. Secure the protected pack in the lower tray. Keep the USB lead above it. Confirm J2 polarity, switch off and disconnect USB and the debugger before plugging in J2. Bring the two halves together slowly and parallel. Stop if a wire pulls tight or the pouch takes any pressure.

<a name="step-08"></a>

### 08 · Close the housing and fasten the screws

[![Exploded cover and tray with four screws below, followed by a top view of screw heads and strap slots.](assembly/w08.png)](assembly/w08.png)

Close the case by hand. **Do not use the screws to pull a gap shut.** Check the pilot holes on a test print. Insert four M2 × 14 screws through the lid into the lower tray. Use heads up to 3.8 mm wide and 1.6 mm tall. Tighten gently in diagonal pairs and inspect for cracking. Trial-fit the 20 mm strap in both slots. Check the actual thickness, buckle and pull-out resistance.

<a name="step-09"></a>

### 09 · Check the controls and side ports

[![Finished wrist controller with joystick and indicators highlighted and a side view of the SWD and USB-C openings.](assembly/w09.png)](assembly/w09.png)

Check joystick centering, all three buttons, switch travel, the four indicators, motor feedback and both connector openings. Inspect the unpowered assembly for pinched wires and battery marks before powered tests. Use the [bench checklist](台架验收.md) and [Keil guide](Keil/README.md). Confirm the cell permits the actual charging current and test charging off the wrist. Green indicates charger standby and can also appear with no battery. The local test firmware cannot stop or control the aircraft.

## What has been checked?

The [insertion comparison](装配复核/B9-assembly.png) shows the B8 obstructions and the revised layout. Over a modeled 3.30 mm straight withdrawal, minimum clearance is 0.67 mm at J2, 0.77 mm at J3, 0.70 mm at J6 and 0.78 mm at J7. These values exclude solder fillets, finger access, cable springback and manufacturing tolerances.

See the [assembly sequence](装配复核/装配顺序.md), [print notes](打印说明.md) and [bench checklist](台架验收.md) for the original Chinese records. Hardware testing is pending. Check the actual battery's permitted charge current before connecting it. Green indicates charger standby and can also occur with the pack disconnected.
