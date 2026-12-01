import unittest
import math
import circle


class CircleAreaTestCase(unittest.TestCase):
    def test_area_normal(self):
        self.assertEqual(circle.area(5), math.pi * 25)

    def test_area_zero(self):
        self.assertEqual(circle.area(0), 0)

    def test_area_small(self):
        self.assertEqual(circle.area(0.0001), math.pi * 0.0001 ** 2)

    def test_area_large(self):
        self.assertEqual(circle.area(1e6), math.pi * 1e12)

    def test_area_negative(self):
        with self.assertRaises(ValueError):
            circle.area(-1)

    def test_area_wrong_type(self):
        with self.assertRaises(TypeError):
            circle.area("5")


class CirclePerimeterTestCase(unittest.TestCase):
    def test_perimeter_normal(self):
        self.assertEqual(circle.perimeter(5), 2 * math.pi * 5)

    def test_perimeter_zero(self):
        self.assertEqual(circle.perimeter(0), 0)

    def test_perimeter_small(self):
        self.assertEqual(circle.perimeter(0.001), 2 * math.pi * 0.001)

    def test_perimeter_large(self):
        self.assertEqual(circle.perimeter(1e6), 2 * math.pi * 1e6)

    def test_perimeter_negative(self):
        with self.assertRaises(ValueError):
            circle.perimeter(-3)

    def test_perimeter_wrong_type(self):
        with self.assertRaises(TypeError):
            circle.perimeter(None)


if __name__ == "__main__":
    unittest.main()