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

1. Start with the [USB-C fit gauge](CAD/USBC-trial.stl) and [A63 cap gauge](CAD/A63-trial.stl). The latter tests 3.0, 3.1 and 3.2 mm posts. Load the [13-piece layout](CAD/A1-plate.3mf) or [individual STLs](CAD/A1) at 100% scale. Check the window bridges and light pipes in the slicer.
2. Test the switch and three plungers for free travel. Fit the light pipes from inside the cover. Check that the red button springs back when pressed off-center.
3. **Connect J1 before fixing the joystick.** The slider blocks the plug after about 0.75 mm of withdrawal. Lift the joystick first when servicing the connector.
4. Feed the J3 lead through the USB opening before sliding in the breakout board. Route the harness between the main PCB and the battery. Use a dummy cell before bonding anything.
5. Connect J6 and J7 with the back of the PCB exposed. The nominal motor wire path reaches 11.45 mm, so a 10 mm stock lead is too short. Allow extra length for crimping, strain relief and opening the housing.
6. Check polarity, fit the protected cell last and close the case without pinching wires. Use four M2 × 14 screws after checking pilot holes and head clearance on a sample. Confirm access to J5 through the assembled case.

## What has been checked?

The [insertion comparison](装配复核/B9-assembly.png) shows the B8 obstructions and the revised layout. Over a modeled 3.30 mm straight withdrawal, minimum clearance is 0.67 mm at J2, 0.77 mm at J3, 0.70 mm at J6 and 0.78 mm at J7. These values exclude solder fillets, finger access, cable springback and manufacturing tolerances.

See the [assembly sequence](装配复核/装配顺序.md), [print notes](打印说明.md) and [bench checklist](台架验收.md) for the original Chinese records. Hardware testing is pending. Check the actual battery's permitted charge current before connecting it. Green indicates charger standby and can also occur with the pack disconnected.
