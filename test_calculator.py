import unittest
from calculator import Calculator


class TestCalculator(unittest.TestCase):

    def setUp(self):
        self.calc = Calculator()

    def test_addition(self):
        self.assertEqual(self.calc.add(10, 20), 30)

    def test_subtraction(self):
        self.assertEqual(self.calc.subtract(40, 20), 20)

    def test_multiplication(self):
        self.assertEqual(self.calc.multiply(5, 4), 20)


if __name__ == "__main__":
    unittest.main()
