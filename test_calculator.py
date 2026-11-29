import unittest
from calculator import add, subtract, multiply, divide

class TestCalculator(unittest.TestCase):

  def test_add(self):
    self.assertEqual(add(5,3), 8)

  def test_subtract(self):
    self.assertEqual(subtract(10,3), 7)

  def test_multiply(self):
    self.assertEqual(multiply(10,3), 30)

  def test_divide(self):
    self.assertEqual(divide(6,3), 2)

  def test_divide_by_zero(self):
    self.assertEqual(divide(10,0),
                     "Error! Division by zero.")

if __name__ == "__main__":
  unittest.main()
