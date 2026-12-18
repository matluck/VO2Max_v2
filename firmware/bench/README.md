# OpenVO2 v0.4 — Modular ESP32 raw acquisition bench

**Not for human use.** This independent firmware does not replace the original firmware. It is an acquisition experiment; no calibrated flow, oxygen concentration, VO2, VO2max or physiological output. v0.1 offline computation remains separate.

## v0.4 profile contract

The existing Budget raw driver set is organized through a shared initialization/poll module contract. A schema 1 boot record now includes fw=0.4.0-bench, profile=budget and declared driver IDs; these are software declarations only, not hardware identification. The host can inspect profile metadata and transport evidence using profile_check.py. [Multi-language profile quick start](../../hardware/profiles/START_HERE.md) · [Hardware profile reference](../../hardware/profiles/README.md). Medium and Pro are unsupported concepts. Older schema 1 logs remain readable by capture.py.

## Install / compile

Windows PowerShell from repository root (Python 3.12):

```powershell
py -m pip install platformio==6.1.18
py -m platformio run -d firmware/bench
```

Classic ESP32 DevKit/WROOM-32 target, Arduino framework, PlatformIO platform pinned in platformio.ini. The configuration is for this exact bench target, not for the original hardware. For wiring and power, see [hardware](../../hardware/bench/README.md). Only after verifying the unpowered wiring and sensor variants, upload to the correct board's COM port (example COM5):

```powershell
py -m platformio run -d firmware/bench -t upload --upload-port COM5
```

## Capture

Close other serial programs. Replace COM5 with the actual board's port in Device Manager. A USB serial connection may reset the board; if initial records are absent, start capture and reset the board. The recorder preserves every received byte, including boot noise, errors and partial lines, and never overwrites an existing file.

```powershell
py -m pip install pyserial==3.5
py firmware/bench/host/capture.py record COM5 bench-001.jsonl --seconds 60
py firmware/bench/host/capture.py inspect bench-001.jsonl
py firmware/bench/host/capture.py inspect bench-001.jsonl --strict
```

Ctrl+C stops recording. Strict mode is a basic integrity/fault check, not calibration or proof of measurement accuracy. Startup text or joining an already-running session can be flagged. Do not discard flagged raw records.

## JSON Lines v1 protocol

Each LF/CRLF-delimited JSON object has schema=1, session (16 hex characters, randomly generated on boot), increasing seq, monotonic t_us (microseconds since ESP timer start; not wall time), kind, status. Keep session, sequence and all fields when exporting. Timing is acquisition-side, not the timestamp of actual gas transit. The loop schedules target rates, not guaranteed rates; the serial stream can backpressure it.

| Kind | Target | Data |
|---|---|---|
| boot | once | firmware ID, I2C addresses, target periods |
| init | once | each sensor readiness boolean |
| sdp | 50 Hz | raw pressure counts, scale, Pa, sensor die temperature; CRC checked on all words, edge flagged |
| o2 | 2 Hz | three uninterpreted register bytes, request timestamp, warming_up (first 180s heuristic, NOT evidence of stability) |
| o2_key | once | two uninterpreted calibration-key register bytes if readable |
| bme | 1 Hz | raw pressure, temperature and humidity ADC counts; not compensated environmental measurements |
| bme_trim | once | raw factory trim blocks for future compensation |
| bme_init | on wrong chip ID | detected ID |

Measurement records include missed_slots and scheduled_us or requested_us. Failures use explicit status (short_read, crc_error, wrong_scale, out_of_range, i2c_write, not_ready, invalid_adc etc.). No stale readings are substituted. range_edge marks proximity to the specified pressure range. read_ok means a transport/frame check passed, **not** a trustworthy physiological number. Missing sensors stay not_ready until reboot. Logs may include startup/error records and partial sessions. Relative time, sequence gaps and skipped samples are kept for analysis.

## Tests

```powershell
py -m unittest discover -s firmware/bench/host -v
```

C++ host test (Linux / suitable g++ environment):

```sh
g++ -std=c++11 -Wall -Wextra -Werror -Ifirmware/bench/include firmware/bench/tests/test_bench_protocol.cpp -o bench-test
./bench-test
```

Automated CI builds the ESP32 target and runs host tests. Actual hardware, serial throughput, sensor accuracy, timing, power and respiratory safety require bench measurements. The firmware does not automatically calibrate or write gas calibration settings.

All new sources are GPL-3.0-or-later; see the repository license and original project credits. Protocol reference links are in the hardware documentation.
