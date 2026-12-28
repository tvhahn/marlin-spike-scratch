"""Command line: python3 -m shelf COMMAND ..."""
import argparse

from shelf import books


def main(arguments=None):
    parser = argparse.ArgumentParser(prog="shelf")
    parser.add_argument("--books", default="data/books.csv")
    commands = parser.add_subparsers(dest="command", required=True)
    search = commands.add_parser("search", help="find books by title or author")
    search.add_argument("text")
    options = parser.parse_args(arguments)

    shelf = books.load(options.books)
    if options.command == "search":
        for book in shelf.find(options.text):
            print(book.isbn, book.title, book.author, sep="\t")


if __name__ == "__main__":
    main()
