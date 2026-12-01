from abc import ABC, abstractmethod
from datetime import datetime, timedelta


class Book:
    def __init__(self, isbn, title, author, category):
        self.isbn = isbn
        self.title = title
        self.author = author
        self.category = category
        self.available = True

    def __str__(self):
        status = "Available" if self.available else "Borrowed"
        return f"[{self.isbn}] {self.title} by {self.author} ({self.category}) - {status}"


class User(ABC):
    def __init__(self, uid, name, email):
        self.uid = uid
        self.name = name
        self.email = email

    @abstractmethod
    def role(self):
        pass

    def __str__(self):
        return f"[{self.uid}] {self.name} <{self.email}> - {self.role()}"


class Member(User):
    """A borrowing user. Also acts as an Observer: update() is called by
    LoanService when a due-date/overdue event happens."""

    def __init__(self, uid, name, email, notifier):
        super().__init__(uid, name, email)
        self.notifier = notifier
        self.borrowed = []

    def role(self):
        return "Member"

    def update(self, message):
        self.notifier.send(self, message)


class Librarian(User):
    def role(self):
        return "Librarian"


class Loan:
    def __init__(self, isbn, member, days=14):
        self.isbn = isbn
        self.member = member
        self.due_date = datetime.now() + timedelta(days=days)
        self.returned = False

    def is_overdue(self):
        return not self.returned and datetime.now() > self.due_date

    def __str__(self):
        status = "Returned" if self.returned else "Active"
        return f"{self.isbn} -> {self.member.name} | due {self.due_date.date()} | {status}"
