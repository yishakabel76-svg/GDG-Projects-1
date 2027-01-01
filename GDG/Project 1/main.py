"""Library Book Management System - main program.

Run it with:  python main.py

Requirements covered here:
- Functions: every menu action and every input check is a function.
- Variables, conditions and loops: the menu loop, input validation,
  and the if/elif chain that runs the chosen option.
- Operations: add, view, search, update, delete, borrow, return,
  summary - all through the LibraryManager object.
"""

from manager import LibraryManager
from models import Book


# ---------- input helper functions (validation) ----------

def get_non_empty(prompt):
    """Keep asking until the user types something."""
    while True:
        value = input(prompt).strip()
        if value:
            return value
        print("This field cannot be empty. Please try again.")


def get_positive_int(prompt):
    """Keep asking until the user types a whole number of 1 or more."""
    while True:
        value = input(prompt).strip()
        if value.isdigit() and int(value) >= 1:
            return int(value)
        print("Please enter a whole number of 1 or more.")


def get_year(prompt):
    """Keep asking until the user types a sensible publication year."""
    while True:
        value = input(prompt).strip()
        if value.isdigit() and 1000 <= int(value) <= 2100:
            return int(value)
        print("Please enter a year between 1000 and 2100.")


# ---------- display functions ----------

def show_menu():
    print("\n========== Library Book Management System ==========")
    print("1. Add Book")
    print("2. View All Books")
    print("3. Search Book")
    print("4. Update Book")
    print("5. Delete Book")
    print("6. Borrow Book")
    print("7. Return Book")
    print("8. Library Summary")
    print("9. Exit")
    print("====================================================")


def display_books(books):
    """Print a list of books as a table."""
    if not books:
        print("No books to display.")
        return

    print(f"\n{'ID':<8} {'Title':<32} {'Author':<24} "
          f"{'Category':<16} {'Year':<6} Copies")
    print("-" * 104)
    for book in books:
        print(book)


# ---------- menu action functions ----------

def add_book(library):
    print("\n--- Add Book ---")
    book_id = get_non_empty("Book ID (e.g. B005): ").upper()

    if library.find_book(book_id) is not None:
        print(f"A book with ID {book_id} already exists.")
        return

    title = get_non_empty("Title: ")
    author = get_non_empty("Author: ")
    category = get_non_empty("Category: ")
    year = get_year("Publication year: ")
    copies = get_positive_int("Number of copies: ")

    book = Book(book_id, title, author, category, year, copies)
    if library.add_book(book):
        print(f"Book '{title}' added successfully.")
    else:
        print(f"A book with ID {book_id} already exists.")


def view_books(library):
    print("\n--- All Books ---")
    display_books(library.all_books())


def search_book(library):
    print("\n--- Search Book ---")
    keyword = get_non_empty("Enter ID, title, author or category: ")
    results = library.search_books(keyword)
    if results:
        display_books(results)
    else:
        print(f"No book matched '{keyword}'.")


def update_book(library):
    print("\n--- Update Book ---")
    book_id = get_non_empty("Book ID to update: ").upper()
    book = library.find_book(book_id)
    if book is None:
        print("No book found with that ID.")
        return

    print("Current details:")
    display_books([book])
    print("\nPress Enter to keep the current value.")

    title = input(f"Title [{book.title}]: ").strip() or None
    author = input(f"Author [{book.author}]: ").strip() or None
    category = input(f"Category [{book.category}]: ").strip() or None

    year = None
    while True:
        year_input = input(f"Year [{book.year}]: ").strip()
        if not year_input:
            break
        if year_input.isdigit() and 1000 <= int(year_input) <= 2100:
            year = int(year_input)
            break
        print("Please enter a year between 1000 and 2100, or press Enter.")

    copies = None
    while True:
        copies_input = input(f"Copies [{book.copies}]: ").strip()
        if not copies_input:
            break
        if copies_input.isdigit() and int(copies_input) >= 1:
            copies = int(copies_input)
            break
        print("Please enter a whole number of 1 or more, or press Enter.")

    success, message = library.update_book(
        book_id, title=title, author=author, category=category,
        year=year, copies=copies,
    )
    print(message)


def delete_book(library):
    print("\n--- Delete Book ---")
    book_id = get_non_empty("Book ID to delete: ").upper()
    book = library.find_book(book_id)
    if book is None:
        print("No book found with that ID.")
        return

    display_books([book])
    answer = input(
        f"Are you sure you want to delete '{book.title}'? (yes/no): "
    ).strip().lower()

    if answer == "yes":
        library.delete_book(book_id)
        print(f"Book '{book.title}' deleted.")
    else:
        print("Delete cancelled.")


def borrow_book(library):
    print("\n--- Borrow Book ---")
    book_id = get_non_empty("Book ID to borrow: ").upper()
    success, message = library.borrow_book(book_id)
    print(message)


def return_book(library):
    print("\n--- Return Book ---")
    book_id = get_non_empty("Book ID to return: ").upper()
    success, message = library.return_book(book_id)
    print(message)


def show_summary(library):
    print("\n--- Library Summary ---")
    summary = library.summary()   # a dictionary
    print(f"Total titles     : {summary['total_titles']}")
    print(f"Total copies     : {summary['total_copies']}")
    print(f"Available copies : {summary['available_copies']}")
    print(f"Borrowed copies  : {summary['borrowed_copies']}")
    print("Titles per category:")
    for category, count in summary["categories"].items():
        print(f"  {category}: {count}")


# ---------- main program ----------

def main():
    library = LibraryManager()   # loads data/books.json, or sample books

    while True:                  # menu loop, runs until Exit
        show_menu()
        choice = input("Enter your choice (1-9): ").strip()

        if choice == "1":
            add_book(library)
        elif choice == "2":
            view_books(library)
        elif choice == "3":
            search_book(library)
        elif choice == "4":
            update_book(library)
        elif choice == "5":
            delete_book(library)
        elif choice == "6":
            borrow_book(library)
        elif choice == "7":
            return_book(library)
        elif choice == "8":
            show_summary(library)
        elif choice == "9":
            print("Thank you for using the Library Book Management System.")
            break
        else:
            print("Invalid choice. Please enter a number from 1 to 9.")


if __name__ == "__main__":
    main()
