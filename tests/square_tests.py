import unittest
import square


class SquareAreaTestCase(unittest.TestCase):
    def test_area_normal(self):
        self.assertEqual(square.area(10), 100)

    def test_area_zero(self):
        self.assertEqual(square.area(0), 0)

    def test_area_small(self):
        self.assertEqual(square.area(0.0001), 0.0001 ** 2)

    def test_area_large(self):
        self.assertEqual(square.area(1e6), 1e12)

    def test_area_negative(self):
        with self.assertRaises(ValueError):
            square.area(-2)

    def test_area_wrong_type(self):
        with self.assertRaises(TypeError):
            square.area("a")


class SquarePerimeterTestCase(unittest.TestCase):
    def test_perimeter_normal(self):
        self.assertEqual(square.perimeter(10), 40)

    def test_perimeter_zero(self):
        self.assertEqual(square.perimeter(0), 0)

    def test_perimeter_small(self):
        self.assertAlmostEqual(square.perimeter(0.001), 0.004)

    def test_perimeter_large(self):
        self.assertEqual(square.perimeter(1e6), 4e6)

    def test_perimeter_negative(self):
        with self.assertRaises(ValueError):
            square.perimeter(-1)

    def test_perimeter_wrong_type(self):
        with self.assertRaises(TypeError):
            square.perimeter([1])


if __name__ == "__main__":
    unittest.main()