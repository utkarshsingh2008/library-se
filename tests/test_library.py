import unittest
from src.library import Library

class TestLibrarySprint1(unittest.TestCase):

    def setUp(self):
        self.lib = Library()

    def test_add_book_success(self):
        self.lib.add_book("1", "Python", "Guido")
        self.assertIn("1", self.lib.books)

    def test_duplicate_book(self):
        self.lib.add_book("1", "Python", "Guido")
        with self.assertRaises(ValueError):
            self.lib.add_book("1", "Python", "Guido")

if __name__ == "__main__":
    unittest.main()
class TestLibrarySprint2(unittest.TestCase):

    def setUp(self):
        self.lib = Library()
        self.lib.add_book("1", "Python", "Guido")

    def test_borrow_book(self):
        self.lib.borrow_book("1")
        self.assertEqual(self.lib.books["1"]["status"], "Borrowed")

    def test_borrow_unavailable(self):
        self.lib.borrow_book("1")
        with self.assertRaises(ValueError):
            self.lib.borrow_book("1")

    def test_return_book(self):
        self.lib.borrow_book("1")
        self.lib.return_book("1")
        self.assertEqual(self.lib.books["1"]["status"], "Available")
class TestLibrarySprint3(unittest.TestCase):

    def test_report(self):
        lib = Library()
        lib.add_book("1", "Python", "Guido")
        report = lib.generate_report()
        self.assertIn("ID | Title | Author | Status", report)
        self.assertIn("Python", report)
