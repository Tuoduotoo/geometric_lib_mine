import unittest

from tests.circle_tests import CircleAreaTestCase, CirclePerimeterTestCase
from tests.square_tests import SquareAreaTestCase, SquarePerimeterTestCase
from tests.rectangle_tests import RectangleAreaTestCase, RectanglePerimeterTestCase
from tests.triangle_tests import TriangleAreaTestCase, TrianglePerimeterTestCase, TriangleWrongTestCase



def suite():
    all_tests = unittest.TestSuite()
    all_tests.addTest(unittest.TestLoader().loadTestsFromTestCase(CircleAreaTestCase))
    all_tests.addTest(unittest.TestLoader().loadTestsFromTestCase(SquareAreaTestCase))
    all_tests.addTest(unittest.TestLoader().loadTestsFromTestCase(RectangleAreaTestCase))
    all_tests.addTest(unittest.TestLoader().loadTestsFromTestCase(TriangleAreaTestCase))
    all_tests.addTest(unittest.TestLoader().loadTestsFromTestCase(CirclePerimeterTestCase))
    all_tests.addTest(unittest.TestLoader().loadTestsFromTestCase(SquarePerimeterTestCase))
    all_tests.addTest(unittest.TestLoader().loadTestsFromTestCase(RectanglePerimeterTestCase))
    all_tests.addTest(unittest.TestLoader().loadTestsFromTestCase(TrianglePerimeterTestCase))
    all_tests.addTest(unittest.TestLoader().loadTestsFromTestCase(TriangleWrongTestCase))
    return all_tests


if __name__ == "__main__":
    runner = unittest.TextTestRunner(verbosity=2)
    runner.run(suite())