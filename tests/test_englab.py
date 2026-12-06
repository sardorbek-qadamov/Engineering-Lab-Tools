import unittest
from englab import summarize, calibrate, inspect_dimensions, print_cost

class TestEnglab(unittest.TestCase):
    def test_summary(self):
        r = summarize([1,2,3]); self.assertEqual(r['mean'],2); self.assertEqual(r['sample_sd'],1)
    def test_uncertainty(self):
        self.assertAlmostEqual(summarize([1,2,3])['type_a_uncertainty'],3**-0.5)
    def test_small_sample(self):
        with self.assertRaises(ValueError): summarize([1])
    def test_nonfinite(self):
        with self.assertRaises(ValueError): summarize([1,float('nan')])
    def test_calibration(self):
        r = calibrate([0,1,2],[1,3,5]); self.assertEqual(r['slope'],2); self.assertEqual(r['intercept'],1); self.assertEqual(r['r_squared'],1)
    def test_constant_reference(self):
        with self.assertRaises(ValueError): calibrate([1,1,1],[1,2,3])
    def test_length(self):
        with self.assertRaises(ValueError): calibrate([1,2,3],[1,2,3,4])
    def test_inspection(self):
        self.assertEqual(inspect_dimensions([9,10,11,12],10,1)['passed'],3)
    def test_negative_tolerance(self):
        with self.assertRaises(ValueError): inspect_dimensions([1],1,-1)
    def test_cost(self):
        self.assertAlmostEqual(print_cost(100,20,2,100,0.5)['total'],2.1)
    def test_negative_cost(self):
        with self.assertRaises(ValueError): print_cost(-1,20,2,100,0.5)

if __name__ == '__main__': unittest.main()
