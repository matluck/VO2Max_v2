# SPDX-License-Identifier: GPL-3.0-or-later
import json
from pathlib import Path
import tempfile
import unittest
from capture import check_record, inspect

def rec(seq, kind="boot", status="read_ok", **kw):
    return dict(schema=1, session="1234567890abcdef", seq=seq, t_us=seq*20000,
                kind=kind, status=status, **kw)

class Tests(unittest.TestCase):
    def test_sdp(self):
        r = rec(1, "sdp", scheduled_us=19000, missed_slots=0, dp_raw=-600,
                dp_scale=60, dp_pa=-10.0, sensor_temp_raw=5000, sensor_die_temp_c=25)
        self.assertTrue(check_record(r))
        r["dp_pa"] = 10
        self.assertFalse(check_record(r))

    def test_bad_values(self):
        self.assertFalse(check_record(rec(1, "o2", requested_us=30000, missed_slots=0,
                                          raw_hex="010203", warming_up=True)))
        self.assertFalse(check_record(rec(1, "bme", requested_us=0, missed_slots=0,
                                          pressure_adc=524288, temperature_adc=1, humidity_adc=1)))
        self.assertFalse(check_record(rec(1, "o2", requested_us=0, missed_slots=0,
                                          raw_hex="zzzzzz", warming_up=True)))
        self.assertFalse(check_record(rec(True)))

    def test_gaps_and_faults(self):
        with tempfile.TemporaryDirectory(dir=".") as d:
            p = Path(d) / "raw.jsonl"
            lines = [rec(0), rec(2, "sdp", "crc_error", scheduled_us=40000, missed_slots=2),
                     rec(3, "o2", requested_us=1000, missed_slots=0, raw_hex="010203", warming_up=True)]
            p.write_bytes(b"".join((json.dumps(x)+"\n").encode() for x in lines) + b"bad\n"+b"x"*5000+b"\n"+b"truncated")
            c = inspect(p)["counts"]
            self.assertEqual(c["records"], 3)
            self.assertEqual(c["malformed"], 3)
            self.assertEqual(c["missing_records"], 1)
            self.assertEqual(c["missed_slots"], 2)
            self.assertEqual(c["sensor_flags"], 1)
            self.assertEqual(c["o2_warming_records"], 1)

    def test_partial_and_reversal(self):
        with tempfile.TemporaryDirectory(dir=".") as d:
            p=Path(d)/"raw.jsonl"
            p.write_text("\n".join(json.dumps(x) for x in [rec(5),rec(4)])+"\n")
            c=inspect(p)["counts"]
            self.assertEqual(c["partial_sessions"],1)
            self.assertEqual(c["ordering_errors"],1)

if __name__ == "__main__":
    unittest.main()
