import unittest
from src.library import Library


class TestLibrarySprint1(unittest.TestCase):

    def test_add_book_success(self):
        lib = Library()
        lib.add_book("B1", "Python Programming", "Guido")
        self.assertIn("B1", lib.books)

    def test_duplicate_book_error(self):
        lib = Library()
        lib.add_book("B1", "Python Programming", "Guido")
        with self.assertRaises(ValueError):
            lib.add_book("B1", "Advanced Python", "Guido")


if __name__ == "__main__":
    unittest.main()
