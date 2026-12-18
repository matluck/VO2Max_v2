# SPDX-License-Identifier: GPL-3.0-or-later
import math
import unittest
from dataclasses import replace
from openvo2.core import Config, GasConditions, Interval, InvalidData, analyze, rolling
from openvo2.sim import matched_sample, demo
from openvo2.calibration import FlowCurve, integrate_actual_l

class GasTests(unittest.TestCase):
    def test_stpd_identity(self):
        self.assertAlmostEqual(GasConditions(0,1013.25,0).to_stpd_l(3),3)
    def test_stpd_known_factor(self):
        g=GasConditions(35,950,56.26)
        self.assertAlmostEqual(g.to_stpd_l(3), 3*(273.15/308.15)*(893.74/1013.25))
        self.assertLess(g.to_stpd_l(3),3)
    def test_wet_dry(self):
        g=GasConditions(35,950,56.26)
        dry=0.16
        wet=dry*(950-56.26)/950
        self.assertAlmostEqual(g.wet_fraction_to_dry(wet),dry)
    def test_density(self):
        g=GasConditions(35,950,56.26)
        self.assertAlmostEqual(g.moist_air_density_kg_m3(), (89374*.0289652+5626*.018016)/(8.314462618*308.15))
        self.assertLess(g.moist_air_density_kg_m3(),GasConditions(35,950,0).moist_air_density_kg_m3())
    def test_bad_gas_conditions(self):
        for args in [(25,0,1),(25,1013,1014),(-274,1013,0),(35,1013,float("nan"))]:
            with self.subTest(args=args), self.assertRaises(InvalidData):GasConditions(*args)

