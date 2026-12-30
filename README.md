# LumaWing X80

**An 80 mm brushed micro quadcopter and a single-stick wrist controller, designed around two custom PCBs and a desktop 3D printer.**

[中文说明](README.zh-CN.md) · [Illustrated assembly](#illustrated-assembly) · [Aircraft build guide](aircraft/README.md) · [Wrist controller](controller/B9/README.md) · [Parts and suppliers](procurement/README.md) · [Download ZIP](https://github.com/Gary-KU/LumaWing-X80/archive/refs/heads/main.zip)

| X80 aircraft · B13 + M2 | Wrist controller · B9 |
|:---:|:---:|
| [<img src="aircraft/M2/assembly.png" alt="Four brushed motors, vented propeller guards and a top-mounted 450 mAh pack" width="500">](aircraft/M2/assembly.png) | [<img src="controller/B9/Wrist.png" alt="Wrist enclosure with a thumb stick, two altitude buttons and a red stop button" width="365">](controller/B9/Wrist.png) |
| [Exploded view](aircraft/M2/exploded.png) · [3D model](aircraft/M2/B13-M2.glb) | [Exploded view](controller/B9/Exploded.png) · [3D model](controller/B9/Wrist.glb) |

> **Prototype status** — The hardware designs, mechanical models and sourcing records are available for inspection and bench prototyping. This repository contains no flight firmware or working radio-control link. The included controller firmware runs local diagnostics only. Its red button stops the wrist vibration motor and cannot stop the aircraft.

## What makes the design compact?

The flight-controller PCB doubles as the airframe. Each arm carries an 8520 brushed motor in a printed split clamp. A twist-lock guard fits over the clamp and a separate pin prevents it from rotating loose. The battery sits above the PCB, leaving the center underside available for a downward-facing optical-flow module.

The wrist unit puts a thumb stick, three buttons, four indicators and vibration feedback on a 20 mm strap. A CC2500-A1 module solders directly to the underside of the board. Its antenna end extends beyond the PCB but stays inside the case. A side opening gives access to the five-pin debug connector.

## Pick a starting point

| Goal | Files to open first |
|---|---|
| Explore the assemblies | Download the ZIP, extract it and open [aircraft viewer](aircraft/M2/B13-M2-3D.html) or [wrist viewer](controller/B9/Wrist-3D.html) locally in a WebGL 2 browser. Drag to rotate, scroll to zoom and use the slider to separate parts. |
| Review the electronics | [B13 schematic](aircraft/B13/B13-原理图.pdf) · [B9 schematic](controller/B9/Wrist-B9.pdf) · [B13 placement](aircraft/B13/B13-正面装配.png) · [B9 PCB](controller/B9/PCB.png) |
| Edit a PCB | Import the [aircraft project](aircraft/B13/MicroFC-X80-B13.epro2) or [wrist project](controller/B9/X80-Wrist-B9.epro2) into JLCEDA Professional. The unpacked project folders are alongside each archive. |
| Test a printed part | Start with the [four-piece aircraft fit test](aircraft/M2/A1-FirstFit.3mf) or the wrist [USB-C](controller/B9/CAD/USBC-trial.stl) and [button cap](controller/B9/CAD/A63-trial.stl) gauges. |
| Source parts | [Supplier index](procurement/README.md) · [B13 electronic BOM](aircraft/B13/B13-BOM.csv) · [B9 purchasing workbook](controller/B9/X80-B9.xlsx) · [B9 placement BOM](controller/B9/BOM.csv) |
| Run local diagnostics | Read the [Keil bench guide](controller/B9/Keil/README.md) before connecting a debugger. |

The English guides follow the current revisions. Original drawings, supplier names, workbooks and some viewer controls remain in Chinese. In the viewers, **装配** restores the assembly, **爆炸** separates the parts and **俯视** selects the top view.

## Illustrated assembly

Open either sequence below to browse the drawings, or follow the linked build guide for dimensions, wiring and checks. Each image has two views. Numbered dots identify the parts and orange arrows show movement. The drawings use the project CAD models. Selected parts are hidden, separated or highlighted for clarity. Physical assembly testing is pending.

**[Aircraft · B13 + M2 · 10-step guide](aircraft/README.md#3-assemble-without-propellers)**

<details>
<summary>View all 10 aircraft assembly drawings</summary>

Keep the battery disconnected and propellers off during assembly. Step 7 shows reserved space for the receiver. The actual mounting method still needs to be designed and tested.

[![01 · A motor beside the clamp gauge, and the three pieces for testing a short clip.](aircraft/assembly/a01.png)](aircraft/README.md#step-01)

[![02 · B13 from above with the debug, receiver, flow and battery pads identified. The separate underside view shows the live contacts.](aircraft/assembly/a02.png)](aircraft/README.md#step-02)

[![03 · An 8520 can above a split mount and the underside route of its two wires along one arm.](aircraft/assembly/a03.png)](aircraft/README.md#step-03)

[![04 · Exploded stack above one arm and the two clip positions with the long clip nearest the center.](aircraft/assembly/a04.png)](aircraft/README.md#step-04)

[![05 · SWD cable route from J7 around the tray and a close-up of the removable keeper.](aircraft/assembly/a05.png)](aircraft/README.md#step-05)

[![06 · Exploded underside stack with a sensor below the orange bracket and a bottom view of the lens and trial harness.](aircraft/assembly/a06.png)](aircraft/README.md#step-06)

[![07 · Purple receiver placeholder under the right edge of B13. A side view shows the unsupported outer edge.](aircraft/assembly/a07.png)](aircraft/README.md#step-07)

[![08 · Clockwise lock direction viewed from above, and a separate view of the short pin entering from below.](aircraft/assembly/a08.png)](aircraft/README.md#step-08)

[![09 · Two pads on the empty tray, followed by the pack held by both straps with the tail lead visible.](aircraft/assembly/a09.png)](aircraft/README.md#step-09)

[![10 · Complete propeller-free assembly for bench checks, then a close-up of the unpowered blade clearance check.](aircraft/assembly/a10.png)](aircraft/README.md#step-10)

</details>

**[Wrist controller · B9 · 9-step guide](controller/B9/README.md#print-and-assemble)**

<details>
<summary>View all 9 controller assembly drawings</summary>

Start with an unpowered dry fit. The battery, USB input, switch and motor share the same two-pin plug shape. Label both ends of each cable and check the wiring table before fitting the cell.

[![01 · A USB-C fit coupon and a cap gauge with 3.0, 3.1 and 3.2 mm posts arranged from the chamfered end.](controller/B9/assembly/w01.png)](controller/B9/README.md#step-01)

[![02 · The board front with switch row and debug socket, then the rear with the CC2500 module antenna overhanging.](controller/B9/assembly/w02.png)](controller/B9/README.md#step-02)

[![03 · Switch, four light pipes, button plungers and caps shown above the lid and in their seated positions.](controller/B9/assembly/w03.png)](controller/B9/README.md#step-03)

[![04 · J1 plug first, with an insertion arrow. A second view shows the installed joystick blocking straight withdrawal.](controller/B9/assembly/w04.png)](controller/B9/README.md#step-04)

[![05 · USB-C breakout entering from the right and a top view of the lower tray with the motor cup and radio supports.](controller/B9/assembly/w05.png)](controller/B9/README.md#step-05)

[![06 · Rear view of the two-pin headers in two stages, leaving the battery input free and routing USB on the PCB side of the pack.](controller/B9/assembly/w06.png)](controller/B9/README.md#step-06)

[![07 · Pack in the lower tray and an exploded side view showing the order of the board, wires and cell.](controller/B9/assembly/w07.png)](controller/B9/README.md#step-07)

[![08 · Exploded cover and tray with four screws below, followed by a top view of screw heads and strap slots.](controller/B9/assembly/w08.png)](controller/B9/README.md#step-08)

[![09 · Finished wrist controller with joystick and indicators highlighted and a side view of the SWD and USB-C openings.](controller/B9/assembly/w09.png)](controller/B9/README.md#step-09)

</details>

## Hardware at a glance

| | Aircraft | Wrist controller |
|---|---|---|
| Current revision | B13 electronics with M2 mechanics | B9 electronics and enclosure |
| MCU | GD32F350K8U6 | PY32F030F28U6TR |
| PCB | 74.6 × 74.6 mm envelope, two layers, 0.8 mm | 52 × 42.5 mm envelope, two layers, 1.6 mm |
| Main peripherals | LSM6DSV16XTR IMU, BMP280 barometer, four motor back-EMF sensing channels | PSP-style joystick, up/down/stop buttons, status LEDs, 0830 vibration motor |
| Power | Removable 1S 450 mAh pack, external charger | Protected 1S 70 mAh pack, USB-C input board and TP4054 charger |
| Communications | Receiver input on J6, one-way optical-flow input on J9 | CC2500-A1 over SPI, radio protocol still to be implemented |
| Mechanical reference | 80.264 mm adjacent motor spacing, 55 mm props, 143.06 mm overall guard width | 57 × 55 mm case body, 67 mm across the strap lugs |

Dimensions are nominal. The aircraft receiver and optical-flow board in the model represent reserved space. Their footprints, cable exits, radio compatibility and optical field of view still need hardware checks.

## How the two boards would communicate

```text
Wrist controls → PY32 → SPI → CC2500-A1
                                  ⋮  radio link to be implemented
                         compatible receiver → SBUS → J6.4 on B13
               optical-flow module UART TX ────────→ J9.1 on B13
```

SBUS describes the wired link between a receiver and the aircraft. Choosing an SBUS receiver alone does not establish compatibility with the CC2500 transmitter. A working system still needs a matching over-the-air protocol, binding, packet timing, loss-of-link behavior and flight-control software. No receiver brand, update rate, usable range or flight time has been demonstrated.

### Keep the debug cables separate

Both designs use five-pin SH-style connections. Their **pin order is reversed and the reference voltages differ**. Read the numbered pads on each board and verify continuity to the debugger.

| Board | Pin 1 | Pin 2 | Pin 3 | Pin 4 | Pin 5 |
|---|---|---|---|---|---|
| Aircraft J7, prewired lead | 3.0 V reference | SWDIO | SWCLK | NRST | GND |
| Wrist J5, board socket | GND | NRST | SWCLK | SWDIO | 3.3 V reference |

Power each target from its own supply. Use the reference pin only with the debugger's voltage-sense input. Keep the aircraft propellers off during bench testing. See the [aircraft wiring diagram](aircraft/M2/SH-接线图.png) and [wrist wiring diagram](controller/B9/Wiring1440.png).

## Printing and verification

The M2 frame uses windowed guards, recessed motor wire channels and a separate keeper for the debug lead. Both the previous frame and M2 were sliced with the same Bambu Lab A1 profile, a 0.4 mm nozzle, PETG and 0.16 mm layers.

| Aircraft print estimate | Previous frame | M2 |
|---|---:|---:|
| Printed parts, excluding supports | 17.04 g | **14.24 g** |
| Total filament for the plate | 20.03 g | 17.42 g |
| Estimated print time | 1 h 37 min | 1 h 43 min |

The **16.4% reduction** applies to the 22 printed parts. The estimate excludes the boards, motors, propellers, battery, electronics, wires, straps and adhesives. See the [baseline](aircraft/M2/检查/A1-baseline.json) and [M2](aircraft/M2/检查/A1-M2.json) slicer reports. For manufacturing, use the STL or 3MF files in millimeters. The GLB models use meters and include illustrative parts.

| Area | Evidence available | Still to verify |
|---|---|---|
| Electronics | [B13 design checks](aircraft/B13/B13-DRC.json), [215-pin cross-check](aircraft/B13/B13-215脚核对.csv) and [B9 readback](controller/B9/eda-check/acceptance.json) | Fabrication, solder joints, supply margins, thermal behavior and sensor data |
| Aircraft | [348 sampled guard positions](aircraft/M2/检查/配合.json), static wire clearances and A1 toolpaths | Clamp retention, vibration, landing loads, propeller flex, thrust and all-up mass |
| Wrist unit | [Connector insertion study](controller/B9/装配复核/B9-assembly.png) and [nominal motion checks](controller/B9/CAD/fit.json) | Actual switch travel, harness slack, cell fit, charging behavior and antenna performance on the wrist |
| Flight | Mechanical layout and interface definitions | Firmware, radio integration, failsafes, controlled flight and motor-out recovery |

## Project origins

The early airframe layout drew on [Excitablecell / GEARdrones](https://github.com/Excitablecell/GEARdrones). See [source and licensing notes](references/README.md) for the upstream license and the scope of this archive.
