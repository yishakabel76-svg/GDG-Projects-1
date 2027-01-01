"""Data model for the Library Book Management System.

Requirement covered here:
- Classes and objects (OOP): the Book class below.
- Dictionaries: to_dict() / from_dict() convert a Book to and from
  the dictionary format stored in the JSON file.
"""


class Book:
    """One book title in the library.

    copies            = total copies the library owns
    available_copies  = copies currently on the shelf
    borrowed copies   = copies - available_copies
    """

    def __init__(self, book_id, title, author, category, year, copies,
                 available_copies=None):
        self.book_id = book_id
        self.title = title
        self.author = author
        self.category = category
        self.year = year
        self.copies = copies
        # A newly added book starts with every copy on the shelf.
        if available_copies is None:
            self.available_copies = copies
        else:
            self.available_copies = available_copies

    def is_available(self):
        """Return True if at least one copy can be borrowed."""
        return self.available_copies > 0

    def borrow(self):
        """Borrow one copy. Return True on success, False if none left."""
        if self.available_copies <= 0:
            return False
        self.available_copies -= 1
        return True

    def return_book(self):
        """Return one copy. Return False if no copy is out on loan."""
        if self.available_copies >= self.copies:
            return False
        self.available_copies += 1
        return True

    def to_dict(self):
        """Convert this object into a dictionary for JSON storage."""
        return {
            "book_id": self.book_id,
            "title": self.title,
            "author": self.author,
            "category": self.category,
            "year": self.year,
            "copies": self.copies,
            "available_copies": self.available_copies,
        }

    @classmethod
    def from_dict(cls, data):
        """Build a Book object back from a dictionary read from JSON."""
        return cls(
            book_id=data["book_id"],
            title=data["title"],
            author=data["author"],
            category=data["category"],
            year=data["year"],
            copies=data["copies"],
            available_copies=data["available_copies"],
        )

    def __str__(self):
        status = "Available" if self.is_available() else "All borrowed"
        return (
            f"{self.book_id:<8} {self.title:<32} {self.author:<24} "
            f"{self.category:<16} {self.year:<6} "
            f"{self.available_copies}/{self.copies} copies  [{status}]"
        )
