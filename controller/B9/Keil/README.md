# Local diagnostics for the wrist controller

[Controller hardware](../README.md) · [Original Chinese notes](README.zh-CN.md) · [Source](main.c) · [Haptic logic](haptic.h)

B9 carries forward the B8 pin assignments. The project, scatter file and build outputs retain the B8 names. These diagnostics exercise the joystick, keys, indicators, battery sensing, vibration logic and local SPI connection. There is no radio transmitter, binding sequence, telemetry or aircraft emergency-stop command in this firmware.

## Build

1. Open [Wrist_B8_Bench.uvprojx](Wrist_B8_Bench.uvprojx) in Keil µVision with the PY32F030x8 target and Arm Compiler 6.
2. Keep [B8.sct](B8.sct) and the vector table supplied by main.c. Avoid adding a second startup file.
3. Alternatively, run [build.ps1](build.ps1) from this directory on Windows. Pass the directory containing armclang, armlink and fromelf with the -Bin parameter. The output is Objects/B8.hex.
4. With GCC on PATH, [test.ps1](test.ps1) builds the two host tests independently. Keep test.c and test_motor.c out of the MCU target.

## Connect a debugger

J5 pin order is GND, NRST (PF2), SWCLK (PA14), SWDIO (PA13), and 3.3 V target reference. Power the board independently and verify the cable by continuity. The aircraft uses the opposite ordering and a different voltage reference.

Start with USB, the cell and vibration motor disconnected. Use a current-limited supply at J2 for logic checks. PF1 drives the low-side MOSFET for the motor and is unavailable for an external crystal. Do not pause the debugger with PF1 high. The software turns the output off by polling and cannot do so while halted.

## Read the diagnostics

- On reset, the firmware checks the CC2500 part and version registers, state and a packet-length register write/read/restore cycle. Check bench.part, bench.version and bench.spi_status. Local SPI success says nothing about a receiver or operating range.
- Vibration starts disabled. Release the keys for at least half a second and hold UP and DOWN together for two seconds to request feedback. Leave at least five seconds between tests. One pulse means normal status, two indicate low battery and three indicate a radio SPI check failure. The red button disables local vibration.
- D3 indicates local status. One flash every two seconds means normal, two indicate low battery, three indicate a diagnostic fault and rapid flashing indicates critical voltage. D4 follows the red button.
- Watch bench.adc_ok, bench.mode, bench.vib_enabled and bench.vib_output. Calibrate the voltage estimate against a meter. The motor is supplied from the switched battery rail and must tolerate the actual pack voltage.
- D1 green and D2 red are driven by charger hardware. Check charge current, cell voltage, temperature and termination separately. The host tests do not check the charging circuit.

The B9 archive contains source and test scripts. Physical verification on this board revision remains pending.
