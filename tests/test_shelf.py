import unittest
from datetime import date

from shelf import books
from shelf.books import Book, Shelf
from shelf.loans import Loans

DAY = date(2026, 3, 2)


class ShelfTest(unittest.TestCase):
    def setUp(self):
        self.shelf = Shelf([Book("1", "Emma", "Jane Austen", 1815, 2), Book("2", "Dracula", "Bram Stoker", 1897)])

    def test_find(self):
        self.assertEqual([b.isbn for b in self.shelf.find("Austen")], ["1"])

    def test_adding_copies(self):
        self.shelf.add(Book("2", "Dracula", "Bram Stoker", 1897))
        self.assertEqual(self.shelf.books["2"].copies, 2)

    def test_lend_and_give_back(self):
        loans = Loans(self.shelf)
        due = loans.lend("1", "ann", DAY).due
        self.assertEqual(loans.available("1"), 1)
        self.assertEqual(loans.give_back("1", "ann", due), 0)
        self.assertEqual(loans.open, [])

    def test_data_file_loads(self):
        self.assertEqual(len(books.load("data/books.csv").books), 6)


if __name__ == "__main__":
    unittest.main()
