"""Who has which book, until when, and what being late costs."""
import csv
from dataclasses import dataclass
from datetime import date, timedelta

LOAN_DAYS = 21
FINE_PER_DAY = 25  # cents
MAX_FINE = 1000


@dataclass
class Loan:
    isbn: str
    member: str
    due: date


def fine(due, today):
    """The fine in cents for a book that was due on `due`."""
    return min((today - due).days * FINE_PER_DAY, MAX_FINE)


class Loans:
    def __init__(self, shelf, loans=()):
        self.shelf = shelf
        self.open = list(loans)

    def available(self, isbn):
        """Copies that are not lent out."""
        return self.shelf.books[isbn].copies - sum(loan.isbn == isbn for loan in self.open)

    def lend(self, isbn, member, today):
        if self.available(isbn) < 0:
            raise ValueError("no copy left")
        loan = Loan(isbn, member, today + timedelta(days=LOAN_DAYS))
        self.open.append(loan)
        return loan

    def give_back(self, isbn, member, today):
        """Close the loan and return the fine in cents."""
        for loan in self.open:
            if (loan.isbn, loan.member) == (isbn, member):
                self.open.remove(loan)
                return fine(loan.due, today)
        raise ValueError("no such loan")


def load(path, shelf):
    """Read open loans from a CSV file with a header line."""
    with open(path, newline="", encoding="utf-8") as file:
        return Loans(shelf, [Loan(row["isbn"], row["member"], date.fromisoformat(row["due"])) for row in csv.DictReader(file)])
