# Start here – VO2Max_v2 v0.2 (Windows, English)

[DE](START_HERE.de.md) · [EN](START_HERE.md) · [ES](START_HERE.es.md) · [FR](START_HERE.fr.md) · [IT](START_HERE.it.md) · [简体中文](START_HERE.zh-CN.md)

 [Hardware reference](README.md) · [Firmware reference](../../firmware/bench/README.md)

> **Development sensor bench only.** Do not connect this prototype to a breathing circuit, wear it, or use it on a person. The software has compiled in automated CI, but the complete physical build is unverified. The proposed 22 mm mask interface is for a future release.

## 1. What will I build?

A Windows PC recording timestamped raw readings and fault statuses from three sensors over USB. No calibrated oxygen concentration, respiratory flow, VO2 or VO2max output. Start without any sensors; no 3D printer or custom PCB is required for bench development. A complete solder-free harness has not yet been verified.

```mermaid
flowchart LR
  DP["Differential pressure"] --- A["ESP32"]
  O["O₂ sensor"] --- A
  E["Environment"] --- A
  A -->|"USB · power + data"| PC["Windows PC"]
  PC --> F["Raw data · JSONL"]
```

## 2. Parts – verify before buying

| Part | Exact variant to check | Estimated cost |
|---|---|---:|
| ESP32 DevKit | Classic ESP32-WROOM-32, not C3/S3, USB and labelled fitted headers | €8–12 |
| BME280 module | Genuine BME280, not BMP280; 3.3 V I²C compatibility | €5–10 |
| DFRobot SEN0322 | Gravity I²C O₂ sensor | €55–65 |
| Sensirion SDP810-500Pa | Exact 500 Pa variant; confirm suitable electrical connector before ordering | €28–40 |
| Leads | USB data cable, short insulated module leads compatible with actual connectors | €5–10 |

Estimated bench parts: **€101–137**, excluding shipping, tools, enclosure, battery, breathing components and validation fixtures. Not live pricing or an approved shopping list. [Editable BOM](BOM.csv).

No hardware is needed for steps 3–5. Get assistance from an experienced electronics builder for step 7 if you cannot verify the pinout, power load, bus voltage and pull-up network.

## 3. Download

