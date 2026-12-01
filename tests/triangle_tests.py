import unittest
import triangle


class TriangleAreaTestCase(unittest.TestCase):
    def test_area_normal(self):
        self.assertEqual(triangle.area(10, 5), 25)

    def test_area_zero_base(self):
        self.assertEqual(triangle.area(0, 5), 0)

    def test_area_zero_height(self):
        self.assertEqual(triangle.area(5, 0), 0)

    def test_area_small(self):
        self.assertEqual(triangle.area(0.001, 0.002), 1e-6)

    def test_area_large(self):
        self.assertEqual(triangle.area(1e6, 1e6), 5e11)

    def test_area_negative(self):
        with self.assertRaises(ValueError):
            triangle.area(-1, 5)

    def test_area_wrong_type(self):
        with self.assertRaises(TypeError):
            triangle.area("1", 5)
        


class TrianglePerimeterTestCase(unittest.TestCase):
    def test_perimeter_normal(self):
        self.assertEqual(triangle.perimeter(3, 4, 5), 12)

    def test_perimeter_equilateral(self):
        self.assertEqual(triangle.perimeter(5, 5, 5), 15)

    def test_perimeter_zero_side(self):
        self.assertEqual(triangle.perimeter(0, 4, 5), 9)

    def test_perimeter_small(self):
        self.assertEqual(triangle.perimeter(0.001, 0.001, 0.001), 0.003)

    def test_perimeter_large(self):
        self.assertEqual(triangle.perimeter(1e6, 1e6, 1e6), 3e6)

    def test_perimeter_negative(self):
        with self.assertRaises(ValueError):
            triangle.perimeter(-3, 4, 5)

    def test_perimeter_wrong_type(self):
        with self.assertRaises(TypeError):
            triangle.perimeter(3, "4", 5)

#Неравенство треугольника
class TriangleWrongTestCase(unittest.TestCase):
    def test_perimeter_degenerate(self):
        with self.assertRaises(ValueError):
            triangle.perimeter(1, 2, 3)

    def test_perimeter_impossible(self):
        with self.assertRaises(ValueError):
            triangle.perimeter(1, 1, 10)

    def test_perimeter_impossible_other_side(self):
        with self.assertRaises(ValueError):
            triangle.perimeter(10, 1, 1)

    def test_perimeter_near_degenerate(self):
        self.assertEqual(triangle.perimeter(0.5, 0.5, 0.999), 1.999)


if __name__ == "__main__":
    unittest.main()