class ModelTests(unittest.TestCase):
    def test_weighting_variable_volumes(self):
        cfg=Config(75,fio2_dry=0.2093)
        rows=[Interval(0,30,1,.19,representative=True),Interval(30,60,3,.16,representative=True)]
        r=analyze(rows,cfg)
        self.assertAlmostEqual(r.feo2_dry,.1675)
        self.assertAlmostEqual(r.vo2_l_min_stpd,4*(.2093-.1675))
        self.assertAlmostEqual(r.legacy_unweighted_vo2_l_min,4*(.2093-.175))
    def test_haldane_roundtrip(self):
        for rer in [0.75,0.85,1.0,1.2]:
            with self.subTest(rer=rer):
                i=matched_sample(0,60,100,4.0,rer)
                r=analyze([i],Config(75,mode="haldane"))
                self.assertAlmostEqual(r.vo2_l_min_stpd,4)
                self.assertAlmostEqual(r.vco2_l_min_stpd,rer*4)
                self.assertAlmostEqual(r.rer_measured,rer)
                self.assertAlmostEqual(r.vi_l_min_stpd,100+(1-rer)*4)
    def test_o2_only_roundtrip_with_explicit_assumption(self):
        for rer in [0.75,1,1.2]:
            i=matched_sample(0,60,100,4,rer,include_co2=False)
            r=analyze([i],Config(75,assumed_rer=rer))
            self.assertAlmostEqual(r.vo2_l_min_stpd,4)
            self.assertIsNone(r.vco2_l_min_stpd)
            self.assertIsNone(r.rer_measured)
            self.assertEqual(r.assumed_rer,rer)
    def test_o2_only_assumption_bias(self):
        for rer in [.8,1.2]:
            i=matched_sample(0,60,100,4,rer)
            r=analyze([i],Config(75))
            self.assertAlmostEqual(r.vo2_l_min_stpd,4*(1-.2093*(1-rer)))
    def test_actual_interval_duration(self):
        r=analyze([matched_sample(3,43,100,4,1)],Config(75))
        self.assertAlmostEqual(r.ve_l_min_stpd,100)
        self.assertAlmostEqual(r.vo2_l_min_stpd,4)
    def test_relative_units(self):
        r=analyze([matched_sample(0,60,100,4,1)],Config(75))
        self.assertAlmostEqual(r.vo2_ml_kg_min,4000/75)
    def test_co2_missing_rejected(self):
        with self.assertRaises(InvalidData):
            analyze([matched_sample(0,60,100,4,1,include_co2=False)],Config(75,mode="haldane"))
    def test_status_and_representativeness(self):
        sample=matched_sample(0,60,100,4,1)
        for i in [replace(sample,status="missing"),replace(sample,representative=False),replace(sample,status=""),replace(sample,feo2_dry=float("nan"))]:
            with self.subTest(i=i), self.assertRaises(InvalidData):analyze([i],Config(75))
    def test_unflagged_input_not_accepted(self):
        with self.assertRaises(InvalidData):analyze([Interval(0,60,100,.16)],Config(75))
    def test_gap_overlap(self):
        a=matched_sample(0,20,100,4,1)
        for b in [matched_sample(21,40,100,4,1),matched_sample(19,40,100,4,1)]:
            with self.assertRaises(InvalidData):analyze([a,b],Config(75))
    def test_invalid_fractions_zero_volume(self):
        sample=matched_sample(0,60,100,4,1)
        for bad in [replace(sample,expired_l_stpd=0),replace(sample,feo2_dry=.25),
                    replace(sample,feo2_dry=-.1),replace(sample,feo2_dry=1.1)]:
            with self.subTest(bad=bad), self.assertRaises(InvalidData):analyze([bad],Config(75))
    def test_invalid_body_weight(self):
        for kg in [0,-5,math.nan]:
            with self.assertRaises(InvalidData):Config(kg)
    def test_invalid_inspired_conditions(self):
        for kwargs in [{"fio2_dry":0},{"fio2_dry":0.9,"fico2_dry":.2},{"assumed_rer":0}]:
            with self.assertRaises(InvalidData):Config(75,**kwargs)
    def test_rolling_gap_and_recovery(self):
        rows=[matched_sample(i,i+20,100,4,1,status=("bad" if i==20 else "ok")) for i in range(0,120,20)]
        windows=list(rolling(rows,Config(75),60))
        self.assertIsNone(windows[0][2]);self.assertIsNone(windows[1][2])
        self.assertIsNotNone(windows[-1][2]);self.assertAlmostEqual(windows[-1][2].vo2_l_min_stpd,4)
    def test_nonaligned_window_rejected(self):
        rows=[matched_sample(i,i+20,100,4,1) for i in range(0,80,20)]
        self.assertTrue(all(r is None for a,b,r,reason in rolling(rows,Config(75),45)))
    def test_demo_peak(self):
        rows,_=demo()
        windows=list(rolling(rows,Config(75,mode="haldane")))
        self.assertAlmostEqual(max(r.vo2_l_min_stpd for a,b,r,reason in windows if r),4.4)
        self.assertTrue(any(r is None for a,b,r,reason in windows))

class CalibrationTests(unittest.TestCase):
    def setUp(self):self.curve=FlowCurve(((0.,0.),(1.,1.1),(3.,3.4),(8.,8.)))
    def test_interpolation(self):self.assertAlmostEqual(self.curve.correct(2),2.25)
    def test_range_reject(self):
        for q in [-1,8.1,float("nan")]:
            with self.assertRaises(InvalidData):self.curve.correct(q)
    def test_curve_reject(self):
        with self.assertRaises(InvalidData):FlowCurve(((0,0),(1,3),(2,2)))
    def test_no_stpd_double_correction(self):
        actual=integrate_actual_l([(0,2),(.3,2),(.8,2),(1,2)],self.curve,max_gap_s=.5)
        self.assertAlmostEqual(actual,2.25)
        self.assertAlmostEqual(GasConditions(35,950,56.26).to_stpd_l(actual),
                               2.25*273.15/308.15*(950-56.26)/1013.25)
    def test_actual_timestamp_integration(self):
        curve=FlowCurve(((0.,0.),(2.,2.),(8.,8.)))
        self.assertAlmostEqual(integrate_actual_l([(0,0),(.1,2),(.7,2),(1,0)],curve,max_gap_s=.61),1.6)
    def test_missing_flow_or_reordered_times(self):
        for samples in [[(0,1),(1,1)],[(0,1),(0,1)],[(0,1),(.1,9)]]:
            with self.assertRaises(InvalidData):integrate_actual_l(samples,self.curve,max_gap_s=.2)

if __name__=="__main__":unittest.main()
