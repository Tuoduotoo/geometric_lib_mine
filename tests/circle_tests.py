import unittest
import math
import circle


class CircleAreaTestCase(unittest.TestCase):
    def test_area_normal(self):
        self.assertEqual(circle.area(5), 78.53981633974483)

    def test_area_zero(self):
        self.assertEqual(circle.area(0), 0)

    def test_area_small(self):
        self.assertEqual(circle.area(0.0001), 3.141592653589793e-08)

    def test_area_large(self):
        self.assertEqual(circle.area(1e6), 3141592653589.793)

    def test_area_negative(self):
        with self.assertRaises(ValueError):
            circle.area(-1)

    def test_area_wrong_type(self):
        with self.assertRaises(TypeError):
            circle.area("5")


class CirclePerimeterTestCase(unittest.TestCase):
    def test_perimeter_normal(self):
        self.assertEqual(circle.perimeter(5), 31.41592653589793)

    def test_perimeter_zero(self):
        self.assertEqual(circle.perimeter(0), 0)

    def test_perimeter_small(self):
        self.assertEqual(circle.perimeter(0.001), 0.006283185307179587)

    def test_perimeter_large(self):
        self.assertEqual(circle.perimeter(1e6), 6283185.307179586)

    def test_perimeter_negative(self):
        with self.assertRaises(ValueError):
            circle.perimeter(-3)

    def test_perimeter_wrong_type(self):
        with self.assertRaises(TypeError):
            circle.perimeter(None)


if __name__ == "__main__":
    unittest.main()
