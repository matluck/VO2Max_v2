# SPDX-License-Identifier: GPL-3.0-or-later
import json
import re
from pathlib import Path
import tempfile
import unittest
import profile_check as pc

class Tests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(dir=".")
        self.addCleanup(self.tmp.cleanup)
        self.log=Path(self.tmp.name)/"demo.jsonl"
        pc.demo(self.log)
    def rows(self):
        return [json.loads(x) for x in self.log.read_text().splitlines()]
    def save(self,rows):
        self.log.write_text("".join(json.dumps(x)+"\n" for x in rows))
    def check(self):
        return pc.inspect_profile("budget",self.log)
    def test_firmware_registry_driver_ids_match(self):
        src=(pc.REGISTRY.parent/"src"/"main.cpp").read_text()
        pairs=dict(re.findall(r'\{"([a-z_]+)","([a-z0-9-]+)",start_',src))
        p=pc.profile("budget")
        self.assertEqual(pairs,{role:m["driver"] for role,m in pc.compiled_modules(p).items()})
        self.assertIn(p["firmware"],src)
    def test_synthetic_never_claims_real(self):
        r=self.check()
        self.assertEqual(r["result"],"synthetic_demo_only")
        self.assertFalse(r["human_use_approved"])
        self.assertFalse(r["sensor_identity_verified"])
        self.assertFalse(r["issues"])
    def test_hypothetical_unmarked_transport(self):
        rows=self.rows();del rows[0]["synthetic"];self.save(rows)
        r=self.check()
        self.assertEqual(r["result"],"declared_bench_transport_observed")
        self.assertFalse(r["sensor_identity_verified"])
    def test_medium_pro_not_supported(self):
        for name in ("medium","pro"):
            r=pc.inspect_profile(name,"not-a-real-log")
            self.assertEqual(r["result"],"unsupported_profile")
    def test_legacy_and_wrong_driver(self):
        rows=self.rows();rows[0]["fw"]="0.2.0-bench";self.save(rows)
        self.assertEqual(self.check()["metadata"],"legacy_without_driver_declaration")
        rows[0]["fw"]="0.4.0-bench";rows[0]["drivers"]["oxygen"]="invented"
        self.save(rows)
        self.assertEqual(self.check()["metadata"],"driver_declaration_mismatch")
    def test_wrong_address(self):
        rows=self.rows();rows[0]["o2_addr"]=1;self.save(rows)
        self.assertEqual(self.check()["metadata"],"address_or_schedule_mismatch")
    def test_readiness_and_missing_samples(self):
        rows=self.rows();rows[3]["sdp_ready"]=False;self.save(rows[:-1])
        r=self.check()
        self.assertTrue(r["issues"])
        self.assertFalse(r["roles"]["differential_pressure"]["raw_transport_observed"])
        self.assertFalse(r["roles"]["environment"]["raw_transport_observed"])
    def test_malformed_and_gap(self):
        rows=self.rows();rows[4]["seq"]+=1
        self.save(rows)
        with self.log.open("ab") as f:f.write(b"bad\n")
        r=self.check()
        self.assertEqual(r["counts"]["malformed"],1)
        self.assertGreater(r["counts"]["sequence_discontinuities"],0)
    def test_multiple_sessions(self):
        rows=self.rows();extra=dict(rows[0],session="0000000000000002")
        self.save(rows+[extra])
        self.assertEqual(self.check()["counts"]["foreign_session_records"],1)
        self.assertEqual(self.check()["result"],"incomplete_or_mismatch")
    def test_no_overwrite(self):
        with self.assertRaises(FileExistsError):pc.demo(self.log)

if __name__=="__main__":
    unittest.main()
