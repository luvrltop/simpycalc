"""Tests for simpycalc_engine. Run: python -m unittest -v"""
import unittest

import sympy as sp

from simpycalc_engine import calculate


class EngineTests(unittest.TestCase):

    def test_exact_results(self):
        self.assertEqual(calculate("2^10")[0], 1024)
        self.assertEqual(calculate("1/3+1/6")[0], sp.Rational(1, 2))
        self.assertEqual(calculate("x^2=4")[0], [-2, 2])

    def test_big_results_are_approximate(self):
        self.assertEqual(str(calculate("9^9^9")[1]), "4.28124773175747e+369693099")
        self.assertEqual(str(calculate("5000!")[1]), "4.22857792660554e+16325")

    def test_factorial_limit(self):
        self.assertTrue(calculate("1300!")[0].is_Integer)
        self.assertTrue(calculate("1301!")[0].is_Float)

    def test_too_large_is_refused(self):
        for text in ("9^9^9^9", "(10^11)!"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                calculate(text)

    def test_inaccurate_input_is_refused(self):
        for text in ("9^9^9%10", "7^5000%10", "sin(9^9^9)", "exp(9^9^9)"):
            with self.subTest(text=text), self.assertRaises(ValueError):
                calculate(text)
        self.assertEqual(calculate("17%5")[0], 2)
        self.assertEqual(calculate("sin(π/2)")[0], 1)


if __name__ == "__main__":
    unittest.main()
