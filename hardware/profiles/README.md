# v0.4 – One platform, Budget / Medium / Pro

[Mehrsprachiger Schnellstart](START_HERE.md) · [Machine-readable configuration](../../firmware/bench/profiles.json)

**Non-human sensor development bench only. No configuration is an approved respiratory measurement device.** Only the existing Budget raw-sensor drivers have been implemented. Medium and Pro are design profiles, not selectable firmware or purchase lists.

## Shared architecture

```mermaid
flowchart TD
  A["Interchangeable 22 mm interface · future"] --> B["Measurement head · unselected"]
  B --> C["Replaceable sensor modules · per-profile adapters"]
  C --> D["Common ESP32 controller + power platform"]
  D --> E["Timestamped raw JSONL · driver declaration"]
  E --> F["Common host software + profile diagnostics"]
  F --> G["Future validated processing · gated"]
```

- A common controller, removable protected battery concept, screw-access enclosure, USB data format, offline storage/communication goals, and host UI. Retain the same nominal mask interface direction, not a guarantee of breathing suitability.
- Each module needs its own driver ID, revision, pinout, actual supply/load, signals and calibration record. The Budget uses a 3.3 V-compatible I²C bench. Higher-grade modules may need UART/SPI/analog front ends, separate regulated rails or signal conversion. No universal pinout, hot swap or single 5 V/I²C connector is approved. A mechanically keyed, documented adapter concept must be checked before powering each module.
- Keep gas pathway/head, module, cable, sensor and control electronics separately replaceable. Do not equate electronics compatibility with physical respiratory safety. An upgrade requires new verification of that exact combination.
- The firmware now organizes the existing asynchronous measurement routines behind a small module initialization/poll contract. The only compiled registry is Budget. It declares its driver IDs and profile in the boot record; these strings are not sensor authentication. Existing raw schema 1 and capture tool are retained.
- The host validates the declared profile, known address/schedule, init statuses and raw frame records. It never silently substitutes drivers or fabricates missing CO₂ or calibrated data. A log alone does not establish a physical sensor identity or gas accuracy.

## Profile matrix

| Role | Budget (implemented raw driver) | Medium (concept) | Pro (concept) |
|---|---|---|---|
| Flow research | SDP810-500Pa differential pressure, no validated head/flow | same pressure sensor if a characterized head is suitable | high-range bidirectional characterized flow, unselected |
| O₂ | SEN0322 raw bytes, no concentration | better validated gas measurement, unselected | fast gas-specific measurement, unselected |
| CO₂ | absent | appropriate-range NDIR candidate, unselected | fast gas-specific measurement, unselected |
| Environment | BME280 raw ADC | reuse if conditions/accuracy are verified | validated environment and sampling-condition measurement |
| Measurement aim (future) | time-averaged research with explicitly declared assumptions | averaged O₂/CO₂ research | breath-by-breath research if transport/dynamics validated |
| Complete-device target EUR | 150 | 250–400 | 500+ |
| Actual operating status | raw bench only | unsupported | unsupported |

Cost figures are aspirational design constraints, not verified BOMs or live prices. The exact gas sensors, flow head, connectors/adapters, battery power, sampling circuit and validation costs for Medium/Pro are not established. The prior Budget BOM estimates EUR 117–169 for electronics/power/enclosure alone, not a complete device. No order list beyond the existing bench candidate inventory is approved.

## Sensor review and selection gates

- SEN0322 manufacturer states response within 15 s, non-condensing operation and 0–25 vol% O₂ range. A 2 Hz read schedule does not make the gas sensor respond in 0.5 s. Preserve raw bytes until conversion and uncertainty are established.
- BME280 measures ambient pressure, humidity and temperature; current firmware stores raw trim/ADC, not corrected gas conditions.
- SDP810-500Pa measures signed pressure, not volume flow. The v0.3 fixture-calibration tool remains separate and cannot certify a head.
- LuminOx is an optical O₂ candidate to investigate for **averaged** gas measurement; its published typical T90 is under 30 s, so do not equate optical or higher-cost with faster or more accurate for breathing. It is not selected.
- SCD41 is designed for indoor air-quality sensing, with specified accuracy over 400–5000 ppm and typical T63 60 s; reject it as an assumed respiratory CO₂ module. 
- SprintIR-R 20% CO₂ is an investigation candidate (UART, advertised 50 readings/s, flow-dependent response, non-condensing). Not selected; investigate reference gas accuracy, thermal/pressure/humidity effects and actual response through the complete sample path. Read frequency is not system T90. No sample-path assembly or gas delivery method is specified.
- Fast professional gas modules and direct flow sensors may exceed budget and may not meet exercise flow requirements. Select only after actual measured system bandwidth, dynamic range, cross-sensitivity and independent engineering review. More expensive is not automatically more suitable.

Manufacturer references: [DFRobot SEN0322](https://wiki.dfrobot.com/sen0322/) · [Sensirion SDP810-500Pa](https://sensirion.com/products/catalog/SDP810-500Pa) · [Bosch BME280](https://www.bosch-sensortec.com/products/environmental-sensors/humidity-sensors-bme280/) · [SST LuminOx](https://sstsensing.com/product/luminox-oxygen-sensor/) · [Sensirion SCD41](https://sensirion.com/products/catalog/SCD41) · [GSS CO₂ response application note](https://www.gassensing.co.uk/wp-content/uploads/2023/05/AN005-CO2-Sensor-Response-Time-Rev-1.0-09.03.2021_0.pdf) · [SprintIR-R 20% listing and specifications](https://www.co2meter.com/de-de/products/sprintir-r-20-co2-sensor).

## Upgrade workflow (design goals, not a build procedure)

1. Choose a documented profile and record actual revised module/adapter identifiers; never select a driver based on connector shape or I²C address alone.
2. Qualified electronics review of power budget, logic levels, isolation, pin mapping, thermal behaviour and communication before connection. Power disconnected for servicing. No simultaneous PC USB and battery power.
3. Build the appropriate explicitly compiled firmware only when its driver implementation exists. Record the version and confirm the declaration plus raw transport evidence.
4. Bind raw calibration/verification to actual sensor/head/conditions; invalidated when those change. Keep calibration history and uncertainty; no automatic conversion to physiological values.
5. Before any human use, independent review of the entire respiratory system including flow resistance, dead space, leakage, CO₂ rebreathing, moisture, fit, retention, fault behaviour, safe removal and gas accuracy. Budget, Medium and Pro have the same safety gate.

## Software test (no hardware needed)

```powershell
py -3.12 firmware/bench/host/profile_check.py list
py -3.12 firmware/bench/host/profile_check.py show budget
py -3.12 firmware/bench/host/profile_check.py demo synthetic-profile.jsonl
py -3.12 firmware/bench/host/profile_check.py check budget synthetic-profile.jsonl
```

Expected result: synthetic_demo_only. This is a tiny invented log, not a real measurement. Use another filename for a repeated demo; no overwrite. A real, separately acquired bench log from the new driver must contain exactly one complete session including boot/init; the checker reports flags, gaps, range edges and missing reads rather than declaring safety. It marks pre-v0.4 logs as legacy with no driver declaration. Medium and Pro return unsupported_profile; no device configuration is changed. The original recorder still supports old schema-1 logs.

Checks and compilation are CI-managed. Module scheduling remains as before: 50 Hz pressure, 2 Hz O₂ reads and 1 Hz environment are targets, not proof of actual sampling or gas response. Tests on host and target build do not test physical hardware. 
GPL-3.0-or-later; commercial component and referenced material rights remain with their manufacturers.
