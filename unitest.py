import unittest
from main import divide_with_remainder

class TestDivideWithRemainder(unittest.TestCase):
    def test_success(self):
        self.assertEqual(divide_with_remainder(10, 3), 1)
        self.assertEqual(divide_with_remainder(25, 7), 4)
        self.assertEqual(divide_with_remainder(19, 5), 4)

    def test_divide_by_zero(self):
        with self.assertRaises(ValueError) as context:
            divide_with_remainder(10, 0)
        self.assertEqual(str(context.exception), "Нельзя делить на ноль!")

    def test_remainder_zero(self):
        with self.assertRaises(ValueError) as context:
            divide_with_remainder(20, 5)  # остаток будет 0
        self.assertEqual(str(context.exception), "Остаток от деления равен нулю!")

if __name__ == "__main__":
    unittest.main()
