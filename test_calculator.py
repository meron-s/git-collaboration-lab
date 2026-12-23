import unittest
from calculator import add, subtract


class TestCalculator(unittest.TestCase):

    def test_addition(self):
        self.assertEqual(add(5, 3), 8)

    def test_subtraction(self):
        self.assertEqual(subtract(5, 3), 2)

    def test_negative_subtraction(self):
        self.assertEqual(subtract(-5, -3), -2)

    def test_subtract_zero(self):
        self.assertEqual(subtract(5, 0), 5)


if __name__ == "__main__":
    unittest.main()