# SPDX-License-Identifier: GPL-3.0-or-later
import csv
import json
from pathlib import Path
import tempfile
import unittest
import flow_cal as c

class Tests(unittest.TestCase):
    def setUp(self):
        self.tmp=tempfile.TemporaryDirectory(dir=".")
        self.addCleanup(self.tmp.cleanup)
        self.root=Path(self.tmp.name)
        c.demo(self.root)
        self.fitfile=self.root/"synthetic-fit.csv"
        self.checkfile=self.root/"synthetic-verify.csv"
        self.model=self.root/"model.json"
        c.write_json(self.model,c.fit(self.fitfile))

    def modify(self,path,key,value,row=1):
        with path.open(newline="") as f: rows=list(csv.reader(f))
        rows[row][rows[0].index(key)]=value
        with path.open("w",newline="") as f: csv.writer(f).writerows(rows)

    def test_demo_fit_and_holdout(self):
        m,k=c.load_model(self.model)
        self.assertEqual(len(k),7)
        self.assertAlmostEqual(c.interpolate(k,1.5),0)
        self.assertEqual(c.interpolate(k,k[0][0]),-3)
        self.assertEqual(c.interpolate(k,k[-1][0]),3)
        self.assertIsNone(c.interpolate(k,k[-1][0]+1))
        self.assertIsNone(c.interpolate(k,float("nan")))
        r=c.verify(self.model,self.checkfile)
        self.assertEqual(r["total_rows"],21)
        self.assertEqual(r["all_in_range_metrics"]["n"],21)
        self.assertLess(r["all_in_range_metrics"]["mae_lps"],.03)

    def test_no_fit_leakage(self):
        with self.assertRaisesRegex(ValueError,"overlap"):
            c.verify(self.model,self.fitfile)

    def test_bad_metadata(self):
        self.modify(self.checkfile,"fixture_id","other")
        with self.assertRaisesRegex(ValueError,"mixed"):
            c.verify(self.model,self.checkfile)

    def test_no_outside_extrapolation(self):
        self.modify(self.checkfile,"dp_pa","400")
        r=c.verify(self.model,self.checkfile)
        self.assertEqual(r["excluded_outside_fit_pressure_by_direction"]["negative"],1)
        self.assertEqual(r["all_in_range_metrics"]["n"],20)

    def test_reject_edge_and_nan(self):
        self.modify(self.fitfile,"dp_pa","495")
        with self.assertRaisesRegex(ValueError,"pressure"):
            c.fit(self.fitfile)
        self.modify(self.fitfile,"dp_pa","nan")
        with self.assertRaisesRegex(ValueError,"non-finite"):
            c.fit(self.fitfile)

    def test_reject_nonmonotonic(self):
        for i in (1,2,3):
            self.modify(self.fitfile,"dp_pa","10",i)
        with self.assertRaisesRegex(ValueError,"nonmonotonic"):
            c.fit(self.fitfile)

    def test_output_exclusive(self):
        with self.assertRaises(FileExistsError):
            c.write_json(self.model,{})

    def test_wrong_demo_vs_bench(self):
        m=json.loads(self.model.read_text())
        m["identity"]["data_kind"]="bench"
        self.model.unlink()
        c.write_json(self.model,m)
        with self.assertRaisesRegex(ValueError,"mismatch"):
            c.verify(self.model,self.checkfile)

if __name__=="__main__":
    unittest.main()
