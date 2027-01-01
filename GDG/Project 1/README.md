# Library Book Management System

A simple console-based management system written in Python. It manages
library books: adding, viewing, searching, updating, deleting,
borrowing and returning them. Records are saved in a JSON file, so
they are still there the next time the program runs.

## How to run

```bash
cd library-book-management-system
python main.py
```

No extra libraries need to be installed; only Python 3 is required.

On the first run, four sample books are loaded automatically so every
menu option can be tried immediately. To start again from the sample
books, delete `data/books.json` and run the program again.

## Menu

```
1. Add Book          6. Borrow Book
2. View All Books    7. Return Book
3. Search Book       8. Library Summary
4. Update Book       9. Exit
5. Delete Book
```

- **Add** asks for a book ID (for example `B005`), title, author,
  category, publication year and number of copies. Duplicate IDs and
  empty or invalid values are rejected.
- **View** lists every book with its available/total copies.
- **Search** matches the ID, title, author or category.
- **Update** shows the current values; pressing Enter keeps a value.
- **Delete** asks for confirmation before removing a book.
- **Borrow / Return** move one copy off or back onto the shelf, and
  are blocked when no copy is available or none is out on loan.
- **Summary** shows total titles, total/available/borrowed copies,
  and how many titles each category has.

## Project structure

```
library-book-management-system/
├── main.py          # menu, user input and validation functions
├── models.py        # the Book class (OOP)
├── manager.py       # the LibraryManager class: CRUD + JSON storage
├── README.md        # this file
└── data/
    └── books.json   # saved records (created automatically)
```

## How the requirements are met

| Requirement | Where it is used |
|---|---|
| 1. Use functions | `main.py`: `show_menu()`, `add_book()`, `view_books()`, `search_book()`, `update_book()`, `delete_book()`, `borrow_book()`, `return_book()`, `show_summary()`, plus input helpers `get_non_empty()`, `get_positive_int()`, `get_year()` |
| 2. Classes and objects (OOP) | `models.py`: the `Book` class with `borrow()`, `return_book()`, `is_available()`, `to_dict()`, `from_dict()`. `manager.py`: the `LibraryManager` class. Objects are created for every book and for the library itself |
| 3. Variables, conditions, loops, lists, dictionaries | Variables throughout; conditions in validation, borrow/return and the menu `if/elif` chain; loops in the menu, searching and display; a **list** of `Book` objects in `LibraryManager`; **dictionaries** for JSON storage (`to_dict()`), the summary result, and category counts |
| 4. Add, view, update, delete records | Menu options 1, 2, 4 and 5, implemented in `LibraryManager.add_book()`, `all_books()`, `update_book()` and `delete_book()` — plus search, borrow, return and summary as extras |
| 5. Organize project files properly | Separate files for the model, the logic and the interface, records kept in a `data/` folder, and this README explaining the project |
