"""Library logic: storage and all book operations.

Requirements covered here:
- Classes and objects (OOP): the LibraryManager class.
- Lists: self.books is a list of Book objects.
- Dictionaries: books are saved to / loaded from JSON as dictionaries,
  and summary() returns its result as a dictionary.
- Conditions and loops: searching, checking duplicates, counting.
- Operations: add, view (all_books), update, delete, search,
  borrow and return.
"""

import json
import os

from models import Book


# Sample books loaded the first time the program runs,
# when data/books.json does not exist yet.
SAMPLE_BOOKS = [
    Book("B001", "Python Crash Course", "Eric Matthes",
         "Programming", 2023, 5, available_copies=4),
    Book("B002", "Clean Code", "Robert C. Martin",
         "Programming", 2008, 3),
    Book("B003", "Introduction to Algorithms", "Thomas H. Cormen",
         "Computer Science", 2022, 4, available_copies=2),
    Book("B004", "The Psychology of Money", "Morgan Housel",
         "Finance", 2020, 2),
]


class LibraryManager:
    """Holds the list of books and every operation on them."""

    def __init__(self, file_path="data/books.json"):
        self.file_path = file_path
        self.books = []          # a list of Book objects
        self.load_books()

    # ---------- storage ----------

    def load_books(self):
        """Load books from the JSON file, or create sample data."""
        if not os.path.exists(self.file_path):
            self.books = list(SAMPLE_BOOKS)
            self.save_books()
            return

        with open(self.file_path, "r", encoding="utf-8") as file:
            data = json.load(file)   # a list of dictionaries

        self.books = []
        for item in data:
            self.books.append(Book.from_dict(item))

    def save_books(self):
        """Save the current list of books to the JSON file."""
        folder = os.path.dirname(self.file_path)
        if folder:
            os.makedirs(folder, exist_ok=True)

        data = []
        for book in self.books:
            data.append(book.to_dict())

        with open(self.file_path, "w", encoding="utf-8") as file:
            json.dump(data, file, indent=4)

    # ---------- operations ----------

    def find_book(self, book_id):
        """Return the book with this ID, or None if there is no match."""
        for book in self.books:
            if book.book_id.lower() == book_id.lower():
                return book
        return None

    def add_book(self, book):
        """Add a new book. Return False if the ID is already used."""
        if self.find_book(book.book_id) is not None:
            return False
        self.books.append(book)
        self.save_books()
        return True

    def all_books(self):
        """Return the full list of books (for viewing)."""
        return self.books

    def search_books(self, keyword):
        """Return books whose ID, title, author or category match."""
        keyword = keyword.lower()
        results = []
        for book in self.books:
            if (keyword in book.book_id.lower()
                    or keyword in book.title.lower()
                    or keyword in book.author.lower()
                    or keyword in book.category.lower()):
                results.append(book)
        return results

    def update_book(self, book_id, title=None, author=None, category=None,
                    year=None, copies=None):
        """Update only the fields that were given (not None).

        Return a (success, message) pair.
        """
        book = self.find_book(book_id)
        if book is None:
            return False, "No book found with that ID."

        if copies is not None:
            borrowed = book.copies - book.available_copies
            if copies < borrowed:
                return False, (
                    f"Cannot set copies to {copies}: "
                    f"{borrowed} cop{'y is' if borrowed == 1 else 'ies are'} "
                    "currently borrowed."
                )
            # Keep the borrowed count the same, adjust what is on shelf.
            book.available_copies += copies - book.copies
            book.copies = copies

        if title:
            book.title = title
        if author:
            book.author = author
        if category:
            book.category = category
        if year is not None:
            book.year = year

        self.save_books()
        return True, "Book updated successfully."

    def delete_book(self, book_id):
        """Remove a book from the list. Return False if not found."""
        book = self.find_book(book_id)
        if book is None:
            return False
        self.books.remove(book)
        self.save_books()
        return True

    def borrow_book(self, book_id):
        """Borrow one copy. Return a (success, message) pair."""
        book = self.find_book(book_id)
        if book is None:
            return False, "No book found with that ID."
        if not book.borrow():
            return False, f"All copies of '{book.title}' are borrowed."
        self.save_books()
        return True, (
            f"Borrowed '{book.title}'. "
            f"{book.available_copies} of {book.copies} copies left."
        )

    def return_book(self, book_id):
        """Return one copy. Return a (success, message) pair."""
        book = self.find_book(book_id)
        if book is None:
            return False, "No book found with that ID."
        if not book.return_book():
            return False, f"No copy of '{book.title}' is out on loan."
        self.save_books()
        return True, (
            f"Returned '{book.title}'. "
            f"{book.available_copies} of {book.copies} copies on shelf."
        )

    def summary(self):
        """Return library totals as a dictionary."""
        total_copies = 0
        available_copies = 0
        categories = {}          # category name -> number of titles

        for book in self.books:
            total_copies += book.copies
            available_copies += book.available_copies
            if book.category in categories:
                categories[book.category] += 1
            else:
                categories[book.category] = 1

        return {
            "total_titles": len(self.books),
            "total_copies": total_copies,
            "available_copies": available_copies,
            "borrowed_copies": total_copies - available_copies,
            "categories": categories,
        }
