import unittest
from calculadora import add, subtract, multiply, divide, power


class TestCalculadora(unittest.TestCase):
    def test_add(self):
        self.assertEqual(add(2, 3), 5)
        self.assertAlmostEqual(add(2.5, 1.2), 3.7)

    def test_subtract(self):
        self.assertEqual(subtract(5, 1), 4)
        self.assertAlmostEqual(subtract(1.5, 0.5), 1.0)

    def test_multiply(self):
        self.assertEqual(multiply(4, 3), 12)
        self.assertAlmostEqual(multiply(2.5, 2), 5.0)

    def test_divide(self):
        self.assertEqual(divide(8, 2), 4)
        self.assertAlmostEqual(divide(7.5, 2.5), 3.0)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError):
            divide(1, 0)

    def test_power(self):
        self.assertEqual(power(2, 3), 8)
        self.assertAlmostEqual(power(9, 0.5), 3.0)


if __name__ == "__main__":
    unittest.main()
