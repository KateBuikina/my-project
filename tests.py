import unittest
from main import greet

class TestGreet(unittest.TestCase):
    def test_russian(self):
        self.assertEqual(greet("Иван", "ru"), "Привет, Иван!")

if __name__ == "__main__":
    unittest.main()
