import unittest
import simulate as s

class TestModel(unittest.TestCase):
    def test_units(self):
        self.assertAlmostEqual(s.pressure(60,s.PROBE),52.08333333)
        self.assertAlmostEqual(s.pressure(360,s.TARGET),400)
    def test_inverse(self):
        for k in s.MODELS.values():
            for rho in [1.1,1.2,1.3]:
                for q in [0,20,180,450]:
                    self.assertAlmostEqual(s.flow(s.pressure(q,k,rho),k,rho),q)
    def test_bad_area(self):
        for a,b in [(0,0),(2,3),(10,-1)]:
            with self.assertRaises(ValueError):
                s.effective(a,b)
    def test_start(self):
        self.assertEqual(s.pulse(20,1,s.FW,0),(0.,False))
    def test_limit(self):
        limited,flag=s.pulse(300,1,s.PROBE,0)
        free,_=s.pulse(300,1,s.PROBE,0,float('inf'))
        self.assertTrue(flag)
        self.assertLess(limited,free)
        self.assertAlmostEqual(free,10/s.pi,delta=.005)
    def test_runs(self):
        data=list(s.rows())
        self.assertEqual(len(data),27)
        self.assertEqual(sum(r[3] for r in data if r[0]=='T400' and r[1]<=360),0)
