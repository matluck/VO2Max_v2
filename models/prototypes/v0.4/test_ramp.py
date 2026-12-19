"""Regression tests for the synthetic bench only."""
import unittest
import ramp as r

class TestRamp(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.default, cls.series, cls.windows = r.run()
    def test_t90(self):
        for t in (1,7.5,15):
            self.assertAlmostEqual((1-r.alpha(t))**(t*r.HZ),.1)
    def test_windows(self):
        self.assertEqual(len(self.series),720)
        self.assertEqual([x[0] for x in self.windows],list(range(30,601)))
        self.assertAlmostEqual(self.windows[-1][1],sum(row[2] for row in self.series[630:660])/30)
    def test_unfiltered(self):
        row=r.run(chamber=0,t90=0,step=0)[0]
        self.assertLess(abs(row[13]),.1)
    def test_sensor_limits(self):
        for head,v in [('V02',125),('T400',160)]:
            row=r.run(head=head,vmax=v)[0]
            self.assertEqual(row[10],'OUT_OF_RANGE')
            self.assertTrue(row[9]>0)
            self.assertEqual(row[12:],['']*4)
    def test_flow_curve(self):
        self.assertAlmostEqual((360/(.06*r.K['T400']*(2/r.RHO)**.5))**2,400)
    def test_comparator(self):
        other=r.run(mode='batch')[0]
        self.assertEqual(self.default[11],other[11])
        self.assertGreater(self.default[13],10)
        self.assertLess(abs(other[13]),2)
    def test_cases(self):
        cases=list(r.scenarios())
        self.assertEqual(len(cases),55)
        self.assertEqual(len(self.default),len(r.HEADER))
    def test_reject(self):
        for args in [dict(t90=-1),dict(slope=0),dict(mode='other'),dict(step=-1)]:
            with self.assertRaises(ValueError):
                r.run(**args)
