# SPDX-License-Identifier: GPL-3.0-or-later
import csv
import contextlib
import io
import tempfile
import unittest
from pathlib import Path
from openvo2.cli import main,read_csv,result_rows
from openvo2.core import Config,InvalidData

class CLITests(unittest.TestCase):
    def test_demo_and_readback(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)
            with contextlib.redirect_stdout(io.StringIO()):
                main(["demo","--out",t])
            data=read_csv(p/"synthetic_intervals.csv")
            self.assertEqual(len(data),24)
            with contextlib.redirect_stdout(io.StringIO()):
                main(["analyze",str(p/"synthetic_intervals.csv"),str(p/"readback.csv"),
                      "--mode","o2_only","--kg","75"])
            with (p/"readback.csv").open(newline="",encoding="utf-8") as f:
                rows=list(csv.DictReader(f))
            for row in rows:
                if row["status"]=="invalid":
                    self.assertEqual(row["vo2_ml_kg_min"],"")
                else:
                    self.assertEqual(row["rer_measured"],"")
                    self.assertEqual(float(row["assumed_rer"]),1)
    def test_bad_csv(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/"bad.csv";p.write_text("wrong,head\n1,2\n")
            with self.assertRaises(InvalidData):read_csv(p)

    def test_prevent_overwrite_source(self):
        with tempfile.TemporaryDirectory() as t:
            p=Path(t)/"source.csv";p.write_text("untouched")
            with contextlib.redirect_stdout(io.StringIO()),contextlib.redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as exc:
                    main(["analyze",str(p),str(p),"--kg","75","--mode","o2_only"])
            self.assertEqual(exc.exception.code,2)
            self.assertEqual(p.read_text(),"untouched")
