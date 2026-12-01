from models import Book
from patterns import (
    Catalog, Registry, MemberFactory, LibrarianFactory,
    ExternalService, NotifierAdapter, RareBook,
    AddBookCommand, UpdateBookCommand, DeleteBookCommand, CommandInvoker,
    Iterator,
)
from loan_service import LoanService
from logger import get_logger

logger = get_logger()


class Library:
    """Facade: the console UI only talks to this class."""

    def __init__(self):
        self.catalog = Catalog()
        self.registry = Registry()
        self.invoker = CommandInvoker()
        self.notifier = NotifierAdapter(ExternalService())
        self.member_factory = MemberFactory(self.notifier)
        self.librarian_factory = LibrarianFactory()
        self.loans = LoanService(self.catalog)
        self.rare = set()  # isbns marked as rare (Decorator)

    # ---- books ----
    def add_book(self, isbn, title, author, category):
        self.invoker.run(AddBookCommand(self.catalog, Book(isbn, title, author, category)))
        logger.info(f"Added book {isbn}")

    def update_book(self, isbn, title=None, author=None, category=None):
        self.invoker.run(UpdateBookCommand(self.catalog, isbn, title=title, author=author, category=category))
        logger.info(f"Updated book {isbn}")

    def delete_book(self, isbn):
        self.invoker.run(DeleteBookCommand(self.catalog, isbn))
        self.rare.discard(isbn)
        logger.info(f"Deleted book {isbn}")

    def undo(self):
        return self.invoker.undo_last()

    def list_books(self):
        it = Iterator(self.catalog.all())
        books = []
        while it.has_next():
            books.append(it.next())
        return books

    def mark_rare(self, isbn):
        if not self.catalog.get(isbn):
            raise ValueError(f"Book '{isbn}' not found.")
        self.rare.add(isbn)

    def describe_book(self, book):
        return str(RareBook(book)) if book.isbn in self.rare else str(book)

    # ---- users ----
    def register_member(self, uid, name, email):
        member = self.member_factory.create(uid, name, email)
        self.registry.add(member)
        return member

    def register_librarian(self, uid, name, email):
        librarian = self.librarian_factory.create(uid, name, email)
        self.registry.add(librarian)
        return librarian

    def update_user(self, uid, name=None, email=None):
        user = self.registry.get(uid)
        if not user:
            raise ValueError(f"User '{uid}' not found.")
        if name:
            user.name = name
        if email:
            user.email = email

    def delete_user(self, uid):
        self.registry.remove(uid)

    def list_users(self):
        it = Iterator(self.registry.all())
        users = []
        while it.has_next():
            users.append(it.next())
        return users

    # ---- loans ----
    def borrow(self, isbn, uid, days=14):
        member = self._member(uid)
        return self.loans.borrow(isbn, member, days)

    def return_book(self, isbn, uid):
        member = self._member(uid)
        return self.loans.return_book(isbn, member)

    def check_due(self):
        self.loans.check_due()

    def list_loans(self):
        return list(self.loans.loans.values())

    def _member(self, uid):
        user = self.registry.get(uid)
        if not user:
            raise ValueError(f"User '{uid}' not found.")
        if user.role() != "Member":
            raise ValueError(f"User '{uid}' is not a Member.")
        return user
