# E-Library — Design Patterns Assignment

A simple console-based, in-memory library system in plain Python
(standard library only, no frameworks).

## Run it

```bash
python3 main.py
```

Sample data (3 Hindi-literature books, 1 librarian, 2 members) is loaded
on startup so you can try things immediately.

## Project structure

```
e_library/
├── main.py            # Console menu only — no business logic here
├── loan_service.py     # LoanService — concrete Observer Subject, borrow/return/due-date logic
├── models.py           # Book, User (Member/Librarian), Loan
├── logger.py           # Logging setup
├── colors.py           # ANSI color helpers (auto-off if not a real terminal)
└── patterns/
    ├── __init__.py      # re-exports everything below
    ├── singleton.py      # Catalog, Registry
    ├── factory.py        # MemberFactory, LibrarianFactory
    ├── adapter.py         # ExternalService, NotifierAdapter
    ├── decorator.py       # RareBook
    ├── command.py         # Add/Update/DeleteBookCommand, CommandInvoker
    ├── observer.py        # Subject
    ├── iterator.py        # Iterator
    └── facade.py          # Library — the UI's single entry point
```

## Patterns used (one file per pattern under `patterns/`)

| Pattern | File | Purpose |
|---|---|---|
| Singleton | `patterns/singleton.py` | One shared `Catalog` and `Registry` in memory |
| Factory Method | `patterns/factory.py` | Creates `Member`/`Librarian` without exposing constructor details |
| Adapter | `patterns/adapter.py` | Adapts an external notification gateway's interface |
| Decorator | `patterns/decorator.py` | `RareBook` tags a book as rare (menu option 5) without changing `Book` |
| Facade | `patterns/facade.py` | `Library` — the single object `main.py` talks to |
| Command | `patterns/command.py` | Book add/update/delete as objects, with undo |
| Observer | `patterns/observer.py` + `loan_service.py` | `LoanService` notifies a `Member` about due dates |
| Iterator | `patterns/iterator.py` | Hand-rolled `has_next()`/`next()` for walking books/users |

## Notes / assumptions

- One active loan per book at a time (single-copy model).
- Loan period defaults to 14 days; can be overridden per-borrow.
- Notifications are simulated with a print statement, per the assignment.
- Errors are plain `ValueError`s caught centrally in the menu loop and
  logged to `library.log`.
- Decorator is used for a "rare book" tag (option 5) instead of
  reservation — simpler, and still adds an extra responsibility to a book
  without touching the `Book` class.
