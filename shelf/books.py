"""Books, and the shelf that holds them."""
import csv
from dataclasses import dataclass


@dataclass
class Book:
    isbn: str
    title: str
    author: str
    year: int
    copies: int = 1


class Shelf:
    def __init__(self, books=()):
        self.books = {}
        for book in books:
            self.add(book)

    def add(self, book):
        """Add a book, or more copies of one that is here already."""
        if book.isbn in self.books:
            self.books[book.isbn].copies += book.copies
        else:
            self.books[book.isbn] = book

    def find(self, text):
        """Books whose title or author contains the text."""
        return [b for b in self.books.values() if text in b.title or text in b.author]


def load(path):
    """Read a shelf from a CSV file with a header line."""
    with open(path, newline="", encoding="utf-8") as file:
        return Shelf(Book(row["isbn"], row["title"], row["author"], int(row["year"]), int(row["copies"]))
                     for row in csv.DictReader(file))
