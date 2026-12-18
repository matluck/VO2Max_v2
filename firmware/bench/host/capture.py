# SPDX-License-Identifier: GPL-3.0-or-later
"""Record unmodified serial bytes and inspect schema 1 JSONL. No VO2 calculation."""
import argparse
import collections
import json
import re
import sys
import time
from pathlib import Path

KINDS = {"boot", "init", "sdp", "o2", "bme", "o2_key", "bme_trim", "bme_init"}
UINT = lambda v: type(v) is int and v >= 0

def hexbytes(value, count):
    return isinstance(value, str) and re.fullmatch(r"[0-9a-f]{%d}" % (count * 2), value) is not None

def check_record(r):
    if not isinstance(r, dict) or type(r.get("schema")) is not int or r["schema"] != 1:
        return False
    if not hexbytes(r.get("session"), 8) or not UINT(r.get("seq")) or not UINT(r.get("t_us")):
        return False
    kind, status = r.get("kind"), r.get("status")
    if not isinstance(kind, str) or kind not in KINDS or not isinstance(status, str) or not status:
        return False
    if kind in {"sdp", "o2", "bme"}:
        stamp = r.get("requested_us", r.get("scheduled_us"))
        if not UINT(stamp) or stamp > r["t_us"] or not UINT(r.get("missed_slots")):
            return False
    if status in {"read_ok", "range_edge"}:
        if kind == "sdp":
            raw, scale, raw_t = r.get("dp_raw"), r.get("dp_scale"), r.get("sensor_temp_raw")
            if type(raw) is not int or not -30000 <= raw <= 30000 or scale != 60 or type(raw_t) is not int or not -32768 <= raw_t <= 32767:
                return False
            p, t = r.get("dp_pa"), r.get("sensor_die_temp_c")
            if type(p) not in (int, float) or type(t) not in (int, float) or not abs(p - raw/60) <= .001 or not abs(t - raw_t/200) <= .001:
                return False
        elif kind == "o2" and (not hexbytes(r.get("raw_hex"), 3) or type(r.get("warming_up")) is not bool):
            return False
        elif kind == "bme":
            for key, maximum, sentinel in (("pressure_adc", 1048575, 524288), ("temperature_adc", 1048575, 524288), ("humidity_adc", 65535, 32768)):
                v = r.get(key)
                if not UINT(v) or v > maximum or v == sentinel:
                    return False
        elif kind == "o2_key" and not hexbytes(r.get("key_hex"), 2):
            return False
        elif kind == "bme_trim" and not (hexbytes(r.get("trim_88_hex"), 26) and hexbytes(r.get("trim_e1_hex"), 7)):
            return False
        elif kind == "init" and any(type(r.get(k)) is not bool for k in ("sdp_ready", "o2_ready", "bme_ready")):
            return False
    return True

def reject_constant(token):
    raise ValueError(f"non-JSON constant: {token}")

def inspect(path):
    counts, status, last = collections.Counter(), collections.Counter(), {}
    with open(path, "rb") as f:
        # Bounded physical lines: discard each overlong line without parsing.
        while True:
            line = f.readline(4097)
            if not line:
                break
            if len(line) > 4096:
                counts["malformed"] += 1
                while line and not line.endswith(b"\n"):
                    line = f.readline(4097)
                continue
            if not line.endswith(b"\n"):
                counts["malformed"] += 1
                break
            try:
                r = json.loads(line.decode("utf-8"), parse_constant=reject_constant)
                valid = check_record(r)
            except (UnicodeError, ValueError, OverflowError, RecursionError):
                valid = False
            if not valid:
                counts["malformed"] += 1
                continue
            counts["records"] += 1
            sid, seq, stamp = r["session"], r["seq"], r["t_us"]
            if sid not in last:
                counts["sessions"] += 1
                if seq != 0 or r["kind"] != "boot":
                    counts["partial_sessions"] += 1
            else:
                prev_seq, prev_stamp = last[sid]
                if seq <= prev_seq or stamp < prev_stamp:
                    counts["ordering_errors"] += 1
                if seq > prev_seq + 1:
                    counts["missing_records"] += seq - prev_seq - 1
            last[sid] = (seq, stamp)
            counts["missed_slots"] += r.get("missed_slots", 0) if UINT(r.get("missed_slots", 0)) else 0
            status[r["kind"] + ":" + r["status"]] += 1
            if r["status"] != "read_ok":
                counts["sensor_flags"] += 1
            if r["kind"] == "init" and r["status"] == "read_ok":
                counts["not_ready_sensors"] += sum(not r[k] for k in ("sdp_ready", "o2_ready", "bme_ready"))
            if r.get("warming_up") is True:
                counts["o2_warming_records"] += 1
    return {"counts": dict(counts), "by_kind_status": dict(status)}

def capture(port, output, seconds):
    try:
        import serial
    except ImportError:
        raise SystemExit("Install pyserial==3.5 for serial capture.")
    # Exclusive creation; a disconnect or Ctrl-C leaves the original bytes intact.
    with serial.Serial(port, baudrate=230400, timeout=0.25) as dev, open(output, "xb") as f:
        start = time.monotonic()
        try:
            while seconds is None or time.monotonic() - start < seconds:
                data = dev.read(1024)
                if data:
                    f.write(data)
                    f.flush()
        except KeyboardInterrupt:
            pass

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    rec = sub.add_parser("record")
    rec.add_argument("port")
    rec.add_argument("output", type=Path)
    rec.add_argument("--seconds", type=float)
    val = sub.add_parser("inspect")
    val.add_argument("input", type=Path)
    val.add_argument("--strict", action="store_true", help="Nonzero exit on malformed data, gaps, sensor flags or missing sensors")
    args = parser.parse_args()
    if args.command == "record":
        if args.seconds is not None and not 0 < args.seconds < float("inf"):
            parser.error("--seconds must be finite and positive")
        capture(args.port, args.output, args.seconds)
        return 0
    report = inspect(args.input)
    print(json.dumps(report, indent=2, sort_keys=True))
    c = report["counts"]
    problem = not c.get("records") or any(c.get(k, 0) for k in (
        "malformed", "partial_sessions", "ordering_errors", "missing_records",
        "missed_slots", "sensor_flags", "not_ready_sensors"))
    return int(args.strict and problem)

if __name__ == "__main__":
    sys.exit(main())
