import unittest
from main import greet
from utils import validate_name, format_output

class TestGreet(unittest.TestCase):
    def test_russian(self):
        self.assertEqual(greet("Иван", "ru"), "Привет, Иван!")
    def test_english(self):
        self.assertEqual(greet("Ivan", "en"), "Hello, Ivan!")

class TestUtils(unittest.TestCase):
    def test_validate_valid(self):
        self.assertTrue(validate_name("Иван"))
    def test_validate_empty(self):
        self.assertFalse(validate_name(""))

if __name__ == "__main__":
    unittest.main()