1. Open the [cycling-lab-v0.2 development branch](https://github.com/matluck/VO2Max_v2/tree/cycling-lab-v0.2).
2. Select **Code → Download ZIP** and extract the archive.
3. Open the extracted folder containing firmware and hardware.
4. Open Windows Terminal/PowerShell in this folder. Verify it:

```powershell
Test-Path .\firmware\bench\platformio.ini
```

Expected: `True`. If not, change into the correct folder first.

## 4. Install tools

Install Python 3.12 from [python.org](https://www.python.org/downloads/windows/), including the launcher/PATH option where available. Open a fresh terminal.

```powershell
py -3.12 --version
py -3.12 -m venv .venv
.\.venv\Scripts\python.exe -m pip install platformio==6.1.18 pyserial==3.5
```

This keeps the project tools isolated without changing PowerShell's execution policy.

## 5. Try the software without a device

```powershell
.\.venv\Scripts\python.exe -m unittest discover -s firmware/bench/host -v
.\.venv\Scripts\python.exe -m platformio run -d firmware/bench
```

Expected: tests `OK` and PlatformIO `SUCCESS`. The first run downloads additional tools; internet is required. Passing tests/builds do not validate physical sensors.

## 6. ESP32-only check

1. Connect the new, compatible ESP32 alone via USB data cable. No sensors, battery, or external power.
2. Find its COM port in Device Manager (Ports / COM & LPT) or:

```powershell
.\.venv\Scripts\python.exe -m platformio device list
```

3. Replace COM5 in these examples with your actual port. Upload overwrites the firmware on the selected ESP32:

```powershell
.\.venv\Scripts\python.exe -m platformio run -d firmware/bench -t upload --upload-port COM5
```

4. Record for 20 seconds; if needed, press EN/RESET after capture starts to include boot information:

```powershell
.\.venv\Scripts\python.exe firmware/bench/host/capture.py record COM5 board-001.jsonl --seconds 20
.\.venv\Scripts\python.exe firmware/bench/host/capture.py inspect board-001.jsonl
```

Expected: boot/init and sensor not_ready information because no sensors are attached. A reset boot message can be flagged as malformed. That is not a physiological measurement or a full system test.

## 7. Add sensors only after electronics checks

The exact harness is not yet a verified assembly. Verify the physical pin numbering, cable, regulator load and combined I²C pull-up network with an experienced builder before powering the modules. Do not rely on wire colours or connector appearance.

| Signal | Controller |
|---|---|
| 3.3 V | 3V3 (only after capacity check) |
| Ground | GND |
| I²C data | GPIO21 |
| I²C clock | GPIO22 |

See [wiring.csv](wiring.csv) and [hardware reference](README.md) for the module-specific net list and bottom-view SDP810 pin-numbering caution. No 5 V pull-ups to ESP32 GPIO. Unplug USB before each connection; add and test one module at a time (BME280, SEN0322, then SDP810), never all at once. Disconnect immediately if overheating, unusual smells or abnormal current occurs. Do not power the board from both PC USB and a battery.

No human breath, gas delivery, sealed pressure fixtures or breathing tubing are part of this guide.

## 8. Record and inspect bench data

Once the individual modules have passed electronics checks, record dry ambient room air / static conditions:

```powershell
.\.venv\Scripts\python.exe firmware/bench/host/capture.py record COM5 bench-001.jsonl --seconds 240
.\.venv\Scripts\python.exe firmware/bench/host/capture.py inspect bench-001.jsonl
```

Use a fresh filename for each recording. Ctrl+C stops capture. No files are overwritten.

| Output | Meaning |
|---|---|
| sdp:read_ok | Pressure-sensor frame read and CRC checked |
| o2:read_ok | Uninterpreted O₂ register bytes read |
| bme:read_ok | Raw environmental ADC readings |
| not_ready / short_read / crc_error | A missing module or data/communication fault |
| o2_warming_records | Firmware time heuristic only, not a sensor-stability check |
| missing_records / missed_slots | Data gaps or skipped opportunities |

No automatic calibration. read_ok is a frame-level status, not proof of accuracy.

## 9. Troubleshooting

| Issue | What to check |
|---|---|
| py not found | Python installation/launcher; restart terminal |
| Test-Path gives False | Correct extracted project folder |
| No COM port | USB data cable and official driver for the actual USB serial chip |
| Port busy | Close other serial tools |
| Upload fails | Exact board/port and board manufacturer's BOOT/EN instructions |
| Sensors not ready with board alone | Expected |
| BME280 not ready when connected | Disconnect power; confirm exact chip and configured address |
| Capture file exists | Use a new filename |
| Many errors / resets / abnormal heat | Disconnect USB, retain the log and have the electronics checked |

For a useful bug report: exact board/sensor model, revision, branch/commit, failed step, full error message and inspect summary. Share only non-personal, non-human bench data.

## 10. Next development stages

Verified modular harness and illustrated mechanical assembly; compatible 22 mm interface; flow head and calibration; replaceable protected battery and mobile logging. [Mask-interface decision](../decisions/001-mask-interface.md). These are not released human-use instructions. Independent validation of the complete respiratory system is required before human use.

References: [PlatformIO](https://docs.platformio.org/en/latest/) · [Espressif ESP32-DevKitC](https://docs.espressif.com/projects/esp-dev-kits/en/latest/esp32/esp32-devkitc/index.html) · [DFRobot SEN0322](https://wiki.dfrobot.com/sen0322/) · [Sensirion SDP8xx-Digital datasheet](https://sensirion.com/media/documents/90500156/6167E43B/Sensirion_Differential_Pressure_Datasheet_SDP8xx_Digital.pdf) · [Bosch BME280](https://www.bosch-sensortec.com/products/environmental-sensors/humidity-sensors-bme280/)

License: GPL-3.0-or-later. See [Credits](../../CREDITS.md).
