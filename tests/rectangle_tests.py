import unittest
import rectangle


class RectangleAreaTestCase(unittest.TestCase):
    def test_area_zero_mul(self):
        res = rectangle.area(10, 0)
        self.assertEqual(res, 0)

    def test_area_square_mul(self):
        res = rectangle.area(10, 10)
        self.assertEqual(res, 100)

    def test_area_normal(self):
        self.assertEqual(rectangle.area(4, 5), 20)

    def test_area_small(self):
        self.assertEqual(rectangle.area(0.0001, 0.0002), 2e-8)

    def test_area_large(self):
        self.assertEqual(rectangle.area(1e6, 1e6), 1e12)

    def test_area_negative_length(self):
        with self.assertRaises(ValueError):
            rectangle.area(-1, 5)

    def test_area_negative_width(self):
        with self.assertRaises(ValueError):
            rectangle.area(5, -1)

    def test_area_wrong_type(self):
        with self.assertRaises(TypeError):
            rectangle.area("4", 5)


class RectanglePerimeterTestCase(unittest.TestCase):
    def test_perimeter_normal(self):
        self.assertEqual(rectangle.perimeter(4, 5), 18)

    def test_perimeter_zero(self):
        self.assertEqual(rectangle.perimeter(0, 5), 10)

    def test_perimeter_small(self):
        self.assertEqual(rectangle.perimeter(0.001, 0.002), 0.006)

    def test_perimeter_large(self):
        self.assertEqual(rectangle.perimeter(1e6, 2e6), 6e6)

    def test_perimeter_negative(self):
        with self.assertRaises(ValueError):
            rectangle.perimeter(-1, 2)

    def test_perimeter_wrong_type(self):
        with self.assertRaises(TypeError):
            rectangle.perimeter(1, None)


if __name__ == "__main__":
    unittest.main()