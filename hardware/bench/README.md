# v0.2 — bench hardware and power concept

**Development prototype. Do not connect this setup to a person or breathe through it.** This is a raw sensor acquisition bench, not a validated metabolic cart. No mask, breathing circuit, mouthpiece, flow restriction, or gas calibration apparatus is specified in v0.2.

## Objectives

- Target: a roughly EUR 150 electronics-first design, using purchasable modules and a standard enclosure; no 3D printer.
- Keep the controller, O2, differential pressure, ambient sensor, cabling and battery independently replaceable. No custom PCB in this stage. All new code and design documentation are GPL-3.0-or-later; bought components are not claimed to be open hardware.
- Indoor USB data collection first; handheld/outdoor logging and battery operation later.

## Wiring (unpowered)

Use the editable [wiring.csv](wiring.csv) as the net list, **not** a final assembly drawing. Check the actual module pin labels and datasheets before connecting: variants of DevKit and sensor breakouts differ.

| Net | ESP32 DevKit | SEN0322 | BME280 module | SDP810-500Pa |
|---|---|---|---|---|
| 3.3 V | 3V3 | VCC (+) | 3.3 V-compatible supply | pin 2 VDD |
| GND | GND | GND (-) | GND | pin 3 GND |
| SDA | GPIO21 | SDA | SDA | pin 4 SDA |
| SCL | GPIO22 | SCL | SCL | pin 1 SCL |

SDP810 numbering refers to the **datasheet bottom view**; never infer orientation from cable colours. Use short connections; verify the combined pull-up resistance, 3.3 V logic levels and regulator capacity for the actual modules. Never allow a 5 V pull-up onto ESP32 GPIO. BME280 default address 0x76 (some 0x77); SEN0322 default 0x73; SDP810-500Pa 0x25. Alternate addresses in platformio.ini are compile-time settings, not automatic detection.

If a module requires soldering, use a supplier-fitted header/adapter or ask an experienced person for help. Initial tests use a USB-powered stationary bench, not a loose breadboard on the bike. Attach modules one at a time with power disconnected; verify supply/ground and I2C readiness for each; unplug on heat, faults or abnormal current.

## Replaceable battery concept

The eventual device should house an independently removable, commercially protected regulated 5 V USB battery pack, secured in a screw-accessible compartment with detachable cable, without opening or modifying the cell/charger. Retain the ESP32 USB input. Select pack size only after measuring worst-case current, start-up peak and auto-shutoff behaviour. No claimed battery life yet.

For v0.2 the PC USB cable supplies power and serial data. Later, the enclosed pack supplies power and offline logging/BLE is a separate development task. Do not connect PC and battery power simultaneously, backfeed a supply, charge while worn, or build/modify a loose lithium-cell pack. Battery is an integrated mechanical module in the future enclosure, not a permanent glued-in part. No outdoor use until electrical, mechanical, moisture, and usability checks.

## Cost envelope

[BOM.csv](BOM.csv) is an editable planning estimate, not live supplier offers or a validated parts list. Estimated electronics and future enclosure/power: EUR 117–169 before shipping, flow head, mask/interface, reference instruments or fixtures. EUR 150 is a design constraint; it is **not yet** a verified complete-device cost. O2 and pressure sensors dominate costs. Reuse an existing power bank and enclosure where suitable, and confirm actual availability/price before ordering.

## Release gates

1. Confirm exact sensor variants, pin numbering, bus voltage, regulator load and individual sensor operation.
2. Log ambient air and controlled, safe non-breathing pressure fixture data. Validate sensor frame rate, dropout, noise, drift and repeatability; verify against appropriate independent references.
3. Develop a documented, characterized bidirectional flow head and calibrate flow against a suitable reference; quantify resistance, leaks and dead space, moisture and gas timing.
4. Only after independent engineering review of respiratory-interface safety and validation against a reliable metabolic reference could human use be considered. This is not a medical diagnostic device.
5. For outdoor operation, add rugged enclosure, replaceable protected battery, reliable local logging or BLE, motion/temperature tests and power-loss handling.

## Sources / credits

- Sensirion [SDP810-500Pa](https://sensirion.com/products/catalog/SDP810-500Pa/) and SDP8xx-Digital datasheet (I2C commands, scale and pinout).
- DFRobot [SEN0322 product documentation](https://wiki.dfrobot.com/Gravity_I2C_Oxygen_Sensor_SKU_SEN0322), [DFRobot_OxygenSensor](https://github.com/DFRobot/DFRobot_OxygenSensor) (MIT, protocol reference; no vendor driver bundled).
- Bosch Sensortec [BME280](https://www.bosch-sensortec.com/products/environmental-sensors/humidity-sensors-bme280/) datasheet (raw register map).
- [zanppa/VO2Max](https://github.com/zanppa/VO2Max) and original project authors, see root CREDITS.md.
