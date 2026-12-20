import unittest
def add(a,b):
  return a+b
def subtract(a,b):
  return a-b
def multiply(a,b):
  return a*b
class TestCalculator(unittest.TestCase):
  def test_add(self):
    self.assertEqual(add(10,10),20)
  def test_subtract(self):
    self.assertEqual(subtract(20,10),10)
  def test_multiply(self):
    self.assertEqual(multiply(5,4),20)
if __name__=="__main__":
  print("student calculator")
  print("addition",add(20,10))
  print("subtraction",subtract(20,10))
  print("multiply",multiply(5,4))
  print("excuting automated tests")
unittest.main(argv=['first-ag-is-ignored'],exit=False)
